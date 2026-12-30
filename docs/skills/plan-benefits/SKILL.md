---
name: plan-benefits
description: Draft benefit dependencies and evaluation rules at stage 5 or check a feature design against those measures at stage 10. Identify unsupported claims before rollout.
---

# Plan benefits and check measurement coverage

## Guarded cycles

Follow `docs/engineering/guardrails.md` for v5 decisions. For `fund`, propose stable objective and benefit IDs, owner, measure, baseline, comparison, target, quality limit and operational action. Before guarded design coverage run `python tools/ssw.py require <slug> <cycle> fund`. Block design handoff if authorization is absent or stale. For `design`, trace each requirement to the funded objective and benefit and each criterion to a configured executable check. Show the architect unresolved gaps. Never change a previously approved input.

For `fund`, reconcile benefit IDs and measurable outcomes with `current.json`. For software coverage, compare the intended `planned.json` paths with the named checks, field-level observations and formulas. Request `/map-information` review of source gaps. Keep the flow files outside this skill’s edits.

## Instructions

Use one mode per request. Interpret any additional instructions as natural language.

- `/plan-benefits <slug> plan [context]` — for example, `/plan-benefits allocation-rework plan Reduce corrections without delaying posting.`
- `/plan-benefits <slug> coverage <feature-path>` — for example, `/plan-benefits allocation-rework coverage specs/001-cost-allocation/ Read-only.`

Read `docs/engineering/initiative-guide.md` and `docs/engineering/decision-contract.md`. Resolve the slug as one safe directory name under `initiatives/`. Ask for any missing or ambiguous slug, mode or required feature directory. Read `initiatives/<slug>/initiative.md` and relevant decision evidence. Follow a read-only request by returning the draft in chat with no file changes. Otherwise write only the selected output below. Preserve approvals, original targets, history and unrelated content. Use redacted references.

## Plan — stage 5

Use the problem definition, service map, proposed option and available history. If the record is missing, start from `docs/engineering/templates/initiative.md`. Update only its working **Benefits plan** section. Preserve stable benefit IDs across features. Propose dated amendments for approved items without replacing them.

1. Map the intervention to changed behavior, operational effect, management action and intended benefit. For each link identify the owner, assumption and evidence that could disprove it. Distinguish service improvement, capacity, avoided cost and reduced expenditure. Specify what Finance would need to substantiate a money claim and avoid counting a gain twice.
2. For each benefit specify eligible work, assignment unit, denominator, outcome and quality measures, baseline period, comparison, sample rationale, follow-up, minimum worthwhile gain, maximum harm, early stop rule, reviewer and decision date. Keep eligible nonusers in their assigned groups. State attribution limits and possible confounders.
3. Link sources, completeness checks, projected range and incremental delivery, adoption and operating costs. Flag guesses as proposals, unknowns as gaps and inadequate baselines as a reason to collect evidence first. Ask the benefits owner whether the plan is measurable and actionable. Request analyst review of the comparison.

## Coverage — stage 10

Require an existing benefits plan. Confirm the named feature belongs to the initiative. Read its spec, plan, data model, contracts and available test evidence. Resolve conflicts or missing links before drawing conclusions.

For a guarded cycle, put a new `<YYYY-MM-DD>-coverage.md` in `initiatives/<slug>/controls/<cycle>/evidence/`. Legacy coverage uses `initiatives/<slug>/reviews/`. Use `docs/engineering/templates/review.md` and the actual review date. Follow the guide's collision rule. Never overwrite an existing review or edit feature files.

- Trace each benefit ID and measure to source fields, events, identifiers, timestamps, transformations, audit trail, reconciliation and an executable test or proposed test case. Include eligibility, assignment, access and actual use.
- Work through a source-to-report example including missing records, a retry and a late correction. Show expected counts and totals alongside available observations. Label simulated examples and unexecuted checks. Separate design coverage from verified behavior.
- Identify unsupported claims, missing instrumentation, owners and corrective work for stage 11. Ask the architect and data owner whether the results can be reconstructed and which gaps block the design.

Finish either mode with a concise decision brief, evidence links and revisions, blockers and next action. Do not infer approval or authorize spending, implementation or release.
