---
name: decision-review
description: Convert the current workflow stage into a concise decision-ready view with linked evidence, open choices and explicit approval boundaries.
---

# Decision Review

## Guarded cycles

Follow `docs/engineering/guardrails.md` for v5 decisions. For a guarded cycle, use `python tools/ssw.py check <slug> <cycle> <stage>` for readiness and `python tools/ssw.py require <slug> <cycle> <stage>` for actual authorization. Report the precise decision, owner, scope, reviewed inputs and blockers. Only the human can use interactive `decide`. Never run it, supply a response, write approval records or treat a chat response as a gate. The external ledger is authoritative. Only on separate request, draft the pending inputs at `initiatives/<slug>/controls/<cycle>/<stage>.json`. Never write gate timestamps or ledger entries.

Include the affected flow and concrete evidence for the selected decision. Call out changes to source eligibility, dependencies, formulas, units and consumers. Flag any gap between an approved plan, a recorded test and a reported result.

## Instructions

Read docs/engineering/decision-contract.md and the named stage, applicable constitution and approved decisions. For feature reviews read the selected feature artifacts. For initiative reviews read docs/engineering/initiative-guide.md, the specified initiatives/<slug>/initiative.md, dated reviews and relevant assessment evidence. Prefer the named initiative over the last active feature. Verify that the selected feature is linked before using it. If no active feature exists (for example a pre-spec question), use the actual project context and avoid inventing a feature path. If the stage or target is ambiguous, ask. This skill supplements Spec Kit; do not execute its commands or implement code automatically.

Identify what decision is genuinely necessary and the next dependency. Check authoritative artifacts for ambiguity, conflicts and evidence. Produce the smallest useful review view: one screen of decision, recommendation, material alternatives, evidence links/revisions, blocking questions and next action; show all blockers, offer source details on demand. For visual questions, tell the user which artifact to inspect or produce a local non-production review view when asked. Use existing spec, plan, design and task files as sources, not competing requirements. A routine automated check can simply report its result and next action.

If the user is evaluating requirements, prioritize user stories and independent acceptance scenarios rather than a long narrative. Ask one high-value question at a time. For architecture and implementation decisions, use the concrete artifacts and test results. Include only evidenced claims, label simulation and unknowns, and do not certify unexecuted checks.

Do not change code, tests, standards or canonical Spec Kit artifacts. For legacy records outside guarded cycles only, document a human's explicit feature decision in design/review.md or append the stated business decision to the initiative's Decision history. Never translate these notes into guarded approval. Include the human owner, date, decision ID, supporting evidence, limits and next review. Preserve prior entries. When no initiative or feature applies, use the relevant project decision record with exact scope and evidence/revision, then identify which source artifacts need synchronization. Apply changes only with authorization; flag material changes requiring renewed review. A generated brief is not itself approval. No stage transition that requires a human gate without explicit approval.
