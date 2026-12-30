# Dyno v5 — Quick start

**PyCharm · Junie · Spec Kit**

Set up a new project once, then take its first business initiative through Dyno. Fathom is the worked example (`C:\code\Fathom`); substitute your own project path for another application. The methodology is described in the [full workflow](engineering/workflow.md). The starter retains the existing v5 installer and command names.

## 1. Prepare the project (once)

In PyCharm, create a Python project or open an existing Git repository. Use a project-local `.venv` (Python 3.11 or later; Fathom uses 3.14.7). Ensure Git and the Air/Junie integration are installed. Open a **Local** Junie session when needed, not a separate worktree or cloud session.

For Fathom, the repository and virtual environment already exist. Do not create them again.

In `.gitignore`, exclude `.venv/` and local-only `.idea/` files. Review and commit your initial project state using PyCharm's Git interface. Optionally create a setup branch; the essential point is a clean, recoverable baseline before installing tools.

**PyCharm terminal:** Open the built-in terminal at the project root (Alt+F12 on Windows). Check that it uses the project's virtual environment:

```powershell
python --version
python -c "import sys; print(sys.executable)"
git --version
git status --short --branch
```

The interpreter should be `C:\code\Fathom\.venv\Scripts\python.exe` for Fathom. If not, activate/select the correct environment before continuing. All terminal commands in this guide run inside PyCharm; no separate PowerShell window is required.

## 2. Install and initialize Spec Kit (once)

**PyCharm terminal:** Run `specify version`. If Specify is not installed or not on the terminal's PATH, install the official package in the project's virtual environment:

```powershell
python -m pip install specify-cli
specify version
```

If there is no existing `.specify/` directory, initialize Spec Kit in the current repository:

```powershell
specify init --here --force --integration junie --script py --ignore-agent-tools
```

This example assumes you use Junie through PyCharm, not the standalone CLI. If the standalone `junie` executable is installed and on PATH, omit `--ignore-agent-tools`. `--force` permits initialization in a nonempty project and may replace conflicting managed files; use it only after reviewing a recoverable Git baseline. Do not reinitialize an existing Spec Kit project. For an existing integration, check its status and consult the integration guide before changing it.

Enable Assess (business problem and alternatives analysis):

```powershell
specify integration status
specify extension list
```

If Assess is absent, run `specify extension add assess`. If it is installed but disabled, run `specify extension enable assess`. Verify with:

```powershell
specify extension info assess
```

**Checkpoint:** Junie is the active integration, Assess is enabled, `.specify/` and `.junie/commands/` exist, and Git shows only expected setup changes.

## 3. Install Dyno v5 (once)

Use the [Dyno v5 starter archive](../releases/Dyno_Starter_v5.zip). Extract it **outside** the application repository, preserving its `project/` directory and installer files. Set the path below to the extracted folder that contains `install.py`.

**PyCharm terminal:**

```powershell
$Kit = 'C:\path\to\extracted-dyno-v5-kit'
$Project = (Get-Location).Path
python "$Kit\install.py" "$Project" --dry-run
```

Review the preview. If it reports a conflict, stop and reconcile the existing and proposed files; never force an overwrite. If there are no conflicts, install:

```powershell
python "$Kit\install.py" "$Project"
```

This adds project instructions (`AGENTS.md`), 14 custom skills, engineering and wiki documentation, and programmatic gate tools. It does not implement Fathom. Keep the full starter package outside the project. Use `upgrade.py`, not this fresh-install procedure, to migrate an existing v4 starter project.

## 4. Verify setup and agree project principles (once)

**PyCharm terminal:** Run each check separately.

| Check | Expected result |
|---|---|
| `python tools/ssw_v3_check.py --assess` | 14 skills, 6 required documents, Assess enabled and five command files present |
| `python tools/ssw_wiki_lint.py` | Wiki structure passes |
| `python tools/ssw.py due` | No outstanding obligations for a fresh project |
| `python tools/ssw_verify.py --check-config` | **Blocked (exit 2)** until real product checks are configured |

The historical `ssw_*` filenames are intentional. Do not add dummy tests just to turn the last check green.

**Junie chat:** Open a fresh **Local** session. Run `/skills` and `/commands` as separate chat messages. Confirm Dyno skills such as `/map-information`, `/plan-benefits`, `/decision-review` and `/implement-increment`, and Spec Kit commands including `/speckit-constitution`, `/speckit-assess-intake` and `/speckit-specify`.

Send this ordinary chat prompt:

```text
Read AGENTS.md and docs/engineering/constitution-prompt.md.
Propose a constitution for Fathom, an independent application
for tracing and verifying information produced by software.
Emphasize business alignment, source traceability, information
accuracy, intended versus observed flows, deterministic checks,
proportional architecture, security and human decision authority.
Present the proposal in chat; do not edit files or select the
product architecture yet.
```

