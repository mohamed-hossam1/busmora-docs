# Sealed contrast seeds

> **Status:** Two contrast seeds sealed on 2026-12-11. **They are not held out and are not eligible for the 80% release gate.** The author has seen them, so they cannot serve as an independent held-out set. The real held-out partition starts at [T23 and T71](../held-out/README.md).
> **Purpose:** Preserve two authored contrast cases as a sealed regression and reviewer-calibration pair, outside the prompt-tuning set, while the independent held-out library is built.
> **Manifest:** [manifest.json](manifest.json).

This folder is deliberately **not** called held-out: a case authored by the standard author is a calibration seed, not independent evidence. Calling it held out would overstate the evidence and could let a future release claim an 80% gate from cases the author already knows.

## 1. Members

| Case | Language | Contrast | SHA-256 | Seal date | Use |
|---|---|---|---|---|---|
| `T07-X3` | Arabic | Healthy acquisition, weak repeat demand | `98955181…0d11ef` | 2026-12-11 | Reviewer calibration; regression contrast after unsealing |
| `T07-X4` | English | Conflicting prices, split capacity, no discount | `ae0d189d…622067` | 2026-12-11 | Reviewer calibration; regression contrast after unsealing |

Full hashes are in [manifest.json](manifest.json). `T07-X1` and `T07-X2` are open calibration cases in [Exemplar Cases](../Exemplar%20Cases.md).

## 2. What these seeds may and may not do

**May:**

- calibrate reviewers on the rubric and severity scale after the custodian unseals them;
- act as a regression contrast when a prompt or retrieval change is suspected of overfitting the open cases;
- demonstrate the sealing and unsealing procedure before T23.

**May not:**

- count as held-out cases or toward the ≥80% release gate;
- be described as independent evidence of generalization;
- be used for prompt authoring, model selection or retrieval tuning before unsealing;
- be merged into a held-out percentage or a release claim.

## 3. Rules

1. **Custodian access only.** The evaluation lead (workstream D) and the designated calibration scorers may read the files. Do not link them from prompt notes or tuning records.
2. **No tuning use.** The same ban as the held-out rule applies while sealed, even though the cases are not gate-eligible.
3. **Unseal for a named purpose.** Record the purpose, date and custodian. A calibration unsealing does not make the case held out.
4. **Do not reuse as held-out.** If a case is ever promoted, it must be re-authored, re-sealed and registered in [held-out/manifest.json](../held-out/manifest.json) by someone who did not write the prompts. Promotion by relabelling is forbidden.
5. **Replace only with a record.** Contamination, ambiguity or a broken fixture retires the seed; author a replacement and update the manifest. Never reuse the ID.

## 4. Verification

```text
# run from the task folder
sha256sum sealed-contrast/T07-X3.md sealed-contrast/T07-X4.md
989551815654df9a9d2eed7029a229815f276d013dbad7b51bf4ce53740d11ef  T07-X3.md
ae0d189df6f50a656a556d39c02f3dac8f7c1e5e6994c349827a060f7d622067  T07-X4.md
```

The manifest must match. A mismatch means the sealed file changed; re-seal it with a recorded reason.
