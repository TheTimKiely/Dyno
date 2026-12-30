# Evidence for a human decision · v5

**Lead with the decision and its owner.** Each review should fit on one screen when possible. Use the smallest artifact that conveys the choice. Link the full evidence and keep all blockers visible.

| Include | What the owner should see |
|---|---|
| Decision | Initiative, cycle, stage, responsible person, exact action and exclusions |
| Recommendation | Practical consequence, strongest alternative and what would change the recommendation |
| Evidence | Dated sources, reviewed revision, actual test results or observations, contrary findings and omissions |
| Information | Which source fields, rule, metric and beneficiary are affected? What did a check or observation establish and what remains unobserved? |
| Status | Draft, blocked, ready for review, approved, rejected or stale. Verify approval with `require`. |
| Next action | The next owner, deadline, open question and whether work may proceed |

Use a process map, realistic prototype, data lineage diagram, example calculation or diff where it clarifies a tradeoff. Mark simulations, estimates and tests that did not run. Keep sensitive data in its authorized system. Use local redacted supporting files. Review the adequacy of tests and measurement methods separately from whether checks passed.

For a consequential number, show one worked calculation with a link to the [information architecture](information-architecture.md). Identify any downstream decision that would change if the number were wrong. Preserve the original source reference, version and review period. A diagram describes relationships. Inspect an actual record or trace before asserting that a path was used.

## How a recommendation becomes a decision

1. The team assembles the relevant draft in `initiatives/<slug>/controls/<cycle>/<stage>.json` with a named owner, genuine evidence paths and unresolved blockers. An agent can propose JSON on separate request. Never erase an unresolved issue to pass validation.
2. `/decision-review` presents the choice. The terminal command `python tools/ssw.py check <slug> <cycle> <stage>` validates prerequisites and the proposed packet. Passing means the owner can decide. A rejected proposal and an incomplete submission are distinct outcomes.
3. The human reads the evidence, including the actual diff where relevant, then runs `python tools/ssw.py decide <slug> <cycle> <stage>` interactively. Confirm the exact displayed action, owner and digest, and supply a reason. Agents must never run this step. The external journal records the human decision and its basis. A person may defer by leaving the proposal pending.
4. Before relying on approval, use `python tools/ssw.py require <slug> <cycle> <stage>`. Rejection, stale evidence or a missing prerequisite blocks the transition. Inspect the failure and return to the affected owner. Use a new cycle when the approved scope baseline changes.

## Where authority lives

Gate events are held outside the worktree under the configured `SSW_STATE_DIR`, defaulting to `~/.ssw-v4`, partitioned by the resolved project path. Use the same store and checkout for the cycle. Preserve the register and the evidence it references. A changed checkout path or a different store can hide existing approvals and due dates.

Human decisions are distinct from automatic verification receipts. Chat replies, wiki summaries, an Assess verdict, old approval notes in `design/review.md` or the initiative history, and the existence of a file cannot substitute for a current gate receipt. Keep legacy records for context. Do not copy decisions back into frozen inputs.

The journal records the stated owner. An interactive prompt alone cannot authenticate identity or enforce separation of duties. Protect permissions and production operations independently. See [guardrails](guardrails.md) for operational boundaries.

## Example · Acceptance of an allocation preview

**Product owner — Accept the preview for this increment?** The proposed change displays $60 and $40 for a $100 expense. It excludes ledger writes. Check the actual demo, test output and independent review tied to the full verification ID. If a rounding defect remains, block acceptance and request a corrected increment. Reverify the changed version and obtain a fresh review. Acceptance by itself neither releases the feature nor proves a reduction in rework.