Review and agree on the principles, then invoke `/speckit-constitution` in Junie with the approved wording. Inspect `.specify/memory/constitution.md` and any other changed files, preserving Dyno's `AGENTS.md`. Review and commit the setup through PyCharm's Git interface. Do not commit secrets or local state.

**Stage 0 is complete.** The verification configuration remains intentionally unconfigured until there is an actual design and test plan.

## 5. Start the first initiative (repeat for new work)

In Dyno, a *business initiative* comes before a software feature. We first establish the problem and whether building software is justified. Use `result-verification` as the Fathom initiative and `pilot` as its first cycle; reuse the initiative identifier across later cycles, but give each new cycle its own ID.

**PyCharm terminal:**

```powershell
python tools/ssw.py init result-verification pilot
python tools/ssw.py status result-verification pilot
python tools/ssw.py require result-verification pilot fund
```

The last command must report `BLOCKED` (exit 2); no human funding approval exists. The seven gates should all be pending. Do not repeat `init` for an existing cycle. Drafts are under `initiatives/result-verification/controls/pilot/`.

**Junie chat — Stage 1: Business problem identification:**

```text
/speckit-assess-intake "A reviewer investigating a disputed
business result may have to reconcile its business definition,
source records, calculations and code across different places.
Assess whether this causes material delays or incorrect conclusions.
Use Sunstone as the first reference application. Identify the affected
reviewer, business decision and evidence gaps. Do not assume a new
application is justified. Stop after intake." slug=result-verification
```

Review `.specify/assessments/result-verification/intake.md`. The human decision is whether the problem warrants investigation, not whether to implement Fathom. Collect real, authorized evidence from Sunstone; label synthetic examples and hypotheses as such.

### Continue the first cycle

Run one stage at a time; review its evidence and resolve questions before proceeding. Use the corresponding messages in `docs/engineering/initiative-guide.md`, substituting `result-verification` and `pilot` for the example identifiers.

| Dyno stages | Main tools in Junie | Decision |
|---|---|---|
| 2–3: Process and information analysis | `/speckit-assess-research`, `/map-service`, `/map-information`, `/speckit-assess-define` | What causes the problem, and what evidence can we trust? |
| 4–5: Alternatives and benefits | `/speckit-assess-shape`, `/plan-benefits`, `/map-information` | Which approach deserves testing, against what baseline and quality limits? |
| 6: Funding | `/speckit-assess-decide`, `/decision-review` | Should we authorize the trial, investigate further, or stop? |

Before funding, complete the initiative record, `fund.json`, `current.json` and source-linked evidence using the initiative guide. If the preferred option is process-only, do not authorize the software cycle: initialize a separate process-only cycle (`python tools/ssw.py init result-verification procedure --process-only`) and follow that route instead. An Assess recommendation is not an approval. Only the human sponsor runs the following in the project terminal, reviewing the packet and deciding interactively:

```powershell
python tools/ssw.py check result-verification pilot fund
python tools/ssw.py decide result-verification pilot fund
python tools/ssw.py require result-verification pilot fund
```

Execute these separately. Proceed only if you choose to authorize and the final `require` succeeds.

**Junie chat — Stage 7: Start the first software feature (only after funding):**

```text
/speckit-specify Use the approved result-verification pilot,
its initiative record and assessment evidence. Specify only
the funded Fathom capability. Link requirements to the
approved objective and benefit IDs, with stable FR- and AC-
identifiers and executable acceptance criteria. Do not implement.
```

A software initiative's remaining path is summarized below.

| Next work | Required decision or checkpoint |
|---|---|
| Clarify, design, plan tests and tasks | `design` |
| Select tasks and permitted files | `scope` |
| Implement, verify observed information flows, independently review | `verify` (automated), then `accept` |
| Readiness and deployment | `release`, then `rollout` |
| Measure actual business results and learn | `benefits` |

## Reference and operating rules

Use PyCharm for the workspace, Junie for drafting and reasoning, and Dyno's runner for deterministic checks and human gates. You can ask Junie to execute routine setup or checks after reviewing its proposed commands. Never ask an agent to issue or simulate human approvals. Direct native commands, file edits, and external deployments can bypass the local runner; use the guarded workflow and separate access/CI controls where needed.

- `docs/engineering/workflow.md` — all 19 stages, artifacts and decisions.
- `docs/engineering/initiative-guide.md` — copyable Junie prompts for a complete cycle.
- `docs/engineering/guardrails.md` — exact executable gate procedures and enforcement limits.
- `docs/engineering/information-architecture.md` — flow maps, observed tests and evidence provenance.
- Official references: [Spec Kit installation](https://github.github.io/spec-kit/installation.html), [existing projects](https://github.github.io/spec-kit/how-to/existing-projects.html), [Junie integration](https://github.github.io/spec-kit/integrations/junie.html), [Assess](https://github.github.io/spec-kit/guides/assessment.html), [Junie in Air](https://junie.jetbrains.com/docs/junie-in-air.html).

The v5 starter has been tested on disposable local Git projects; the live Fathom setup still needs the checks above. The starter archive preserves the original v5 implementation.
