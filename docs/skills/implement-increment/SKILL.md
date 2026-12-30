---
name: implement-increment
description: Execute only an explicitly authorized increment of an approved Spec Kit feature, using the recorded design and acceptance checks.
---

# Implement Increment

## Guarded cycles

Follow `docs/engineering/guardrails.md` for v5 decisions. For a guarded increment, before editing run `python tools/ssw.py require <slug> <cycle> scope`. Stop on failure. Never fall back to a legacy route after a failed gate. Stop if the request differs from `initiatives/<slug>/controls/<cycle>/scope.json`. Change only the exact authorized files. Freeze the approved spec, plan, task list including checkboxes, verification settings and all other reviewed inputs. Report progress in chat. Never run `decide` or supply approval input. After implementation run `python tools/ssw.py verify <slug> <cycle>` and report its result. No successful verification means no acceptance. If the diff changes, verify again.

Read `planned.json` and `docs/engineering/information-architecture.md`. Within scope instrument executed operations to emit JSON Lines observations during guarded tests with `tools/ssw_flow.py` or a compatible adapter. Preserve approved flows, command configuration and independent tests. Never synthesize observations from the plan or reuse an earlier trace.

## Instructions

Run only when the user requests implementation of a particular increment. Resolve the feature directory and exact task IDs in design/delivery-plan.md and tasks.md. Read AGENTS.md, relevant constitution, the approved spec, plan, contracts, any design/review.md, and selected wiki evidence. If a prior decision is missing or its material content has changed, explain the affected boundary and resolve it with the user. Do not assume approval from a wiki note or successful agent run.

Implement the authorized scope using existing architecture. Add or update tests tied to the acceptance scenarios; where feasible write or validate a failing test before the fix, then observe it pass. Preserve independent acceptance expectations and test baseline. Use property/boundary tests for relevant invariants, and browser or CLI demonstrations where appropriate. Do not call simulated prototype evidence application verification. Use the guarded verification command above for an active cycle. For legacy work with a configured docs/engineering/verification.json, use `python tools/ssw_verify.py`. Do not weaken tests, skip failures, alter the configured verification gate, or change approved requirements just to get a pass. Additional necessary work beyond the authorized increment should be discussed and recorded before proceeding. Report progress at meaningful milestones: delivered behavior, current check, unexpected deviation and whether a decision is needed. Avoid streams of low-level tool narration. On failure, diagnose and retry only inside authorized scope; stop if evidence is missing, a material tradeoff arises or repeated attempts do not converge.

In a guarded cycle, report task status and evidence in chat. Save any requested review records only in `initiatives/<slug>/controls/<cycle>/evidence/`. Never edit approved task markers. Outside the guarded workflow, record test commands, results, skipped checks, requirement IDs and risks in design/verification.md and mark only completed tasks. Distinguish demonstrable progress from fully verified functionality. Read docs/engineering/decision-contract.md. Present a concise acceptance brief linking the actual diff, requirement-to-check evidence and a working result (or explicitly state why unavailable). Include commands, exit results, observed UI/CLI behavior and evidence paths; label skipped or unverified checks. Do not claim completion based only on an agent summary. No release approval is implied. Stop at the increment boundary. Do not commit, push, merge or deploy unless explicitly requested. An automated workflow may run a separate verification step and independent review.
