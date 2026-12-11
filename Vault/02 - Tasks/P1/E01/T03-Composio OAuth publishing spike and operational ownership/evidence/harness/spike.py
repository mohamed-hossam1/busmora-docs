"""KAN-10 (P1-E01-T03) — Composio Managed OAuth Facebook Page spike harness.

Throwaway experiment code, NOT product code. It exists to produce redacted
evidence for the KAN-10 task record and to exercise the safety contract that
T19/T35/T38/T43/T47 will implement for real.

Safety rules enforced here:
* Every publish is written to an attempt journal BEFORE Composio is called.
* A logical publication (Page + kind + content digest) is never sent twice.
  Anything other than a proven pre-submit failure blocks a resend; the only
  follow-up is read-only reconciliation.
* Publish calls are never retried. (composio 0.35.1 also routes tools.execute
  through a max_retries=0 client.)
* Only redacted output is written under out/redacted/. Raw responses are
  kept in out/raw/ (git-ignored with the rest of scratch/) and never copied
  into evidence.

Usage: see README.md in this directory.
"""

from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import re
import struct
import sys
import uuid
import zlib
from pathlib import Path
from typing import Any

from dotenv import load_dotenv

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
RAW = OUT / "raw"
REDACTED = OUT / "redacted"
JOURNAL = OUT / "attempts.jsonl"
ASSETS = HERE / "assets"

SDK_PIN = "0.35.1"
TOOLKIT = "facebook"
# Toolkit version is pinned; "latest" is refused by the SDK without an override.
TOOLKIT_VERSION = os.environ.get("KAN10_FACEBOOK_TOOLKIT_VERSION", "20261207_00")

PAGE_LIST_TOOLS = ("FACEBOOK_LIST_MANAGED_PAGES", "FACEBOOK_GET_USER_PAGES")
TOOLS_OF_INTEREST = (
    *PAGE_LIST_TOOLS,
    "FACEBOOK_CREATE_POST",
    "FACEBOOK_CREATE_PHOTO_POST",
    "FACEBOOK_GET_POST",
    "FACEBOOK_GET_PAGE_POSTS",
    "FACEBOOK_GET_PAGE_PHOTOS",
    "FACEBOOK_GET_GRAPH_OBJECT",
    "FACEBOOK_GET_PAGE_DETAILS",
    "FACEBOOK_LIST_PERMISSIONS",
    "FACEBOOK_DELETE_POST",
)

# Graph API error codes -> safe response class (Meta Graph API error reference).
AUTH_CODES = {102, 190, 458, 459, 460, 463, 464, 467}  # token invalid/expired/revoked
PERMISSION_CODES = {10, 200, 299}  # permission missing / revoked
RATE_CODES = {4, 17, 32, 341, 368, 613}  # app/user/page throttling
INVALID_TARGET_CODES = {100, 803}  # invalid parameter / unknown object


# --------------------------------------------------------------------------- redaction

SECRET_KEY_RE = re.compile(
    r"(token|secret|password|api[_-]?key|authorization|cookie|session|"
    r"connected_?account|auth_?config|redirect_?url|^user_?id$|appsecret|signature|s3key|"
    r"presigned)",
    re.I,
)
SECRET_VALUE_RES = [
    re.compile(r"EAA[A-Za-z0-9]{20,}"),  # Meta access tokens
    re.compile(r"\b(ca|ac|ak|uak|oak|ws|cs)_[A-Za-z0-9_-]{6,}"),  # Composio ids/keys
    re.compile(r"(access_token|appsecret_proof|code|state)=[^&\s\"']+"),
    re.compile(r"https://[^\s\"']*(connect\.composio|backend\.composio)[^\s\"']*"),
    re.compile(r"https://[^\s\"']*(X-Amz-Signature|X-Amz-Credential)[^\s\"']*"),
]


