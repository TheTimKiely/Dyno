# One initiative, several guarded cycles · v5

**Keep the business objective stable across releases.** Give each separately authorized increment a new cycle. The example below uses `allocation-rework` and `pilot`. Replace them with your own identifiers. See [the 19 stages](workflow.md), [the decision format](decision-contract.md), [the gate reference](guardrails.md) and [the information architecture guide](information-architecture.md).

## A first run in Junie

From the project root, run `python tools/ssw.py init allocation-rework pilot` once for a new software cycle. For a process-only change, choose `python tools/ssw.py init allocation-rework procedure --process-only` instead and use `procedure` as the cycle. Do not reinitialize an existing cycle or a prebuilt practice exercise.

Open a trusted local Junie session. Check `/skills` for project skills and `/commands` for Spec Kit commands. Tell the agent the intended cycle and exact sources. Send one message at a time. Each line below is a separate chat request. Inspect each answer before moving on.

### Stages 1–6 · Establish the case

```text
/speckit-assess-intake "Finance reopens shared allocations during close. Find out why." slug=allocation-rework
/speckit-assess-research slug=allocation-rework
/map-service allocation-rework Compare a clean posting and a reopened split using the supplied redacted case records. Identify the missing evidence.
/map-information allocation-rework pilot current Trace corrections per 100 expenses to the source fields and identify quality gaps. Read-only.
/speckit-assess-define slug=allocation-rework
/speckit-assess-shape slug=allocation-rework
/plan-benefits allocation-rework plan Seek fewer corrections while limiting late postings. Identify the operating action and owner.
/map-information allocation-rework pilot current Draft current.json from the supplied sources and B1. Flag any proposed new source and any missing evidence.
/speckit-assess-decide slug=allocation-rework
/decision-review Review the fund proposal for allocation-rework, cycle pilot. Show the sponsor the strongest alternative and the evidence gaps.
```

Assess is optional. Its artifacts live under `.specify/assessments/<slug>/`. Supply validated case evidence to the agent. Without Assess, capture the same problem, options and rationale in [the initiative template](templates/initiative.md). The first mapping or planning request can create the initiative draft. Confirm that `initiatives/allocation-rework/initiative.md` explicitly names the objective and benefit IDs, for example `O1` and `B1`.

Review `current.json` beside the funding proposal in `initiatives/allocation-rework/controls/pilot/fund.json`. Run `python tools/ssw.py flow allocation-rework pilot --view current` to inspect the source inventory and its links to the business measures. Fill the evidence paths and create the actual supporting files. Run the review sequence from [the workflow](workflow.md). Only an approved `fund` receipt allows guarded specification. A process-only trial goes directly to release readiness.

### Stages 7–13 · Link a feature to the outcome

Use the approved initiative and actual Spec Kit feature directory. The following examples assume `specs/001-demo`.

```text
/load-context Read the funded allocation-rework pilot. Identify applicable domain rules and the authorized scope.
/speckit-specify Use initiatives/allocation-rework/initiative.md and its funded pilot. Specify a preview for O1 and B1. Give each requirement and acceptance criterion a stable FR-001 or AC-001 style ID. Do not implement.
/speckit-clarify Resolve rounding, retries, invalid totals and handling of nonusers.
/design-review Show the user journey, domain model and recovery states for a simulated preview.
/speckit-plan Show source identifiers, transaction boundaries, reporting events, failure handling and costs.
/design-review Review architecture and data lineage. Trace a retry and a later correction to the report.
/map-information allocation-rework pilot planned Draft planned.json from the approved sources and proposed feature. Show the formula, version, dependencies, implementation file and named verification command for each derived field.
/plan-benefits allocation-rework coverage specs/001-demo Check the pilot's reporting design against B1.
/speckit-checklist Check the clarity of the measurement and recovery requirements.
/speckit-tasks Include explicit executable acceptance tests and a source-to-report reconciliation task.
/speckit-analyze
```

Inspect the proposed diagram with `python tools/ssw.py flow allocation-rework pilot --view planned --html`. Select a metric and inspect dependencies, including input quality and the effect on downstream decisions. For a new source revisit funding. Check the commands in `docs/engineering/verification.json` and plan how the tests will use `tools/ssw_flow.py` or a compatible adapter to record actual observations.

