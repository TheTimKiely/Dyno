# Practice run · Shared expenses at close

Use this fictional case in a disposable project. All dates, roles and figures below are simulated. No spend, deployment or approval has occurred. The exercise tests judgment and evidence handling. Use one command at a time in Junie chat. Run Parts 1 and 2 in order with write access in the disposable project. They create the simulated initiative and its draft plan. Run Parts 3 and 4 read-only against those drafts. Leave every decision pending and treat every limit as proposed for this exercise. Keep the answer key out of the agent context.

## Part 1 · Diagnose

Finance repeatedly reopens shared expense allocations. For case E101, the analyst received the ownership split before close and posted $60 and $40 against a $100 expense. E102 was posted 50/50, then corrected to 60/40 after an owner sent a late email. E103 was posted with a reversed split even though the authoritative 60/40 instruction was already available. An E103 confirmation retry has the same posting ID as its first attempt. Expense ID, posting ID and correction date are available in the ledger. Email receipt times are incomplete.

```text
/map-service allocation-rework Use docs/engineering/examples/allocation-rework.md, Part 1 only. Create a simulated service map. Which failure would a preview actually address?
```

## Part 2 · Plan

The close manager wants at least 3 fewer corrected expenses per 100 eligible expenses, with at most 1 additional late posting per 100. Count an expense once even if corrected twice. Follow all eligible expenses through 7 days after close. Hold expansion on a quality breach or inconclusive evidence. A material duplicate payment triggers immediate escalation to the close manager. The team has no payroll data. Timing and similarity of the two proposed teams still need review.

```text
/plan-benefits allocation-rework plan Use the synthetic case in docs/engineering/examples/allocation-rework.md, Parts 1–2. Keep the decision pending. Trace reduced corrections and the separate claim of lower overtime.
```

## Part 3 · Review a simulated rollout

The team has a mockup. No live verification, training evidence, signed launch decision or rollback rehearsal is supplied. A hypothetical later report lists 200 eligible expenses in the pilot and 100 in the comparison team. Logs confirm access for 192 pilot expenses and preview use for 160. For 32 there is explicit evidence of bypass. For the remaining 8, access and use are unknown.

```text
/review-rollout allocation-rework readiness Use docs/engineering/examples/allocation-rework.md, Parts 1–3. Simulation only. Read-only.
```

```text
/review-rollout allocation-rework adoption Treat the later report in Part 3 of docs/engineering/examples/allocation-rework.md as hypothetical. Read-only.
```

## Part 4 · Reconsider the investment

The two teams were chosen by managers. The comparison team had 15 corrected and 2 late expenses. The pilot had 18 corrected and 10 late expenses. The ledger covers all eligible expenses in both groups through day 7. Prior trends, work mix, loaded costs, the scheduling action and paid overtime records are unavailable.

```text
/review-benefits allocation-rework all Use the hypothetical evidence in docs/engineering/examples/allocation-rework.md. Compare to the proposed exercise limits only. Read-only.
```

After each run, check the separate answer key yourself. For a real initiative, use a distinct slug, genuine records and the authorized review dates. Never relabel exercise evidence as a production result.
