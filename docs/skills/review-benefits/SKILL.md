---
name: review-benefits
description: Evaluate operational impact, reconcile realized benefits or recommend the next investment against an initiative's agreed evidence and decision rules.
---

# Review benefits

## Guarded cycles

Follow `docs/engineering/guardrails.md` for v5 decisions. For a guarded evaluation use `python tools/ssw.py require <slug> <cycle> rollout`. If the prerequisite fails, report the blocker and withhold a decision recommendation. Flag any review deadline or overdue item. Reconcile every funded benefit ID with its outcome, quality, realized value, confidence and limit status. Include costs and the next action. Flag an expansion request for any uncertain or unmet result. Only a human decision at `benefits` closes this checkpoint. Write any requested guarded report only under `initiatives/<slug>/controls/<cycle>/evidence/`. Leave decisions to humans.

Reconcile `provenance.json` against the archived flow and deployed revision. Inspect each metric’s source record references and supporting evidence. Inspect the underlying report separately from the decision summary. Verify a financial claim against its financial metric and distinct reconciliation. Reproduce one calculation, identify exclusions and report missing information. A successful test trace alone cannot demonstrate operational impact.

## Instructions

Use `/review-benefits <slug> impact|realization|investment|all` with a single mode and natural-language scope, period and evidence references. For example, `/review-benefits allocation-rework all Compare the pilot with usual practice using the close reports and payroll reconciliation.`

Read `AGENTS.md`, `docs/engineering/decision-contract.md`, `docs/engineering/initiative-guide.md`, `docs/engineering/templates/review.md` and the existing `initiatives/<slug>/initiative.md`. For a guarded review use the approved rollout's archived commitments. Check original targets, dated amendments, rollout reviews and source records. Flag differences from newer working drafts. Ask if the initiative or mode is missing or ambiguous. For one mode, link prior findings and flag missing dependencies. For `all`, cover these three decisions separately in one review.

## Impact (stage 16)

For the service owner, check adoption, eligibility, assignment, missing data, comparison groups, follow-up and denominators. Include eligible nonusers per the agreed design. Reconcile totals and reproduce key calculations with deterministic tools where possible. Report the formula, units, denominator, calculation result and how it was checked. Without an adequate comparison, report observed change and leave attribution unknown. Do not claim a passed decision rule when uncertainty overlaps its limits. Compare change and harm with original limits. Separate observed differences from estimated contribution. Explain uncertainty and competing causes. Recommend accepting the evidence, retesting or holding. Convert unequal group counts to the same units before comparing. If the limits are drafts, label the comparison provisional and withhold any assertion that an agreed rule passed. A breached quality limit can warrant a hold despite apparent improvement in the main outcome.

## Realization (stage 17)

For the benefits owner, give one row per benefit ID across all releases. Show target, verified result, enabling action taken, owner, evidence, adverse effects and outstanding claims. Separate service gains, released capacity, avoided cost and reduced expenditure. Confirm financial claims with Finance records. Hours freed alone cannot establish payroll savings. Reconcile incremental implementation, adoption and operating costs over the same period. Count each benefit and shared cost once.

## Investment (stage 18)

For the sponsor, compare expected future benefits, remaining costs and risk against the best alternative. Recommend expanding, sustaining, redesigning, replacing or retiring. Identify evidence that would change the recommendation and the next owner and date.

## Output

Lead with any stop-rule breach, prescribed action and accountable owner. Show recommendations, alternatives and blockers. Link redacted sources, revision, period and actual checks. Mark unverified claims and missing evidence explicitly. Leave human decisions pending. Never authorize spending or change targets.

In read-only mode respond in chat. If the initiative is missing, report the blocker in chat without writing. Follow the guide's slug, path and evidence rules. Use the review date and create only `<YYYY-MM-DD>-<mode>.md` inside the guarded evidence directory above or, for legacy work, `initiatives/<slug>/reviews/`. Use the suffix `benefits` for `all`. If the review file exists, return the proposed review in chat. Never overwrite a review or edit approvals, plans or other files.