def redact(value: Any, key: str = "") -> Any:
    if key and SECRET_KEY_RE.search(key):
        return "[REDACTED]"
    if isinstance(value, dict):
        return {k: redact(v, str(k)) for k, v in value.items()}
    if isinstance(value, list):
        return [redact(v, key) for v in value]
    if isinstance(value, str):
        out = value
        for rx in SECRET_VALUE_RES:
            out = rx.sub("[REDACTED]", out)
        user_id = os.environ.get("KAN10_USER_ID")
        if user_id and len(user_id) >= 4:
            out = out.replace(user_id, "[REDACTED_USER]")
        return out
    return value


def now() -> str:
    return dt.datetime.now(dt.UTC).isoformat(timespec="seconds")


def save(name: str, payload: Any) -> Path:
    RAW.mkdir(parents=True, exist_ok=True)
    REDACTED.mkdir(parents=True, exist_ok=True)
    stamp = dt.datetime.now(dt.UTC).strftime("%Y%m%dT%H%M%SZ")
    raw_path = RAW / f"{stamp}-{name}.json"
    red_path = REDACTED / f"{stamp}-{name}.json"
    raw_path.write_text(json.dumps(payload, indent=2, default=str), encoding="utf-8")
    red_path.write_text(json.dumps(redact(payload), indent=2, default=str), encoding="utf-8")
    print(f"saved redacted -> {red_path.relative_to(HERE)}")
    return red_path


# --------------------------------------------------------------------------- client


def env(name: str, required: bool = True) -> str:
    val = os.environ.get(name, "").strip()
    if required and not val:
        sys.exit(f"missing {name}; set it in {HERE / '.env'} (see .env.example)")
    return val


def client():
    from composio import Composio, __version__

    if __version__ != SDK_PIN:
        sys.exit(f"composio {__version__} installed; spike is pinned to {SDK_PIN}")
    return Composio(
        api_key=env("COMPOSIO_API_KEY"),
        toolkit_versions={TOOLKIT: TOOLKIT_VERSION},
    )


def user_id() -> str:
    return env("KAN10_USER_ID", required=False) or "kan10-spike-owner"


def execute(c, slug: str, arguments: dict[str, Any]) -> dict[str, Any]:
    """Execute a tool; return the SDK response as a plain dict (no retries)."""
    resp = c.tools.execute(slug, arguments, user_id=user_id(), version=TOOLKIT_VERSION)
    return dict(resp) if not isinstance(resp, dict) else resp


# --------------------------------------------------------------------------- classification


def graph_error(resp: dict[str, Any]) -> tuple[int | None, str]:
    """Best-effort extraction of a Graph API error code from a Composio response."""
    raw = resp.get("error") or resp.get("data") or ""
    text = raw if isinstance(raw, str) else json.dumps(raw, default=str)
    m = re.search(r'"code"\s*:\s*(\d+)', text) or re.search(r"\(#(\d+)\)", text)
    if not m:
        m = re.search(r"code[\"'=: ]+(\d+)", text, re.I)
    return (int(m.group(1)) if m else None), text[:500]


def classify_failure(resp: dict[str, Any]) -> str:
    code, text = graph_error(resp)
    low = text.lower()
    # Composio validates page_id against managed pages before calling Graph (observed 2026-12-08).
    if "not found in your managed pages" in low:
        return "definite_failure:pre_submit_invalid_page"
    if code in AUTH_CODES or "access token" in low or "session has expired" in low:
        return "definite_failure:reconnect_needed"
    if code in PERMISSION_CODES or "permission" in low:
        return "definite_failure:reconnect_needed"
    if code in RATE_CODES or "rate limit" in low or "too many" in low:
        return "definite_failure:rate_limited_hold"
    if code in INVALID_TARGET_CODES:
        return "definite_failure:invalid_request"
    # Unknown failure shape: we cannot prove Facebook did nothing.
    return "uncertain"


# --------------------------------------------------------------------------- journal


def journal() -> list[dict[str, Any]]:
    if not JOURNAL.exists():
        return []
    return [json.loads(line) for line in JOURNAL.read_text(encoding="utf-8").splitlines() if line]


def append(entry: dict[str, Any]) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    with JOURNAL.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(entry, default=str) + "\n")
        fh.flush()
        os.fsync(fh.fileno())


