---
name: implement-jira-task
description: "Discover and plan a Jira task with the engineer, document an implementation plan in the Vault, then implement after the engineer approves proceeding."
---

# Implement Jira Task

Read the shared [Task Lifecycle Protocol](../../../Vault/01%20-%20Rules/Task%20Lifecycle%20Protocol.md) and [Vault Conventions](../../../Vault/01%20-%20Rules/Vault%20Conventions.md). When invoked from a code repository, locate the active project's docs Vault (containing `00 - Home.md` and `01 - Rules/`); do not create a competing Vault. Use only relevant rules and specifications.

## Discover and agree

1. At the start of each activation, refresh the Jira issue context: title, current status, description, acceptance criteria, relevant comments/decisions, and linked prior work. Inspect relevant code, dependencies, tests, and the existing Vault record. Do not rely on Jira details copied from an earlier skill or conversation when current issue data is available. If Jira is unavailable, say so and use supplied ticket content for preparation; never invent issue details or status changes. If the ticket is completed, establish whether the engineer intends a follow-up or reopening before planning implementation.
2. Before grilling the engineer, explain three things in plain language: (a) what the task is meant to accomplish, (b) the skills and base knowledge the developer will need, and (c) the types of tools or models worth investigating and, when measurable claims drive the choice, benchmarking. Mark uncertain interpretations as assumptions. Keep the candidate categories relevant to the task; do not propose model research for work that does not involve models.
3. Start from the engineer's hypothesis. Challenge prescribed tools, failure states, and material assumptions. Ask focused decision questions with recommendations; resolve factual questions by inspection. Reuse conclusions and authorization already supplied. Use `grilling` for deeper discussion when useful, not as a mandatory second interview. Keep unanswered decisions explicit.
4. Before candidate research, check core architecture, team constraints, and target runtime configuration. For meaningful tool or model choices, invite the engineer's independent candidates while researching your own; compare attributed findings and agree the direction. Benchmark only when a measurable selection claim matters, in the ignored, dependency-isolated sandbox defined by the protocol. Use representative workloads and real Arabic data where relevant. Do not substitute documentation claims for runs. If a benchmark is blocked, record the uncertainty and surface it as an open question.
5. Record acceptance criteria, decisions, research/benchmark findings when relevant, and a concrete `Implementation Plan` in `02 - Tasks/<Phase>/<Epic>/T<NN>-<Task Title>/Task.md` (e.g., `02 - Tasks/P1/E01/T04-Research source and provider baseline/Task.md`). This existing Vault task record is the canonical plan; do not create a separate plan document unless the project has a specific requirement. Add lowercase `research.md`, `benchmark.md`, and `evidence/` only when useful.

## Plan review gate

After discovery, write or update the plan in the Vault, then post the plan to the engineer with a list of open questions that remain unresolved. Include the plain-language task summary, required knowledge, and relevant tool/model research or benchmark decisions so the plan can be reviewed in context. If there are no open questions, say so explicitly. **Stop before implementation:** do not transition Jira to In Progress and do not write implementation tests or production code until the engineer approves proceeding. If the engineer changes the plan, update the corresponding `Implementation Plan` and decision/open-question entries in `Task.md`, post the revised plan, and stop again for review.

## Implement and hand off

Only after the engineer approves proceeding, set up the task branch per the protocol's **Branch model** (create the epic branch if missing; branch sub-tasks from the parent ticket branch) and record the task branch and target branch in `Task.md`. Then transition Jira to **In Progress** immediately before the first implementation test/code and verify the transition. Record a failed or unavailable transition as pending. Apply the protocol's acceptance-driven Red → Green → Refactor loop, confirming the expected Red failure. If implementation reveals a material plan change, stop, update `Task.md`, explain the revised plan and open questions, and wait for approval before continuing that changed scope. Record honest check results and justified skips; documentation-only validation needs no artificial tests.

Continue routine work within the agreed scope. Discuss material changes to behavior, architecture, or scope with the engineer. Inspect touched code for concrete standards violations; use `migrate-outdated-practices` only if structural cleanup is needed.

Update the same task record with files, evidence, and outstanding work. Update `03 - Features/<feature-name>/Overview.md` only for an affected business capability, linking the task. Technical work creates no feature folder. Follow the protocol for linked docs/code PRs across repositories.

Leave changes uncommitted by default; honor an explicit delivery request without asking for the same permission again. Report what changed, verification, record paths, and unresolved items. Implementation completion is distinct from Jira Done; use `finalize-jira-task` when delivery or post-merge closure is requested.
