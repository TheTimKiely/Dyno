# Information architecture in v5

**Start with a business decision and work back to the smallest useful set of source fields.** Record how the service works today. Agree on the future flow. Test the paths you intend to change. Once the service is live, reconcile the results to actual records.

One example runs through the [workflow](workflow.md) and the disposable practice project. Finance wants fewer expense corrections without delaying close. The preview software splits an amount. A separate reporting process counts corrections and late postings. A proposed causal link between a preview and fewer corrections is a hypothesis. A data dependency means a calculation actually consumes an input. Keep those relationships distinct.

```mermaid
flowchart TD
    E["S1 · Expense in cents"] --> T["T1 · Preview both shares"]
    C["S2 · Corrected expenses"] --> M["M1 · Corrections per 100"]
    N["S4 · All expenses"] --> M
    N --> L["M2 · Late postings per 100"]
    P["S3 · Late expenses"] --> L
    M --> B["B1 · Review rework and timeliness"]
    L --> B
```

## What to open

From the project root, substitute your own initiative and cycle. For the shipped exercise these identifiers are already set up.

```powershell
python tools/ssw.py flow allocation-rework pilot --view current
python tools/ssw.py flow allocation-rework pilot --view planned --html
python tools/ssw.py flow allocation-rework pilot --view planned --focus M1
```

Look in `initiatives/allocation-rework/controls/pilot/evidence/`. Open `flow-planned.html` locally in a browser. Select a node to highlight its inputs and consumers. Reset to inspect the entire map. Open the Markdown export in a Mermaid-capable viewer. Copy a reviewed snapshot to your wiki as a separately scoped documentation change or link to the generated file. Regenerate it when the original changes.

Run the following only after a successful guarded verification.

```powershell
python tools/ssw.py flow allocation-rework pilot --view observed --focus M1 --html
```

The observed report uses the approved map after the recorded IDs, fields, input sets and versions match. It displays the verification receipt prefix. Human descriptions, ownership, calculations and benefit links come from the design. The underlying proof stores the run, trace hash, event count and matched relationships. The raw temporary trace is discarded. A failed run blocks a new observed export. Read its diagnostic and investigate before retrying.

**Snapshots can go stale.** Each export reuses `evidence/flow-<view>.md` or `.html`. Focus changes the selected path in Markdown and initial selection in HTML. Keep the generator header intact and avoid hand edits. Generated maps grant no decisions. Use `require` to check whether decisions still apply. Preserve approved evidence separately. Never include secrets or identifiable source rows.

## What to review at each gate

| Gate | Inputs under the cycle directory | What blocks progress |
|---|---|---|
| Fund | `current.json` and the funding packet | Missing benefit mapping, undocumented source, unknown input, cycle, missing quality rule, owner, unit or calculation. |
| Design | `planned.json` and named checks in the project verification configuration | New or altered source, missing transformation check, missing implementation reference, invalid graph, or an unassigned metric. The gate presents changed nodes and affected benefits. |
| Scope | Reviewed plan, implementation file list and baseline | An edited design or a changed proposed baseline requires renewed review. A reference to an implementation file does not authorize editing it. |
| Verify and accept | All configured checks, observations, review and version-specific receipt | Any failed command, out-of-scope file, missing implementation file, absent observation, extra node, different edge, field or version, or stale proof. |
| Release and rollout | Approved acceptance, operational evidence and actual revision | Earlier decisions or evidence have changed. The rollout archives the agreed graph for later review. |
| Benefits | `provenance.json`, `benefits.json` and supporting files | Wrong revision, missing metric or source references, unsupported financial claim, missing or changed reports. Expansion also requires supported results and every quality limit met. |

A process-only trial uses `current.json` as the approved measurement basis through rollout, then `provenance.json`. There is no software design or runtime verification on that route. If a trial changes the measurement basis, review a new cycle before using it.

## 1. Document fields and dependencies

The runner generates drafts. Adjust the example IDs and duplicate the relevant entries for additional fields. Keep the map scoped to the increment. Use a stable source ID for one qualified field and one node for each distinct derived output. Name sources with the system, dataset and field where possible. Use separate nodes for different stages of a reused field.

The example below is a complete small `planned.json`. The exercise has a larger graph. For `current.json` describe today's operation and omit `check` and `implementation`. List proposed sources explicitly in their definitions so the sponsor can determine whether they may be used.

```json
{
  "nodes": {
    "S2": {
      "kind": "source", "field": "close.corrected",
      "definition": "Distinct corrected expenses in the cohort",
      "owner": "Close manager", "classification": "Internal",
      "quality": "Count each expense once"
    },
    "S4": {
      "kind": "source", "field": "close.expenses",
      "definition": "All distinct expenses in the same cohort",
      "owner": "Close manager", "classification": "Internal",
      "quality": "Same cutoff, at least one expense"
    },
    "M1": {
      "kind": "metric", "field": "report.corrections",
      "definition": "Corrections per 100 expenses", "owner": "Close manager",
      "inputs": ["S2", "S4"], "formula": "100 * S2 / S4",
      "unit": "Expenses per 100", "quality": "Reject a zero denominator and counts above the total",
      "version": "rates-1", "implementation": "src/measurement.py", "check": "rates"
    }
  },
  "benefits": {"B1": ["M1"]}
}
```