def latest_state(logical_key: str) -> dict[str, Any] | None:
    states = [e for e in journal() if e["logical_key"] == logical_key]
    return states[-1] if states else None


# --------------------------------------------------------------------------- commands


def cmd_preflight(_: argparse.Namespace) -> None:
    """Record SDK/toolkit versions and the schemas of the tools we rely on (read-only)."""
    from composio import __version__

    c = client()
    schemas: dict[str, Any] = {}
    for slug in TOOLS_OF_INTEREST:
        try:
            tool = c.tools.get_raw_composio_tool_by_slug(slug)
            data = tool.model_dump() if hasattr(tool, "model_dump") else dict(tool)
            schemas[slug] = {
                k: data.get(k)
                for k in ("slug", "version", "is_deprecated", "input_parameters", "output_parameters", "scopes")
                if k in data
            } | {"deprecated": data.get("deprecated")}
        except Exception as exc:  # noqa: BLE001 - spike: record and continue
            schemas[slug] = {"error": f"{type(exc).__name__}: {exc}"}
    save(
        "preflight",
        {"at": now(), "composio_sdk": __version__, "toolkit": TOOLKIT, "toolkit_version": TOOLKIT_VERSION,
         "python": sys.version.split()[0], "tools": schemas},
    )


def cmd_setup_auth_config(_: argparse.Namespace) -> None:
    """Create a Composio-MANAGED Facebook auth config (no own Meta app, no App Review)."""
    if os.environ.get("KAN10_AUTH_CONFIG_ID"):
        sys.exit("KAN10_AUTH_CONFIG_ID already set; refusing to create another auth config")
    c = client()
    cfg = c.auth_configs.create(TOOLKIT, {"type": "use_composio_managed_auth"})
    data = cfg.model_dump() if hasattr(cfg, "model_dump") else dict(cfg)
    print("Created Composio-managed Facebook auth config.")
    print(f"Put this in .env as KAN10_AUTH_CONFIG_ID (not saved to evidence): {data.get('id')}")
    save("auth-config", {"at": now(), "auth_config": data})


def cmd_connect(args: argparse.Namespace) -> None:
    """Create a Connect Link. The OWNER opens it in their own browser; nothing is automated."""
    c = client()
    req = c.connected_accounts.link(user_id(), env("KAN10_AUTH_CONFIG_ID"))
    print("\nOpen this single-use link yourself in your browser and authorize the Page:\n")
    print(f"  {req.redirect_url}\n")
    print("(The link is printed only; it is not written to any file.)")
    print(f"Waiting up to {args.timeout}s for the connection to become ACTIVE...")
    acct = req.wait_for_connection(timeout=args.timeout)
    data = acct.model_dump() if hasattr(acct, "model_dump") else dict(acct)
    print(f"Connection status: {data.get('status')}")
    save("connect", {"at": now(), "status": data.get("status"), "toolkit": TOOLKIT,
                     "auth_scheme": (data.get("state") or {}).get("auth_scheme") if isinstance(data.get("state"), dict) else None})


def cmd_status(_: argparse.Namespace) -> None:
    """Show connected-account status for the spike user (used before/after revocation)."""
    c = client()
    res = c.connected_accounts.list(user_ids=[user_id()], toolkit_slugs=[TOOLKIT])
    items = [i.model_dump() if hasattr(i, "model_dump") else dict(i) for i in res.items]
    summary = [{"status": i.get("status"), "status_reason": i.get("status_reason"),
                "updated_at": i.get("updated_at"), "is_disabled": i.get("is_disabled")} for i in items]
    print(json.dumps(summary, indent=2, default=str))
    save("status", {"at": now(), "accounts": summary})


def managed_pages(c) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    results: dict[str, Any] = {}
    pages: list[dict[str, Any]] = []
    for slug in PAGE_LIST_TOOLS:
        try:
            resp = execute(c, slug, {})
        except Exception as exc:  # noqa: BLE001
            resp = {"successful": False, "error": f"{type(exc).__name__}: {exc}"}
        results[slug] = resp
        if resp.get("successful") and not pages:
            data = resp.get("data") or {}
            found = data.get("data") if isinstance(data, dict) else None
            if isinstance(found, list):
                pages = [{"id": p.get("id"), "name": p.get("name"), "tasks": p.get("tasks")} for p in found]
    return pages, results


