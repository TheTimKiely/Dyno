# Dyno v5 — Full methodology

**PyCharm Air · Junie · Spec Kit · Project wiki · Guarded delivery**

**Start with the decision that depends on the information.** For example, should Finance extend an allocation preview to the entire business? Trace corrections and late postings back to their source records. Verify that the software uses the agreed inputs and calculations. After rollout, use the operating records to determine what actually improved.

> Every stage produces an artifact optimized for a specific human decision. Routine checks can proceed within the approved boundary. Escalate exceptions to the person who can resolve them.

[Information flow](#information-flow) · [Decision gates](#decision-gates) · [Stage map](#stage-map) · [First cycle](#first-cycle) · [Optional automation](#optional-automation) · [Operating rules](guardrails.md) · [Air prompts](initiative-guide.md)

## Information flow

V5 adds information architecture to the existing seven decisions. The architect and data owner can use one metric to review a change from source to business consequence.

```mermaid
flowchart TD
    B["Fund eligible sources"] --> C["Approve the planned flow"]
    C --> E["Test the scoped change"]
    C --> F{"Do the flows match?"}
    E --> F
    F -->|No| G["Investigate the difference"]
    G -->|New source| B
    G -->|Changed rule| C
    G -->|Fix within scope| E
    F -->|Yes| H["Review and accept the change"]
    H --> I["Release and confirm rollout"]
    I --> J["Reconcile actual results"]
    K["Source records for the review period"] --> J
    J --> L["Review the investment"]
```

**Software route.** When a discrepancy appears, revisit the earliest affected decision. Resume only under current approvals. If work has already changed the original scope baseline, preserve the diff and follow the recovery instructions before reauthorizing.

| Question | Cycle artifact | What the reviewer must establish |
|---|---|---|
| What information do we use today? | `current.json` and reconciled sample | Which sources, fields and quality rules are credible? Mark any proposed source clearly. |
| What should the change do? | `planned.json` | Which dependencies, formulas, versions, implementation files and checks will deliver the funded measures? |
| What happened during verification? | Observations sealed by `verify` | Did the tested code actually exercise the expected paths? What behavior remains untested? |
| What happened in service? | `provenance.json` and redacted evidence | Which actual inputs, release and measurements substantiate the result for each benefit? |

The **process-only route** uses current information and actual provenance. It skips software design and code verification. On either route, an agent can prepare evidence. A person decides whether the evidence justifies the action.

For the exact contracts, see [information architecture](information-architecture.md). For changes under consideration, ask `/map-information` to follow the affected field forward to dependent measures and decisions.

## Decision gates

One initiative can have several cycles. A software cycle covers **one authorized increment**. For each subsequent increment, start a new cycle, reuse applicable evidence and obtain fresh decisions. For a policy or procedure change without software, choose the process-only route. That route uses `fund`, `release`, `rollout` and `benefits`.

| When | Gate or check | Evidence the owner reviews | What it permits |
|---|---|---|---|
| After 1–6 | `fund` | Business case, objective and benefit IDs, owner, action, budget, baseline, comparison, limits and current flow with eligible sources | Specify a funded feature or plan a process trial. |
| After 7–10 and task planning in 11 | `design` | Spec, plan, tasks, contracts, planned flow, measurement design and requirement-to-check mapping | Select the increment against a frozen design. |
| End of 11 | `scope` | Exact task IDs, permitted files including tests, exclusions and current worktree baseline | Implement this increment within those boundaries. |
| 12–13 | `verify` · automated | Approved commands, file changes, comparison of observed and planned dependencies and verification receipt | Submit the tested revision for independent review. |
| End of 13 | `accept` | Demonstration, independent findings, exact completed task IDs and latest successful verification receipt | Prepare release readiness. |
| 14 | `release` | Monitoring, rollback, stop conditions, adoption owner and number of days to review | Authorize introduction of the approved change. |
| 15 | `rollout` | Actual date, revision, group and operating evidence | Record exposure, archive the agreed basis and set the benefits deadline. |
| 16–18 | `benefits` | Results and source evidence for each benefit, quality, uncertainty, costs and proposed next action | Record the investment decision. Additional delivery requires its own cycle. |
| 19 and throughout | Learning review | Proposed wording, scope and supporting example | Adopt a specific improvement through the existing learning process. No extra runner gate. |

**Seven human decisions and one automated verification step** cover the software route. The stage map below identifies who should contribute. The runner records one named decision owner per gate. It does not authenticate the operator or collect every stakeholder's sign-off. Keep separate organizational approval and deployment controls where required.

## Stage map

**Core** means standard Spec Kit commands in Junie's syntax. **Assess** means the optional assessment extension. **Skill** means a starter-defined instruction under `.agents/skills/`. **Runner** means an executable check in `tools/ssw.py`. **External** covers people, test tools, operating systems and financial records. The [initiative guide](initiative-guide.md) gives complete example messages.

### A. Investigate and fund

| Stage | Artifact for review | Human decision | Support and checkpoint |
|---|---|---|---|
| **1. Business problem identification** | Brief with objective, affected population, observed gap, magnitude and cost of delay | **Service owner** — Is the problem material enough to investigate? | **Assess** `/speckit-assess-intake` and **Skill** `/load-context`. |
| **2. Business process analysis** | Current workflow, contrasting cases, information handoffs, rework and competing causes | **Process owner** — Where does the problem originate? Which cause should we test first? | **Assess** `/speckit-assess-research` and **Skill** `/map-service`. Staff validate the map. |
| **3. Information analysis** | Current flow, source inventory, field definitions, reconciled sample and quality gaps | **Data and process owners** — What can we trust? What needs observation or repair? | **Skill** `/map-service` and `/map-information` in `current` mode. **Assess** `/speckit-assess-define`. |
| **4. Alternatives analysis** | Comparison of doing nothing, changing procedures, reusing, buying and building, with cost, risk and reversibility | **Sponsor** — Which option deserves a test? What could change our minds? | **Assess** `/speckit-assess-shape`. **External** owners test estimates. |
| **5. Benefits realization planning** | Each benefit linked to metrics and sources, comparison, quality limits, owner action and review plan | **Benefits owner** — Can we detect the effect and realize the intended value? | **Skill** `/plan-benefits` in `plan` mode. **External** analyst checks the method. |
| **6. Investment authorization** | Initiative record, `current.json`, funding packet, supporting evidence and any assessment verdict | **Sponsor** — Fund the trial, investigate further, choose another option or stop? | **Assess** `/speckit-assess-decide` advises. **Skill** `/decision-review` summarizes. **Runner** `fund`. |

**Illustrative example.** A split preview can catch a reversed allocation. It cannot supply ownership information that arrives after close. Compare a UI change with earlier collection of ownership data. To claim a payroll benefit, verify the scheduling change and actual expenditure. A reduction in corrections can qualify as a service benefit on its own.

### B. Design, implement and verify

| Stage | Artifact for review | Human decision | Support and checkpoint |
|---|---|---|---|
| **7. Requirements engineering** | `spec.md` with stories, information needs, domain terms, requirement IDs, acceptance criteria and exclusions | **Product owner** — Will this behavior address the funded objective? | **Runner** require `fund`. **Core** `/speckit-specify` and `/speckit-clarify`. |
| **8. Functional and domain design** | Future workflow, conceptual model and prototype including failure and recovery states | **Users and process owner** — Are the rules workable in real cases? | **Skill** `/design-review` for interaction. **Core** clarification captures agreed behavior. |
| **9. Technical architecture** | `plan.md`, component boundaries, proposed data flow, contracts, failure handling and cost tradeoffs | **Architect** — Which design meets the constraints? What can be reused? | **Core** `/speckit-plan` and **Skill** `/design-review` for architecture. |
| **10. Information and measurement architecture** | `planned.json` with field dependencies, formulas, implementation paths and named tests. Sample reconciliation. | **Architect and data owner** — Can we reconstruct the metrics, including retries, missing observations and late corrections? | **Skills** `/map-information` in `planned` mode and `/plan-benefits` in `coverage` mode. **External** data owner checks samples. |
| **11. Implementation planning** | Quality checklist, `tasks.md`, analysis findings, design mapping, task and file list, demo and exclusions | **Architect**, then **engineering lead** — Is the design testable? Which one increment can proceed? | **Core** `/speckit-checklist`, `/speckit-tasks` and `/speckit-analyze`. **Runner** `design`, then **Skill** `/delivery-review` and **Runner** `scope`. |
| **12. AI implementation** | Working change, instrumented tests, diff and exceptions | **Engineering lead** — Does a discovery require a change of scope or design? | **Skill** `/implement-increment` after **Runner** requires `scope`. Stop on deviations. |
| **13. Independent verification** | Observed versus planned flow, test results, verification receipt, independent findings, completed tasks and demo | **Reviewer and product owner** — Accept, request correction or defer this revision? | **Runner** `verify`, **Skills** `/map-information` in `observed` mode and `/review-increment`, then **Runner** `accept`. |

Confirm acceptance examples independently of the generated code. In the allocation example, check both the $60/$40 preview of a $100 expense and the reporting path for one expense, one retry and one late correction. A green check establishes only what its commands actually test.

### C. Operate the service and reconsider the investment

| Stage | Artifact for review | Human decision | Support and checkpoint |
|---|---|---|---|
| **14. Release readiness** | Release plan, cohort, source monitoring, baseline, stop rules, rollback evidence and review interval | **Release and service owners** — Start, narrow or delay the trial? | **Skill** `/review-rollout` in `readiness` mode. **Runner** `release`. |
| **15. Deployment and adoption** | Deployment revision, access, actual use, missing observations, workarounds and incidents | **Operations lead** — Who was exposed? Continue, assist staff, pause or reverse? | **External** release tools and observation. **Skill** `/review-rollout` in `adoption` mode. **Runner** `rollout`. |
| **16. Operational impact evaluation** | Original comparison and limits, results traced to actual source records, uncertainty and alternative explanations | **Service owner** — Is the measured effect credible and sufficient? | **External** calculations and **Skill** `/review-benefits` in `impact` mode. |
| **17. Benefits realization** | `provenance.json`, result per benefit, owner action, financial evidence, adverse effects and actual costs | **Benefits owner and Finance** — What value is verified? Which claims remain open? | **Skills** `/map-information` in `provenance` mode and `/review-benefits` in `realization` mode. **External** service and expenditure records. |
| **18. Investment review** | Future benefits, remaining cost, risk, alternatives, recommendation and next action | **Sponsor** — Expand, sustain, hold, redesign or retire? | **Skill** `/review-benefits` in `investment` or `all` mode and `/decision-review`. **Runner** `benefits`. |
| **19. Organizational learning** | Proposed change to a definition, rule, test or procedure with evidence and scope | **Practice owner** — Which improvement should become durable guidance? | **Skills** `/capture-learning`, `/apply-learning` and `/wiki-audit`. **External** review on a later task. |

## First cycle

### Prepare the environment

Use the extracted kit's `START-HERE.md` to install or upgrade. Open the Git project root in PyCharm. In a trusted local Junie session, inspect `/commands` and `/skills`. Check project instructions and review the constitution before funding. In the terminal, inspect `specify extension list` for optional Assess. If absent, use `specify extension add assess`. If disabled, use `specify extension enable assess`.

For software, configure `docs/engineering/verification.json` with the project's real commands before design approval. Check how the tests will emit [flow observations](information-architecture.md). Review what will execute. Run `python tools/ssw_verify.py --check-config` to validate configuration and `python tools/ssw_verify.py` to observe a baseline. Neither creates a guarded verification receipt.

Keep the same checkout and external decision store across the cycle. The default base is `~/.ssw-v4`. If setting `SSW_STATE_DIR`, choose an absolute location outside the project and use it consistently. See [guardrails](guardrails.md) for the trust boundary, supported paths and recovery.

### Open a cycle and prepare the first packet

Run from the repository root. The following commands use a hypothetical allocation pilot. Substitute your own identifiers. If running the supplied `practice.py` exercise, its cycle is already initialized.

```powershell
python tools/ssw.py init allocation-rework pilot
python tools/ssw.py status allocation-rework pilot
```

For a process change choose `python tools/ssw.py init allocation-rework procedure --process-only` instead. Use that cycle identifier throughout. The process route skips software gate checks and all guarded software launch commands.

Initialization creates blank JSON proposals under `initiatives/allocation-rework/controls/pilot/` and an empty `evidence/` directory. Create the [initiative record](templates/initiative.md) at `initiatives/allocation-rework/initiative.md`. Work through stages 1–6. Complete `fund.json` and `current.json`, show the objective and benefit IDs in the initiative record and provide actual supporting files. Reconcile each benefit with one or more metrics and their root sources. The current map may also list clearly identified proposed sources for sponsor review. Each packet names its owner and evidence. Report open blockers until they are resolved.

### Inspect one flow at a time

Run the first command during funding preparation. Use the second after drafting the software design and the third after successful guarded verification. Replace `M1` with a real node ID, or omit `--focus M1` for the whole view. In HTML the focus selects the initial node. Markdown limits the diagram to its upstream and downstream paths. These commands write review artifacts under the cycle's `evidence/` folder. Markdown includes a Mermaid diagram. `--html` selects an interactive offline view.

```powershell
python tools/ssw.py flow allocation-rework pilot --view current
python tools/ssw.py flow allocation-rework pilot --view planned --focus M1 --html
python tools/ssw.py flow allocation-rework pilot --view observed --focus M1 --html
```

The generated filenames use `flow-current`, `flow-planned` or `flow-observed` with the selected extension. Regenerating a view replaces that export. Keep dated reviews separate. The observed view shows the graph matched by a successful test run. Owners, descriptions, formulas and benefit links are annotations from the plan. They are not discovered at runtime.

Read upstream to explain a number and downstream to find affected consumers. Verify the cycle and version before reusing an export. Keep sensitive inputs in the source system. An export is a view of the evidence. A decision requires the interactive gate.

### Use the same review pattern at every human gate

Run these **separately**. Stop after a failure or rejection. The middle command belongs to the human decision owner.

| Action | Example terminal command |
|---|---|
| Check the draft and prior decisions. Inspect the referenced evidence. | `python tools/ssw.py check allocation-rework pilot fund` |
| Human only. Review the exact packet, approve or reject interactively and give a reason. | `python tools/ssw.py decide allocation-rework pilot fund` |
| Require a current approval before relying on it. | `python tools/ssw.py require allocation-rework pilot fund` |

Replace `fund` with the next applicable gate from the first table. The journal records each human decision. Never feed a scripted answer to `decide`. An agent can prepare a [decision brief](decision-contract.md) and, on separate request, draft JSON inputs. A positive Assess verdict, working draft or chat message carries no gate authority.

### Freeze design and authorize scope

1. Require `fund` before specification. Use the [Air examples](initiative-guide.md). Check the active Spec Kit directory. Put stable IDs in the specification. In `design.json`, map each `FR-001`-style requirement to its funded objective and benefit. Map every `AC-001`-style criterion to a named command in the verification configuration.
2. Complete the plan, contracts, measurements, `planned.json`, task list and consistency review before deciding `design`. Reuse source definitions exactly as funded. For each derived field include its calculation, version, unit, implementation path and configured check. Examine the changes in nodes, downstream dependencies and affected benefits during design review. If using a feature delivery plan, complete it before this decision. After approval, keep these files frozen, including task checkboxes.
3. Ask `/delivery-review` for one increment. Record exact task IDs such as `T001`, allowed project-relative files and exclusions in `scope.json`. Review the actual baseline before approving `scope`. Keep post-design planning evidence under the cycle's `evidence/` folder.
4. If the design changes, stop and recheck the affected approvals. A changed scope baseline calls for restoration of the reviewed baseline or a new cycle. Do not reset the baseline around unreviewed changes.

### Implement and accept

Require `scope` before editing. Use `/implement-increment` with the specific cycle and task IDs. Direct Spec Kit implementation or convergence can modify the task list. Keep those commands outside guarded delivery. Use the active cycle's evidence folder for new reports. Store progress outside the frozen task list.

```powershell
python tools/ssw.py require allocation-rework pilot scope
```

After implementation, run the guarded checks.

```powershell
python tools/ssw.py verify allocation-rework pilot
```

The runner compares the worktree to the approved file boundary and runs the configured checks. Instrument the real paths under test to emit JSON Lines using the optional `tools/ssw_flow.py` adapter or the event format in the [flow guide](information-architecture.md). The runner supplies the trace path, run ID and command name through `SSW_FLOW_TRACE`, `SSW_FLOW_RUN` and `SSW_FLOW_CHECK`. Missing observations or a disagreement in node IDs, fields, input links or versions blocks verification. Confirm the test assertions check actual values. Matching dependencies alone cannot establish mathematical correctness or detect a path the instrumentation omitted.

A failed check, an unexpected path or a changing snapshot blocks a passing receipt. Have a fresh reviewer examine the actual diff, test adequacy, demo and latest full receipt ID. Keep the reviewer read-only. In `accept.json` include the reviewer, findings, `completed_tasks` matching the approved IDs, and the full latest successful receipt ID in `verification`. Reference the review evidence. Any later implementation change requires new verification and independent review before acceptance.

### Release, observe and close

Complete `release.json` with the rollout plan, safeguards and review interval. Require `release` before any deployment. Operational systems perform the change. A release receipt alone cannot establish exposure. Record the actual deployment date, revision and group in `rollout.json` and provide evidence. The approved rollout archives the decision basis and schedules the benefits review relative to the deployment date.

```powershell
python tools/ssw.py due
```

Run `due` regularly or schedule it through your own scheduler. It inspects the external register for this checkout, including unresolved guarded deployment attempts and overdue reviews. A nonzero result requires attention before another guarded deployment. It cannot itself make the review happen. If a guarded deployment command fails, inspect actual operational records. Record any exposure as a rollout. **Only if no exposure occurred** may a human run `python tools/ssw.py reconcile allocation-rework pilot` and provide supporting evidence before retrying.

Use the archived commitments for the later benefits review. Preserve the original referenced cycle evidence alongside any new reports. Complete `provenance.json` with the actual deployment revision. For each benefit identify the operational run, approved metrics, redacted record or batch references for all upstream sources and an underlying report separate from the decision summary. A financial claim also needs a financial metric and a distinct reconciliation. Mark unverified claims as uncertain. Recalculate a sample result from those records. In `benefits.json` account for every funded benefit ID and record the investment decision. The runner blocks `expand` if any declared result lacks supported evidence or has an unmet or unknown limit. Analysts and owners must evaluate the evidence underlying those declarations.

**Worked example · simulated close.** Count each eligible expense once, even if it was retried under the same ID. Compare equal periods and cohorts using the original rules.

| Measure per 100 expenses | Comparison | Pilot | Judgment |
|---|---|---|---|
| Corrections | 12 | 7 | Five fewer. The goal was at least three fewer. |
| Late postings | 2 | 4 | Two more. The maximum permitted increase was one. |

Hold expansion, investigate delays and keep payroll savings unverified. An approved `hold` records that the decision was made. It does not award the benefit or fund a new cycle.

## Optional automation

The runner checks transitions it controls. It cannot intercept a direct IDE command or a separate deployment service. The optional wrapper uses `python tools/ssw.py run <slug> <cycle> <operation> -- <executable> <arguments>`. Review the external command and permissions first. After-the-fact detection cannot undo writes or a deployment.

| Operation | Required decision | Additional behavior |
|---|---|---|
| `specify` | `fund` | Before scope review only. Checks the observed diff for edits outside `specs/` and `.specify/feature.json`. |
| `build` | `scope` | Rechecks the boundary and runs guarded verification after a successful command. |
| `deploy` | `release` | Requires a clear due check and records the attempt. Resolve the actual outcome before retrying. |

For the supplied optional engineering workflow, first secure the `scope` receipt. Use a terminal with the same project and decision store. Ensure the chosen builder and reviewer CLIs are installed and authenticated.

```powershell
$env:SSW_INITIATIVE = 'allocation-rework'
$env:SSW_CYCLE = 'pilot'
specify workflow run workflows/reviewed-increment.yml
```

Before taking the scope snapshot, confirm that transient Spec Kit run state under `.specify/workflows/runs/` and tool caches are ignored by Git. Keep the same environment variables for the entire run. The workflow checks scope before the builder, verifies the result and rechecks scope after independent review. Choose optional builder and reviewer inputs when needed. Inspect all findings, preserve the review evidence and return to the human `accept` decision. No acceptance, release or investment decision is delegated to the workflow. Compare agents on identical work using check results, regressions, review effort, time and cost.

## References

- [Spec Kit in Junie](https://github.github.io/spec-kit/integrations/junie.html) · [Core commands](https://github.github.io/spec-kit/reference/agentic-sdd.html) · [Workflow CLI](https://github.github.io/spec-kit/workflows/cli.html)
- [Idea assessment](https://github.github.io/spec-kit/guides/assessment.html) · [Assessment prerequisites and verdicts](https://github.github.io/spec-kit/reference/agentic-assessment.html)
- [Junie in Air](https://junie.jetbrains.com/docs/junie-in-air.html) · [Project skills](https://junie.jetbrains.com/docs/agent-skills.html) · [Project guidelines](https://junie.jetbrains.com/docs/guidelines-and-memory.html)
- [Initiative template](templates/initiative.md) · [Review template](templates/review.md) · [Additional practice case](examples/allocation-rework.md)
