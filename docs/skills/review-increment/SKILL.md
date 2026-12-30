---
name: review-increment
description: Perform independent read-only review of an implemented increment against approved specification, architecture, criteria and actual verification evidence.
---

# Review Increment

## Guarded cycles

Follow `docs/engineering/guardrails.md` for v5 decisions. Review the approved task and file boundary with `python tools/ssw.py require <slug> <cycle> scope` and compare the actual revision with the latest verification evidence. Report a failed prerequisite, missing or stale proof, changed approved artifacts or out-of-scope edits as blockers. Return findings in chat for the owner to preserve under `initiatives/<slug>/controls/<cycle>/evidence/`. Stay read-only. Never approve the increment.

A clean review must cite the full ID of the latest successful receipt printed by `verify` for this exact snapshot. Ask the person preparing the acceptance packet to paste that ID into the `verification` field of `accept.json`. Check every approved task against actual results. The preparer must list the exact set of completed scope IDs in `accept.json` under `completed_tasks`. Missing or unapproved work blocks acceptance. If the receipt changes, repeat the review against the new evidence. Never write the packet yourself.

Compare the latest guarded observations to `planned.json` and actual code. Inspect a source-to-result example and at least one applicable exception. Check whether observations come from executed operations and whether tests assert the intended results. Report unobserved paths, misleading instrumentation and drift. Do not regenerate artifacts during read-only review.

## Instructions

Read AGENTS.md, the selected feature's spec.md, plan.md, tasks.md, the applicable control records and available design/review.md, delivery-plan.md and verification.md. Inspect the current diff against the intended baseline (including relevant untracked files). Verify important claims against the source and relevant wiki/ADR references. Review requirement coverage, architecture boundaries, bugs, regressions, failure states, test adequacy, financial accuracy where applicable, security and simplicity. Do not modify source, tests, approved artifacts, tasks or standards. Read docs/engineering/decision-contract.md. Lead with a concise acceptance readiness assessment (blocked, ready for human review, or unknown). Report only actionable findings with severity, affected requirement, actual file and line reference, impact, recommendation and evidence. Prioritize blocking issues, group duplicates, and distinguish material risks from style preferences. Do not hide real blockers to meet a length budget. Link to test outputs and demonstrate independent checks when safe and feasible. If no blocking findings, say so and state coverage limits. Do not write a long recap of the implementation. Explicitly distinguish observed failures from unverified risks. State whether blocking findings remain and identify checks not independently verified. A successful process exit is not a proof of review approval. The user decides whether to authorize fixes or accept the increment.