def cmd_pages(_: argparse.Namespace) -> None:
    c = client()
    pages, results = managed_pages(c)
    print(json.dumps(pages, indent=2))
    save("pages", {"at": now(), "pages": pages, "responses": results})


def verify_page(c, page_id: str) -> None:
    """Page identity check before any irreversible call (definite pre-submit failure on mismatch)."""
    pages, results = managed_pages(c)
    if not any(r.get("successful") for r in results.values()):
        # Listing itself failed (e.g. revoked authorization, Graph 190/458): nothing sent, reconnect needed.
        reason = classify_failure(next(iter(results.values())))
        raise PreSubmitFailure(f"page_list_failed -> {reason.replace('definite_failure:', '')}")
    match = next((p for p in pages if p["id"] == page_id), None)
    if match is None:
        raise PreSubmitFailure("invalid_page_selection: page not in connected account's managed pages")
    tasks = match.get("tasks") or []
    if tasks and "CREATE_CONTENT" not in tasks:
        raise PreSubmitFailure("invalid_page_selection: connected user lacks CREATE_CONTENT on page")


class PreSubmitFailure(Exception):
    pass


def png_bytes(width: int = 600, height: int = 315) -> bytes:
    """Deterministic test image (no external fetch, no third-party asset)."""
    rows = b"".join(
        b"\x00" + bytes(
            v for x in range(width) for v in ((x * 255) // width, (y * 255) // height, 150)
        )
        for y in range(height)
    )

    def chunk(tag: bytes, data: bytes) -> bytes:
        return struct.pack(">I", len(data)) + tag + data + struct.pack(">I", zlib.crc32(tag + data))

    ihdr = struct.pack(">IIBBBBB", width, height, 8, 2, 0, 0, 0)
    return b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", ihdr) + chunk(b"IDAT", zlib.compress(rows, 9)) + chunk(b"IEND", b"")


def cmd_make_image(_: argparse.Namespace) -> None:
    ASSETS.mkdir(exist_ok=True)
    path = ASSETS / "kan10-test.png"
    data = png_bytes()
    path.write_bytes(data)
    print(f"{path.relative_to(HERE)} sha256={hashlib.sha256(data).hexdigest()} bytes={len(data)}")


def cmd_publish(args: argparse.Namespace) -> None:
    kind = args.kind
    image_path = Path(args.photo).resolve() if kind == "image" else None
    image_digest = hashlib.sha256(image_path.read_bytes()).hexdigest() if image_path else None
    content = {"page_id": args.page_id, "kind": kind, "message": args.message,
               "link": args.link, "image_sha256": image_digest}
    logical_key = hashlib.sha256(json.dumps(content, sort_keys=True).encode()).hexdigest()

    prior = latest_state(logical_key)
    if prior and not (prior["state"].startswith("definite_failure:pre_submit") and args.allow_after_pre_submit_failure):
        sys.exit(f"REFUSED: logical publication already attempted (state={prior['state']}, "
                 f"attempt={prior['attempt_id']}). No resend; use `reconcile` (read-only).")

    attempt_id = uuid.uuid4().hex[:12]
    message = f"{args.message}\n\n#kan10spike {attempt_id}"
    print(f"About to publish ({kind}) to page {args.page_id}:\n---\n{message}\n---")
    if args.link:
        print(f"link: {args.link}")
    if image_path:
        print(f"image: {image_path.name} sha256={image_digest}")
    if not args.yes:
        sys.exit("Dry run only. Re-run with --yes after the owner approves this exact content.")

    base = {"attempt_id": attempt_id, "logical_key": logical_key, "page_id": args.page_id,
            "kind": kind, "image_sha256": image_digest, "marker": f"#kan10spike {attempt_id}"}
    c = client()
    try:
        verify_page(c, args.page_id)
        if kind == "text":
            slug = "FACEBOOK_CREATE_POST"
            arguments: dict[str, Any] = {"page_id": args.page_id, "message": message, "published": True}
            if args.link:
                arguments["link"] = args.link
        else:
            from composio.core.models._files import FileUploadable

            slug = "FACEBOOK_CREATE_PHOTO_POST"
            uploadable = FileUploadable.from_path(
                client=c._client, file=image_path, tool=slug, toolkit=TOOLKIT,
                file_upload_allowlist=[ASSETS],
            )
            arguments = {"page_id": args.page_id, "message": message, "published": True,
                         "photo": uploadable.model_dump()}
    except PreSubmitFailure as exc:
        append(base | {"at": now(), "state": "definite_failure:pre_submit", "detail": str(exc)})
        sys.exit(f"pre-submit failure (nothing sent): {exc}")
    except Exception as exc:  # noqa: BLE001 - failures before the publish call are pre-submit
        append(base | {"at": now(), "state": "definite_failure:pre_submit", "detail": f"{type(exc).__name__}: {exc}"})
        sys.exit(f"pre-submit failure (nothing sent): {type(exc).__name__}: {exc}")

    # Durable attempt record BEFORE the irreversible call.
    append(base | {"at": now(), "state": "dispatching", "tool": slug})
    try:
        resp = execute(c, slug, arguments)
    except Exception as exc:  # noqa: BLE001 - lost response/timeout => uncertain, never resend
        append(base | {"at": now(), "state": "uncertain", "detail": f"{type(exc).__name__}: {exc}"})
        save(f"publish-{kind}-{attempt_id}", {"attempt": base, "exception": f"{type(exc).__name__}: {exc}"})
        sys.exit("UNCERTAIN: outcome unknown. Do not resend. Run `reconcile` (read-only).")

    if resp.get("successful"):
        data = resp.get("data") or {}
        ids = {k: data.get(k) for k in ("id", "post_id") if isinstance(data, dict) and data.get(k)}
        state = "submitted" if ids else "uncertain"
    else:
        ids, state = {}, classify_failure(resp)
    append(base | {"at": now(), "state": state, "tool": slug, **ids})
    save(f"publish-{kind}-{attempt_id}", {"attempt": base, "tool": slug, "state": state, "response": resp})
    print(f"state={state} ids={ids}")
    if state == "submitted":
        print("Submitted is not published: run `readback` to verify.")


def cmd_readback(args: argparse.Namespace) -> None:
    """Read-only verification: permalink, message, destination and (for images) the photo attachment."""
    c = client()
    fields = "id,message,permalink_url,created_time,from,is_published,attachments{media_type,type,media,target,url}"
    resp = execute(c, "FACEBOOK_GET_POST", {"post_id": args.post_id, "fields": fields})
    data = resp.get("data") if isinstance(resp.get("data"), dict) else {}
    post = data.get("data", data) if isinstance(data, dict) else {}
    attachments = ((post.get("attachments") or {}).get("data") or []) if isinstance(post, dict) else []
    checks = {
        "has_permalink": bool(post.get("permalink_url")),
        "destination_page_matches": (post.get("from") or {}).get("id") == args.page_id if args.page_id else None,
        "marker_present": args.marker in (post.get("message") or "") if args.marker else None,
        "photo_attached": any(a.get("media_type") == "photo" or a.get("type") == "photo" for a in attachments),
        "is_published": post.get("is_published"),
    }
    print(json.dumps(checks, indent=2))
    save(f"readback-{args.post_id.split('_')[-1]}", {"at": now(), "post_id": args.post_id, "checks": checks,
                                                     "response": resp})


def cmd_reconcile(args: argparse.Namespace) -> None:
    """Read-only reconciliation of an uncertain attempt via Page history (never resends)."""
    entries = [e for e in journal() if e["attempt_id"] == args.attempt_id]
    if not entries:
        sys.exit("unknown attempt id")
    attempt = entries[-1]
    c = client()
    resp = execute(c, "FACEBOOK_GET_PAGE_POSTS",
                   {"page_id": attempt["page_id"], "limit": 25, "fields": "id,message,permalink_url,created_time"})
    data = resp.get("data") or {}
    posts = data.get("data", []) if isinstance(data, dict) else []
    hits = [p for p in posts if attempt["marker"] in (p.get("message") or "")]
    if len(hits) == 1:
        state = "reconciled:found"
        append(attempt | {"at": now(), "state": state, "post_id": hits[0]["id"]})
    else:
        # Absence is NOT proof of non-publication; >1 hit is ambiguous attribution.
        state = "uncertain:held"
        append(attempt | {"at": now(), "state": state, "hits": len(hits)})
    print(f"{state} hits={len(hits)}")
    save(f"reconcile-{args.attempt_id}", {"at": now(), "state": state, "hits": hits})


def cmd_negative(args: argparse.Namespace) -> None:
    """Safe-response probes that never publish."""
    from composio.exceptions import ToolVersionRequiredError

    results: dict[str, Any] = {}
    c = client()
    # 1. Unpinned toolkit version is refused locally, before any network write.
    try:
        c.tools.execute("FACEBOOK_GET_PAGE_DETAILS", {"page_id": "0"}, user_id=user_id(), version="latest")
        results["unpinned_version"] = "NOT refused (unexpected)"
    except ToolVersionRequiredError as exc:
        results["unpinned_version"] = f"refused locally: {type(exc).__name__}"
    # 2. Invalid Page selection is caught by the identity check (no publish call made).
    try:
        verify_page(c, "000000000000000")
        results["invalid_page_precheck"] = "NOT caught (unexpected)"
    except PreSubmitFailure as exc:
        results["invalid_page_precheck"] = f"definite_failure:pre_submit ({exc})"
    # 3. Read of a non-existent Page: how does Composio surface a Graph error?
    resp = execute(c, "FACEBOOK_GET_PAGE_DETAILS", {"page_id": "000000000000000"})
    results["invalid_page_read"] = {"classified": classify_failure(resp) if not resp.get("successful") else "successful?!",
                                    "graph_error": graph_error(resp)}
    # 4. Current permissions (to compare before/after revocation).
    try:
        results["permissions"] = execute(c, "FACEBOOK_LIST_PERMISSIONS", {})
    except Exception as exc:  # noqa: BLE001
        results["permissions"] = f"{type(exc).__name__}: {exc}"
    print(json.dumps(redact(results), indent=2, default=str))
    save(f"negative-{args.label}", {"at": now(), "label": args.label, "results": results})


def main() -> None:
    load_dotenv(HERE / ".env")
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("preflight").set_defaults(fn=cmd_preflight)
    sub.add_parser("setup-auth-config").set_defaults(fn=cmd_setup_auth_config)
    s = sub.add_parser("connect")
    s.add_argument("--timeout", type=float, default=300)
    s.set_defaults(fn=cmd_connect)
    sub.add_parser("status").set_defaults(fn=cmd_status)
    sub.add_parser("pages").set_defaults(fn=cmd_pages)
    sub.add_parser("make-image").set_defaults(fn=cmd_make_image)
    s = sub.add_parser("publish")
    s.add_argument("kind", choices=["text", "image"])
    s.add_argument("--page-id", required=True)
    s.add_argument("--message", required=True)
    s.add_argument("--link")
    s.add_argument("--photo", default=str(ASSETS / "kan10-test.png"))
    s.add_argument("--yes", action="store_true", help="owner approved this exact content")
    s.add_argument("--allow-after-pre-submit-failure", action="store_true")
    s.set_defaults(fn=cmd_publish)
    s = sub.add_parser("readback")
    s.add_argument("--post-id", required=True)
    s.add_argument("--page-id")
    s.add_argument("--marker")
    s.set_defaults(fn=cmd_readback)
    s = sub.add_parser("reconcile")
    s.add_argument("--attempt-id", required=True)
    s.set_defaults(fn=cmd_reconcile)
    s = sub.add_parser("negative")
    s.add_argument("--label", default="baseline", help="e.g. baseline / after-revocation")
    s.set_defaults(fn=cmd_negative)
    args = p.parse_args()
    args.fn(args)


if __name__ == "__main__":
    main()
