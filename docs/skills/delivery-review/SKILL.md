---
name: delivery-review
description: Review approved Spec Kit design and task artifacts and produce a small demonstrable delivery sequence with acceptance checks.
---

# Delivery Review

## Guarded cycles

Follow `docs/engineering/guardrails.md` for v5 decisions. Before proposing guarded implementation run `python tools/ssw.py require <slug> <cycle> design`. Stop on a missing or stale approval. Never run `decide`. Identify the exact task IDs, project-relative file paths including tests, and exclusions. Return the delivery brief in chat or, on request, save a new report in `initiatives/<slug>/controls/<cycle>/evidence/` and reference it in the scope proposal. Never add or change design/delivery-plan.md after design approval. Once a scope draft exists, run `python tools/ssw.py check <slug> <cycle> scope`. Show all discrepancies. A passing check permits a human scope decision only. Keep the approved spec, plan and task list frozen.

Identify implementation paths, checks and instrumentation needed for the approved flow. Keep independent assertions protected where practical. Include all intended code and test changes in the exact scope. Never expand scope to alter a flow after approval.

## Instructions

Read the named feature's spec.md, plan.md, tasks.md, contracts and any design/review.md. Verify that decisions were actually approved or identify outstanding questions. Inspect existing test conventions and commands. Do not change production source. Map each significant requirement to task IDs and a concrete acceptance example; include relevant negative cases and existing behavior to preserve. For non-testable requirements, identify the human review or other evidence.

Read docs/engineering/decision-contract.md. Group tasks by story or scenario into small end-to-end demonstrable increments that respect prerequisites. Avoid artificial horizontal slices when a working behavior can be delivered; explain foundational work that is genuinely required. Include dependency relationships and explicit acceptance checks. For each increment distinguish executable checks from human judgment. Give each an ID, exact task IDs, changed boundary, outcome the user can see, applicable commands and acceptance evidence. Explicitly exclude later work. Only in an unguarded legacy review, create or update design/delivery-plan.md and, when useful, delivery-plan.html. If a design or task inconsistency is found, propose the source artifact fix; do not silently change the contract. Remind the user to run /speckit-analyze after task changes. Review in Plannotator if requested. Ask for approval of the specific increment. Legacy approval notes may be added to design/review.md after explicit human approval. Guarded cycles use the external ledger instead. Identify any changed artifact requiring renewed review. Stop before implementation.

Lead with the increment decision: what the user will be able to do, exact scope exclusions, test/evidence plan, dependencies, blockers and model/agent recommendation if it materially matters. Use a dependency diagram or thin story map where helpful. Full task lists are supporting evidence. Do not require the user to approve every implementation detail when an approved increment and deterministic acceptance checks suffice.
