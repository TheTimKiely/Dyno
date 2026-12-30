# Dyno v5 — Practice in a disposable project

Extract the [Dyno v5 starter archive](../releases/Dyno_Starter_v5.zip) and follow this exercise from the extracted folder.

This exercise uses Python 3.11+ and Git. It creates a new sibling directory, a local Git repository and synthetic records. Everything stays local. No real deployment, purchase, model access or personal approval is implied. This is a rehearsal for a person operating the terminal. Never give an agent the approval phrase.

## 1. Create the exercise

In PowerShell, start in the extracted kit folder containing `practice.py`. Choose a new path outside the kit. The helper refuses an existing directory. Use one terminal for the whole session.

```powershell
$Kit = (Get-Location).Path
$Demo = Join-Path (Split-Path $Kit -Parent) 'ssw-practice-v5'
python -B practice.py "$Demo"
Set-Location -LiteralPath $Demo
$Cycle = 'initiatives/allocation-rework/controls/pilot'
python tools/ssw.py status allocation-rework pilot
```

Inspect `$Cycle`. Each gate has a JSON decision packet and an evidence note. The helper has prefilled **fictional** case facts and placeholders for later review. A populated packet grants no authority.

### Explore the information flow

```powershell
python tools/ssw.py flow allocation-rework pilot --view current
python tools/ssw.py flow allocation-rework pilot --view planned --focus M1 --html
Invoke-Item -LiteralPath "$Cycle\evidence\flow-planned.html"
```

Select `M1` to see why the rate depends on both the corrected count and total expenses. Select `S4` to see why a change to the denominator affects both the result and its quality limit. Compare `current.json` with `planned.json`. The change is the preview rule `T1`. A causal claim about the effect of previewing the split requires evidence from the pilot.

## 2. Watch a premature start fail

```powershell
python tools/ssw.py require allocation-rework pilot scope
python tools/ssw_verify.py
```

The first command reports missing authorization. The second runs two real tests against a deliberately wrong allocation function. Both should fail. It provides no approval or verification receipt.

## 3. Make three simulated decisions

Open `initiatives/allocation-rework/initiative.md`. Inspect the assessment, feature, test code and scope. Run the commands individually. Only if you agree with the proposal, type the exact displayed approval phrase and enter a reason. Rejection is a valid decision. Resolve it before proceeding.

```powershell
python tools/ssw.py check allocation-rework pilot fund
python tools/ssw.py decide allocation-rework pilot fund
python tools/ssw.py decide allocation-rework pilot design
python tools/ssw.py decide allocation-rework pilot scope
```

At design, inspect `impact` and the `allocation` and `rates` check references. At scope, inspect the baseline even though this demo is a new repository with untracked files. Only `src/allocation.py` is authorized. The independent tests are frozen.

## 4. Implement one task and verify

```powershell
python -B "$Kit\practice.py" "$Demo" --implement
python tools/ssw.py verify allocation-rework pilot
```

The practice helper checks the marker, scope and original stub before implementing task T001. The two named checks should now pass. Copy the **full 64-character verification receipt** printed by the runner.

### Review the observed dependencies

```powershell
python tools/ssw.py flow allocation-rework pilot --view observed --html
python tools/ssw.py flow allocation-rework pilot --view observed --focus S4
```

The two checks exercise seven fields. Inspect `src/measurement.py` and `tests/test_allocation.py` to see how `read` and `derive` capture input relationships. The pilot evidence is synthetic and separate from this test run.

**Optional negative test in this disposable project only.** Save the exact content of `src/allocation.py` outside the exercise. At the end of that file append the two lines below and run `verify` again.

```python
from tools.ssw_flow import observe
observe("S99", "unexpected.source")
```

The assertion tests can still pass. The flow check should block on the extra source. Restore the file exactly and rerun `verify`. Use the new full receipt.

**Try a blocked transition.** Run `python tools/ssw.py check allocation-rework pilot accept` before updating `accept.json`. The supplied example ID is intentionally wrong. For a second challenge, create a new file named `outside-scope.txt` in the disposable root. `require allocation-rework pilot scope` should report the extra file. Remove only your demo file before continuing and run `verify` again. Use the latest receipt.

## 5. Review and accept the tested revision

Inspect `src/allocation.py`, `tests/test_allocation.py` and the verification output. In the practice packet folder, put the latest receipt in `accept.json` under `verification`. Keep it a quoted string. Record your simulated review in `evidence/accept.md`, check the completed tasks, reviewer and findings. Do not modify other approved files.

```powershell
python tools/ssw.py check allocation-rework pilot accept
python tools/ssw.py decide allocation-rework pilot accept
python tools/ssw.py decide allocation-rework pilot release
```

The last command reviews the proposed pilot. No deployment takes place.

## 6. Record a simulated rollout and see the deadline

Inspect `rollout.json` and `evidence/rollout.md`. The example release and deployment are fictional. For this exercise, confirm only the supplied simulation. In real work the release owner must check what actually happened.

```powershell
python tools/ssw.py decide allocation-rework pilot rollout
python tools/ssw.py due
```

The review is due 30 calendar days after the synthetic deployment date. The exercise assumes a completed follow-up period for the next decision.

## 7. Try to expand an unsuccessful pilot

Inspect `provenance.json` and `evidence/close.csv`. Calculate both rates for each group. Compare 12 to 7 corrections and 2 to 4 late postings per 100 expenses. The approved tolerance is one extra late posting. Try changing `revision` in `provenance.json` to `pilot-2`. Check the benefits gate and confirm it blocks the wrong revision. Restore `pilot-1`.

In `benefits.json`, temporarily change only `decision` from `hold` to `expand`. Leave the uncertainty and quality breach intact. Run `python tools/ssw.py check allocation-rework pilot benefits`. Expect a block. Corrections decreased, but the increase in late postings exceeded the stated limit. Payroll savings are unknown.

Restore `decision` to `hold`. Review the evidence, then run the commands one at a time.

```powershell
python tools/ssw.py decide allocation-rework pilot benefits
python tools/ssw.py status allocation-rework pilot
python tools/ssw.py due
```

The recorded decision closes this exercise's review. It does not assert that the trial succeeded.

The demo's external journal is named in `status`. Use a different folder for another rehearsal. Do not copy simulated approvals, results or testing configuration into a production project.
