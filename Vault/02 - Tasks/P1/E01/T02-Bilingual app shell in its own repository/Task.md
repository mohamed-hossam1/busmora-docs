# KAN-9 — Bilingual app shell in its own repository

- Plan ID: P1-E01-T02, Week 1. [KAN-9](https://ammaralaa470.atlassian.net/browse/KAN-9) is **In Review** as verified on 2026-12-11; the acceptance evidence below remains incomplete.
- Business capability: None. This is the shared frontend foundation.

## Acceptance criteria and plan

1. Switching Arabic and English updates the shell text, alignment and direction. Refresh preserves the locale.
2. The six approved routes resolve to honest empty states.
3. Today, Outcomes & Reviews and daily dashboard routes, navigation entries and labels are absent.
4. The shell works at phone width and by keyboard, with visible focus.
5. Mixed Arabic and English text, numbers and a link remain readable in both directions.
6. A failing required check blocks merging a proposed change.
7. Restricted bootstrap staging runs the shell. Week 1 dogfooding covers both locales, phone and desktop widths, and keyboard operation.
8. The lockfile pins resolved dependencies. CI runs lint, type checks, tests and a production build. Staging access is restricted independently of product login.

### Implementation plan

1. After approval, check live remote branches for P1-E01 and T02. Reuse matching branches or create the epic from the latest remote main and the task branch from the remote epic, following the [[01 - Rules/Task Lifecycle Protocol]]. The task PR targets the epic. Record Jira transition evidence immediately before implementation tests or code when Jira access is available.
2. In `busmora-web`, add a shared App Router product layout under the current locale segment, with top bar, responsive navigation and six actual pages mapped to the existing `ROUTES`. Use locale-aware links, visible active states and translated empty states for Marketing Director, Roadmap, Business Brain, Deliverables, Scheduling and Settings.
3. Reuse the existing `next-intl` catalogs, switcher, fonts and Cosmic/Lavender tokens. Use logical layout properties and bidirectional text isolation. Supply the base text, button and input components and source-owned shadcn/Radix primitives as applicable. Review at phone and desktop widths together.
4. Start the interactive work with focused browser acceptance checks and observe the expected failure before implementation. Cover both locale variants of all routes, direct visits, switching and refresh, removed routes, keyboard focus, and mixed-script text. Use a test fixture for the mixed-script example. Run frozen Bun install, lint, typecheck, browser tests and the production build in GitHub Actions. Verify that the required check on the epic branch blocks a failing PR.
5. Deploy to the team's access-controlled bootstrap staging and verify that an unauthorized viewer is denied access. Record the build revision, environment, reviewer, both locale runs, widths, keyboard operation, actual outcomes, defects and reruns. Preserve evidence for T07.

## Decisions

- The existing frontend is the starting point. Public landing work, product authentication, backend data and the full T10 component kit are excluded.
- Proposed OD-7 decision is to keep `next-intl` and existing Arabic/English locale URLs. This gives direct links and refresh a single source for the selected language. A separate translation library or benchmark is unnecessary for this change.
- Browser automation is proposed because URL navigation, focus and refresh depend on browser behavior. Supplement automation with a human review of visual alignment and mixed-script reading order.
- Sources: [T02 scope and acceptance](../../../../../planning/04-tasks-phase-1.md#p1-e01-t02--bilingual-app-shell-in-its-own-repository), [Week 1 completion contract](../../../../../planning/11-execution-contract.md#week-1-completion-contract), [Design System](../../../../../core/DESIGN-SYSTEM.md), [Frontend Technical Design](../../../../../core/FRONTEND-TECHNICAL-DESIGN.md).

## Open questions

- Confirm the staging target and access control with the team. Confirm who can enforce required GitHub checks on the epic branch.
- Jira has no comments or linked issues as of 2026-12-11; no Jira-only decision was found there.

## Changes and verification

- Implemented the shared workspace layout, six localized empty destinations and localized document titles in `busmora-web`. Reused the existing next-intl locale routing, language switcher and Design System tokens. Added the source-owned Button and Input via the shadcn CLI.
- Added locked Playwright and axe dependencies, browser acceptance tests and the frontend CI workflow. The web task branch now holds the changes for engineer review.
- Before implementation, the route structure check reported all six product destinations missing. The initial production-browser run passed six tests and exposed missing document titles, a language switcher name mismatch and a skip-link test that started with main already focused through the URL fragment.
- After the fixes, the production build and all nine Chromium tests passed. They covered the six routes in each locale, retired route 404s, bidirectional text, locale persistence, phone-width keyboard operation and serious or critical automated accessibility findings in both locales. TypeScript passed. ESLint reported zero errors and 23 existing marketing image warnings.
- AC6 remains open pending a GitHub CI run and verification that a required failing check blocks merging on the epic branch. Locking and local commands for AC8 are in place. AC7 and restricted staging access under AC8 remain open pending the staging target and team review. Manual visual and screen-reader review have yet to run.


### Code review follow-up

- The language link now includes the active query and fragment in its browser-rendered href. Chromium verified that the href opens the equivalent page in a new tab with repeated query keys and the fragment intact. The server-rendered fallback links to the equivalent localized pathname. A browser with JavaScript disabled cannot provide the fragment to the server.
- Aligned the Button and Input defaults with Design System heights, added shared page title and body text components, and applied the sticky header, rail border and differentiated current navigation treatment.
- The updated browser checks use the native Tab sequence and verify the relative layout of Arabic text, an English name, digits and a link in both directions. The final production build, TypeScript check and all ten Chromium tests passed. Lint passed for the affected files.
- Staging deployment, team dogfooding and GitHub merge blocking remain open. Review fixes are included in the published web task branch.

### Finalization audit (2026-12-08)

- Full local ESLint completed with exit code 0: 0 errors and 23 pre-existing marketing image warnings. TypeScript (`tsc --noEmit`) completed with exit code 0.
- The production Next.js 16.4.6 build completed successfully and generated all six workspace paths in both locales. The first sandboxed attempt compiled but could not spawn Next.js's TypeScript worker (`EPERM`); the unrestricted rerun completed successfully.
- Playwright ran against the production build: 10 Chromium checks passed, including both locale route sets, keyboard navigation at 320px, mixed-script order, retired route 404s and locale-switch query/fragment preservation after hydration.
- Bun is unavailable in the current shell, so `bun install --frozen-lockfile` and the exact Bun CI commands were not rerun locally. GitHub Actions has not yet run on the task branch.
- The browser-rendered language link preserves repeated query keys and the fragment. Its static server-rendered fallback cannot know the browser fragment, and does not retain query parameters before hydration. This remains a documented navigation limitation for review.
- AC6 is unverified until the GitHub workflow runs and branch rules actually reject a failing proposed change. AC7 and the access-restriction part of AC8 are unverified until the team identifies bootstrap staging, deploys this revision, proves an unauthorized viewer is denied, and records dogfooding in both languages and screen widths with keyboard use.
- Jira access was unavailable at the 2026-12-08 audit; it was restored by 2026-12-11. CI enforcement and staging evidence remain unverified in this record.

### Bootstrap staging decision pending

- The engineer confirmed on 2026-12-08 that the team's bootstrap staging environment is not yet selected and directed us not to deploy, create external resources, or alter GitHub settings without approval. AC6, AC7 and the unverified parts of AC8 remain pending.
- Approved architecture leaves cloud provider, region gate and deployment path open (SYS K-11, OD-2, OD-16). Week-1 T02 still requires an independently deployed, access-controlled web shell; T12 selects and hardens the later shared staging provider. No current record approves AWS or another provider for KAN-9.
- Candidate for a web-only Week-1 preview: Vercel with Vercel Authentication. The current deployment-protection documentation says Hobby supports Standard Protection for preview/deployment URLs, while protecting production domains requires Pro or Enterprise. Vercel's authentication documentation limits Hobby to one external user, so access for all four team members may require Pro seats or another access arrangement. This needs account-specific confirmation before selection; do not assume that a free Hobby project meets the four-person dogfooding requirement. Sources: [deployment protection](https://vercel.com/docs/deployment-protection), [Vercel Authentication](https://vercel.com/docs/deployment-protection/methods-to-protect-deployments/vercel-authentication), [Hobby conditions](https://vercel.com/docs/plans/hobby), [pricing](https://vercel.com/docs/pricing).
- Candidate if the team already owns an AWS bootstrap account: Amplify Hosting with branch access control. Current AWS feature documentation lists Next.js 16.2+ support and `proxy.ts`, but the existing app's cache/prefetch behavior needs a real deployment check. Branch protection is a shared username/password, so team identity and revocation are weaker than individual accounts. Current pricing advertises a $0 Basic tier with limits and a $20/month Pro tier. Sources: [Next.js support](https://docs.aws.amazon.com/amplify/latest/userguide/ssr-supported-features.html), [access control](https://docs.aws.amazon.com/amplify/latest/userguide/access-control.html), [pricing](https://aws.amazon.com/amplify/pricing/).
- Candidate for an existing Cloudflare setup: Workers with Cloudflare Access email allowlist. The current Next.js path recommends beta `vinext`, requiring compatibility checks and changes to this repository; it is more work for Week 1. Workers has a free tier and a paid minimum of $5/month; Access policy cost and domain ownership need account confirmation. Sources: [Next.js guide](https://developers.cloudflare.com/workers/framework-guides/web-apps/nextjs/), [Workers pricing](https://developers.cloudflare.com/workers/platform/pricing/), [Access protection](https://developers.cloudflare.com/workers/configuration/cloudflare-access/).
- Recommendation for approval: use a protected Vercel preview if the team's actual account can grant all four reviewers access at an accepted cost; prefer Amplify if an AWS staging account is already provisioned and the team wants one provider. This is a proposal, not an architecture decision or deployment receipt. Test anonymous denial and named team access before recording AC7/AC8.

## Delivery

- 2026-12-08: The engineer approved starting the recorded plan.
- Web base and PR target: `epic/P1-E01-delivery-base-and-early-evidence`. The branch was created from the verified GitHub `main` at `81a6ed8` and pushed to origin.
- Web task branch: `feature/P1-E01-T02-bilingual-app-shell-in-its-own-repository`, created from the published epic branch; code commit `ccb8d22` was pushed on 2026-12-08 and merged by web PR #1.
- Docs task branch: `feature/P1-E01-T02-bilingual-app-shell-in-its-own-repository`, rebased on `origin/epic/P1-E01-delivery-base-and-early-evidence` at `561ec56` for this Vault PR. The docs PR targets the corresponding epic branch.
- The web task commit `ccb8d22` was merged to `main` by web PR [#1](https://github.com/mohamed-hossam1/busmora-web/pull/1) at `5bc1f0c` on 2026-12-08, then reached the web epic branch through [PR #2](https://github.com/mohamed-hossam1/busmora-web/pull/2) at `11b7781` on 2026-12-11. The first PR targeted `main`, rather than the epic branch required by the current task lifecycle; record that delivery exception instead of claiming the intended PR target was met.
- Jira showed **Done** on 2026-12-11 (status category changed at 05:45 Africa/Cairo), then was moved to **In Review** after the docs PR opened, as required by the task lifecycle. The record does not yet contain proof of restricted staging, Week-1 dogfooding, or enforcement of failing CI checks. Treat AC6, AC7 and the staging-related parts of AC8 as unverified.
- Docs PR [#22](https://github.com/mohamed-hossam1/busmora-docs/pull/22) was opened from the T02 docs feature branch to `epic/P1-E01-delivery-base-and-early-evidence` on 2026-12-11. It remains open for review; its merge receipt is pending.

### Completion follow-up (2026-12-11)

- [Frontend CI run 48152895096](https://github.com/mohamed-hossam1/busmora-web/actions/runs/48152895096) completed successfully on the T02 web PR. Its recorded steps include `bun install --frozen-lockfile`, lint, typecheck, production build and Playwright tests. This verifies the CI execution part of AC8; the frozen install exercised the committed lockfile.
- The available GitHub account has `push` but no `admin` permission on `busmora-web`. The branch-protection API returned 404 and the repository rulesets endpoint returned no rulesets. Therefore the required-check merge block in AC6 has not been demonstrated. A repository administrator must configure the required `Verify frontend` check on the epic branch, and a deliberately failing proposed change must then be observed blocked before AC6 can pass.
- GitHub reports zero deployments and zero environments for `busmora-web`. The Vault has no selected bootstrap staging provider, protected URL or Week-1 shell dogfooding record. This does not rule out an unregistered external deployment; it means AC7 and the staging-access part of AC8 still lack evidence. The engineer's earlier instruction prohibits creating a deployment or changing GitHub settings without explicit approval.
- The next evidence needs the selected protected staging target, its deployed revision, an anonymous access-denial check, team review of Arabic and English on phone and desktop with keyboard, and a recorded result. The docs PR merge and verified hosting-service receipt are also pending before Jira can return to Done.