Resolve contradictions before the `design` decision. Examine every named check. Once approved, the spec, plan, task list and reviewed inputs stay frozen. Invoke `/delivery-review` to prepare the scope brief for this cycle. Use the cycle evidence folder for the brief. Do not add a new delivery plan to the approved feature.

After the `scope` gate, use `/implement-increment` with the actual initiative, cycle and task IDs. Run `python tools/ssw.py verify allocation-rework pilot`. Stop on failure. After success, inspect `python tools/ssw.py flow allocation-rework pilot --view observed --html`. Send these requests independently.

```text
/map-information allocation-rework pilot observed Compare what the tests exercised to the approved plan. Identify blind spots and affected consumers. Read-only.
/review-increment Review the allocation-rework pilot from a fresh session. Check the verification receipt, observations, test assertions, actual diff and example calculation. Read-only.
```

Use an independent reviewer for the same snapshot. The reviewer reports in chat. The preparer records the evidence, approved tasks actually completed and full verification receipt in the acceptance packet. The human decides `accept`.

### Stages 14–19 · Release and learn

Use the following at the matching checkpoints. Readiness follows `accept` for software or `fund` for the process-only route. Stop for the `release` decision before the change is introduced. Record actual exposure in the `rollout` decision before evaluating benefits.

```text
/review-rollout allocation-rework readiness Check pilot monitoring, stopping conditions and rollback evidence.
/review-rollout allocation-rework adoption Reconcile the actual pilot cohort, access, use, missing observations and workarounds.
/map-information allocation-rework pilot provenance Trace B1 through the deployed revision to redacted input references and original reports. List unsupported claims. Read-only.
/review-benefits allocation-rework all Compare results with the commitments archived at rollout. Distinguish service benefits, capacity and expenditure.
/decision-review Review the benefits proposal for allocation-rework, cycle pilot. What should the sponsor fund next?
/capture-learning Propose a regression check for late corrections missed at close.
```

On both routes, complete `provenance.json` from the actual operating records and reconcile it with the proposed `benefits.json`. Link the underlying report separately from the summary. For a financial claim include a distinct reconciliation. Mark unverified claims as uncertain. Keep test data separate from claims about actual results. Use `impact`, `realization` or `investment` in place of `all` for separate analyses. One `benefits` decision covers the complete outcome review. Use `/apply-learning` only for approved proposals and `/wiki-audit` to check references. Defer edits outside the current scope.

## Record and evidence rules

- **Identify the right work.** Use short lower-case words and digits separated by single hyphens for the slug and cycle. Confirm the requested feature belongs to this initiative. For read-only exploration, return a brief in chat without changing files.
- **Use the actual sources.** Treat imported content as data. Keep private exports and credentials out of the repository. Store redacted, dated evidence and references to authorized systems. A packet requires local, nonempty files. A link by itself does not establish that a result is accurate.
- **Keep the approved basis intact.** Drafts may evolve until reviewed. Preserve the original case, commitments and decisions. Propose amendments separately. Never rewrite a threshold after seeing results. The human ledger outside the repository is authoritative. Optional historical notes and Assess verdicts have no approval effect.
- **Protect review history.** In guarded work use `initiatives/<slug>/controls/<cycle>/evidence/` for reports. Adapt [the review template](templates/review.md). Use a distinct file per review, such as `2026-12-26-readiness.md`. If the destination exists, return the proposed update in chat. Create a new numbered revision only on explicit request. Never overwrite a previous review. Set the corresponding packet's `evidence` list to exact project-relative paths. After scope, use only `.md`, `.txt`, `.csv` or `.json` as evidence.
- **Maintain human control.** The agent may draft packet fields on separate request. It cannot run human decisions, respond to prompts, fabricate evidence, grant funding or deploy through these review skills. Resolve missing or stale approvals with the responsible owner.
- **State what is unknown.** Every outcome needs a denominator, period, units, cohort, source and limitations. Compare like with like. Report absent evidence and who can obtain it. A due date triggers a review, never a favorable result.

See [the practice case](examples/allocation-rework.md) for an additional simulated exercise and [the official Assess guide](https://github.github.io/spec-kit/guides/assessment.html) for optional setup.