- Use IDs starting with a letter, then letters, digits, hyphens or underscores, up to 64 ASCII characters. Keep field names and IDs distinct ignoring case. Each map has 1 to 1,000 nodes.
- A `source` carries origin, owner, meaning, quality rule and classification. A planned source must be identical to a funded source. A subset is fine. Include only the eligible fields you need. Classification is recorded for review. It does not grant system access.
- Every `transform`, `metric` and `financial` node has one or more input IDs, a formula or explicit rule, unit, version, definition, owner, field and quality rule. In a software plan, each also names a single project-relative implementation file and one exact command name in `docs/engineering/verification.json`. Multiple nodes may share a command.
- Use a `financial` node for a monetary result you intend to substantiate. Describe the currency, period, cost basis and conversion rule. Assign all metric and financial outputs to funded benefits. Every funded benefit needs at least one such output. Intermediate operations may exist without their own business outcome.
- The design comparison uses stable IDs to identify additions, removals, changes, downstream dependencies and affected benefits. It compares current to planned. For a change to a previous plan use the version control diff as well. Changes to the funded source set require sponsor review. Changes to a planned rule or dependency require design review. Increase its version when behavior changes.

## 2. Instrument a representative execution

The runner uses Python's standard library. The supplied adapter is optional. **The observations are required for guarded software verification.** Run representative checks against synthetic or redacted records, including failure and boundary cases. Measure the inputs actually read. Generating observations by replaying `planned.json` defeats the check.

A testable Python example for the small map above is shown below. The calling test should also assert the expected result, such as 7 for 7 corrections out of 100.

```python
from tools.ssw_flow import read, derive

def rate(corrected, total):
    if total <= 0 or not 0 <= corrected <= total:
        raise ValueError("Inconsistent cohort")
    return 100 * corrected / total

def measure(row):
    corrected = read("S2", "close.corrected", row)
    total = read("S4", "close.expenses", row)
    result = derive("M1", "report.corrections", "rates-1", rate, corrected, total)
    return result.value
```

`read` selects a field from a mapping and emits its identity. `derive` runs the function using the supplied points and emits a relationship on success. Outside guarded verification they still return the wrapped values and ordinarily write nothing. Instrument at the actual boundary of the read or transformation. For a database or another language, an adapter may use `observe` or append one UTF-8 JSON object per line to the file named by `SSW_FLOW_TRACE`. Do not truncate other commands' events.

```json
{"run":"example-run","check":"rates","node":"M1","field":"report.corrections","inputs":["S2","S4"],"version":"rates-1"}
```

Use the actual `SSW_FLOW_RUN` and `SSW_FLOW_CHECK` environment values for `run` and `check`. For sources emit `inputs: []` and `version: ""`. Each derived event must name exactly the immediate inputs for that calculation, in the order given in the plan. Represent alternate paths with separate nodes. A node may repeat with the same structure. Each derived node must appear under its assigned command at least once. Every source must be observed in the run. Keep traces under 16 MB and use one writer at a time. Use a representative sample rather than entire operational datasets.

Run `python tools/ssw.py verify allocation-rework pilot` after the scoped change. A standalone `ssw_verify.py` invocation runs commands without producing an approval receipt. A configured test suite that returns success but emits no lineage is insufficient.

## 3. Reconcile results after rollout

For each funded benefit, include the approved metrics, redacted batch or record selectors for precisely their upstream sources, a run reference and a nonempty evidence file beneath the cycle's `evidence/` folder. Use a separate summary in `benefits.json`. Example for the small map above, with paths relative to the project root.

```json
{
  "revision": "pilot-1",
  "results": {
    "B1": {
      "claim": "operational", "run": "pilot-close-01",
      "metrics": ["M1"],
      "sources": {"S2": "close-01/corrected", "S4": "close-01/expenses"},
      "report": "initiatives/allocation-rework/controls/pilot/evidence/close.csv"
    }
  }
}
```

Use `operational` for a measured service outcome. Use `unverified` with `confidence` set to `uncertain` when evidence is inconclusive. Preserve an honest limitations report and identify the data actually reviewed. Do not invent identifiers to satisfy a check. A missing record trail remains unresolved. Use `financial` for a supported monetary claim. This requires `supported` confidence, a mapped financial calculation and a `reconciliation` path to distinct financial evidence. Store only redacted excerpts or references, never live credentials or private records.

The runner checks structure and fingerprints. It cannot authenticate a person, see uninstrumented reads, infer arbitrary SQL or Python, validate a formula by reading its description, or independently establish causality or genuine savings. A trusted reviewer should sample actual records, reconstruct a result, inspect tests and compare the diagram with independent evidence. See [operating limits](guardrails.md#operating-limits).
