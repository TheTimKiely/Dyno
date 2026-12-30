---
name: review-rollout
description: Review launch readiness or post-release adoption for one initiative, reconcile exposure with eligible work and flag stop conditions for the responsible operators.
---

# Review rollout

## Guarded cycles

Follow `docs/engineering/guardrails.md` for v5 decisions. For software readiness run `python tools/ssw.py require <slug> <cycle> accept`. On the process-only route require `fund` instead. Include rollback, monitoring, a stop rule, the adoption owner and the review interval in days. A human must authorize `release` before deployment. Before confirming rollout, run `python tools/ssw.py require <slug> <cycle> release`. For later adoption follow-up, require `rollout` and use the archived basis. Record actual deployment date, revision and group only from evidence. If a prerequisite fails, flag the blocker and withhold authorization. Still surface live incidents. A human confirms `rollout` to start the benefits review clock. Write any requested guarded report only under `initiatives/<slug>/controls/<cycle>/evidence/`. Leave decisions to humans.

Verify that monitored fields can be reconciled to the approved source definitions. Check whether each operational record can identify the deployed revision. Flag changes to data sources, missing observation channels and unexpected destinations.

## Instructions

Use `/review-rollout <slug> readiness` before launch or `/review-rollout <slug> adoption` afterward. Accept natural-language scope, period and evidence references. For example, `/review-rollout allocation-rework adoption Check the first close against the deployment receipt and ledger counts. Read-only.`

Read `AGENTS.md`, `docs/engineering/decision-contract.md`, `docs/engineering/initiative-guide.md`, `docs/engineering/templates/review.md` and the existing `initiatives/<slug>/initiative.md`. Check linked approvals, benefit rules, prior reviews and supplied sources. If the initiative or mode is missing or ambiguous, ask before writing. Do not invent a feature for a process-only trial.

## Readiness (stage 14)

- Check the accepted revision and verification results against authorized scope. For process-only work, use the authorized procedure, training, effective date and reversal plan instead of code or deployment artifacts. Confirm the baseline, eligible population, assignment method, rollout sequence, staff preparation and support.
- Check evidence of live monitoring, source reconciliation and rollback rehearsal. List each stop threshold, who watches it and who can pause or reverse the change.
- Recommend launch, narrower exposure or delay to the release and service owners. Flag missing prerequisites and identify the evidence needed to proceed. Merge approval alone cannot authorize launch.

## Adoption (stage 15)

- Verify the deployment receipt, revision, dates and affected groups. For each group reconcile eligible cases, assignment, access and actual use. Show counts and denominators. Separate bypasses, workarounds, incidents, duplicate events and missing observations. A missing usage event alone does not establish that a person skipped the tool.
- Compare live evidence with stop rules. Lead with any breach and the prescribed response, owner and urgency. Tell the operations lead whether to continue, support staff, repair measurement, pause or roll back.

## Output

Lead with the decision, recommendation, alternative and blockers. Link dated, redacted evidence. Distinguish checked, failed and unknown results. Name the next action, owner and due date or flag gaps. Leave human decisions pending. Never deploy, roll back or approve.

In read-only mode return the brief in chat. If the initiative is missing, report the blocker in chat without writing. Follow the guide's slug, path and evidence rules. Use the review date and create only `<YYYY-MM-DD>-<mode>.md` inside the guarded evidence directory above or, for legacy work, `initiatives/<slug>/reviews/`. If the review file exists, return the proposed brief in chat. Never overwrite a review or edit approvals, plans or other files.
