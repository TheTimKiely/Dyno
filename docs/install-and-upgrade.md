# Dyno v5 - Install and upgrade

Use the [Dyno v5 starter archive](../releases/Dyno_Starter_v5.zip). Extract it outside the application and run the documented starter commands from the extracted kit.

**See a flow first.** Open [the interactive cost example](examples/complaints/flow.html) in a browser. Select any field to inspect its inputs, rule, owner and downstream impact. See [the worked example](examples/complaints/README.md) for the synthetic numbers and executable tests.

**New here?** Follow [PRACTICE.md](practice.md) first. It creates a disposable Git project with synthetic data so you can trace a metric, inspect a flow and try the gates without touching your application. The local runner uses Python 3.11+ and Git. A model, a lineage server and Spec Kit are optional for the exercise.

**Already on v4?** Use the upgrade procedure below. The [19-stage workflow](engineering/workflow.md) retains seven software decision gates. V5 adds `/map-information` and checks the sources, transformations and evidence behind each funded benefit. The [information architecture guide](engineering/information-architecture.md) explains the records and trace format. The [operating guide](engineering/guardrails.md) covers enforcement and its limits.

## 1. Upgrade an existing v4 project

### Before changing any files

1. Pause agents, deployment jobs and other writers. Keep the v4 kit. Back up the application, including untracked work, controls and evidence. Back up the external decision store separately. Use the same account, checkout path and `SSW_STATE_DIR` throughout the upgrade. The default base remains `~/.ssw-v4`.
2. Extract v5 outside the application. Keep `install.py`, `upgrade.py`, `v4-upgrade-manifest.json` and the entire `project/` folder together, including hidden files. Open PowerShell in the extracted folder containing both scripts. Change the example project path below. If `python` is unavailable, use your full interpreter path, for example `& "C:\path\to\.venv\Scripts\python.exe" --version`.
3. Check the old project with the **v4 runner** before changing it. Keep the due report for comparison. Run each block separately.

```powershell
$Kit = (Get-Location).Path
$Project = 'C:\path\to\Sunstone'
python --version
git --version
Set-Location -LiteralPath $Project
git status --short
python tools/ssw.py due
```

Review the actual deployment history, including changes made outside the runner. The installer checks files only. It cannot resolve pending work.

| V4 state | Action |
|---|---|
| Exposure occurred but the rollout is unrecorded | Use v4 to complete and approve `rollout` with actual evidence before upgrading. This includes direct deployments. |
| Guarded deployment attempted, no exposure | Verify that no rollout occurred, then use v4 `python tools/ssw.py reconcile <slug> <cycle>` interactively. If the outcome is uncertain, investigate before migrating. |
| Rollout recorded | Keep its archived evidence and journal intact. Existing v4 benefit reviews and due dates use their original basis. Follow up on overdue reviews. |
| Work started or authorized but never launched | Preserve the diff and evidence. Retire the unlaunched work as a v4 cycle. Start a new v5 cycle with a new ID and obtain fresh approvals. Reintroduce pending edits only within reviewed scope. |

Avoid upgrading an active implementation in place. The new tools and instructions change the worktree and can invalidate existing decisions. Never copy receipts between cycles, backdate decisions or abandon a rollout obligation.

### Preview and apply

Return to the extracted kit folder. Use the real path to your application without symbolic links or junctions.

```powershell
Set-Location -LiteralPath $Kit
python upgrade.py "$Project" --dry-run
```

| Preview | Meaning |
|---|---|
| `add` | The starter path is missing. |
| `replace` | The file matches the shipped v4 version, allowing for CRLF/LF differences. |
| `current` | The file matches v5. It will be left alone. |
| `conflict` | A local edit, existing custom path or unsuitable target requires review. |

The upgrader defaults to preview. It expects the v4 runner, engine, storage module, starter checker, verifier and skills directory. Use the v4 kit first for a project still on v3. Only new and changed starter files listed in the manifest are candidates. Your verification configuration, specs, assessments, constitution, existing initiative records, wiki inbox, personal settings and Git history are outside that list.

When the preview is satisfactory, run the following command.

```powershell
python upgrade.py "$Project" --apply
```

**Conflicts.** Normal apply stops before writing if preflight detects a conflict. Compare the local file with the same path in the old and new `project/` folders. Preserve project-specific behavior. To install only safe entries, use `python upgrade.py "$Project" --apply --skip-conflicts`. This leaves conflicts in place and exits 2. Complete all manual merges before running the new gates. In particular, avoid mixing an old engine or verifier with the new flow checks. A deliberate local merge may still be reported as a conflict on later previews.

**Recovery.** A clean preview or apply exits 0. On exit 2 inspect the message. Replacements are atomic per file. A mid-write failure can leave a partial upgrade. Compare with the preview and rerun after addressing the problem. To roll back before starting new work, restore the changed paths from the backup and remove only confirmed v5 additions listed by the preview. Preserve the current journal, decisions and evidence. If v5 has already recorded work, keep its runner and records available to resolve those obligations.

## Fresh installation only

For an existing application directory without an earlier kit, set `$Project` to its path. From the extracted starter folder, run `python install.py "$Project" --dry-run`, review the output and then run `python install.py "$Project"`. Existing files are preserved. On a conflict the installer exits 2 before copying. Use `--skip-conflicts` to add only missing files and merge collisions manually. The optional `personal/AGENTS.md` is for separate review.

If adopting Spec Kit, follow the [installation guide](https://github.github.io/spec-kit/installation.html) and [existing-project guide](https://github.github.io/spec-kit/how-to/existing-projects.html). A first-time setup with Junie installed can use `uv tool install specify-cli` and, from the project root, `specify init --here --integration junie --script py`. Inspect the prompts and diff. Skip initialization for existing Spec Kit projects.

## 2. Verify the upgrade

Return to the project root. Check each result before continuing.

```powershell
Set-Location -LiteralPath $Project
git status --short
git diff
python tools/ssw_v3_check.py
python tools/ssw_wiki_lint.py
python tools/ssw.py flow --help
python tools/ssw.py due
python tools/ssw_verify.py --check-config
```

- Inspect newly added files as well as the diff. The checker retains its historical filename. The directory `tools/ssw4/` also retains its name.
- Compare the rollout count, deadlines and store path with the v4 report. A new empty store cannot show existing obligations. Resolve discrepancies before resuming work.
- The last command should block on a fresh install until the real checks are configured. Preserve your `docs/engineering/verification.json` and review every command it will execute. Add named checks covering the planned transformations before approving the software design.
- V4 test commands can still pass their own tests while failing guarded v5 verification. Instrument the relevant code paths or tests to report observed flow using `tools/ssw_flow.py` or an equivalent adapter. The runner and verifier supply the path (`SSW_FLOW_TRACE`), unique run ID (`SSW_FLOW_RUN`) and check name (`SSW_FLOW_CHECK`). Follow the [trace instructions](engineering/information-architecture.md) and test on synthetic data. Never copy the approved graph into the observed trace.

To run the kit's own tests separately, open PowerShell in the extracted kit folder and run `python -B -m unittest discover -s tests -v`. The tests use disposable projects and simulate decisions inside the test process. They do not run a live model or deploy to an external environment.

## 3. Check Junie and optional Assess

The installer leaves Spec Kit integration and extension settings alone. For an initialized project, run these commands in its root.

```powershell
specify version
specify integration status
specify extension list
```

| Situation | Action |
|---|---|
| Junie is active | Retain the current integration. |
| Junie has yet to be added | Run `specify integration install junie`. To make it the default, run `specify integration use junie` and inspect the changes. |
| Assess absent | Run `specify extension add assess`. |
| Assess disabled | Run `specify extension enable assess`. |
| Assess enabled | Leave it installed. Check its registration and command files. |

```powershell
specify extension info assess
python tools/ssw_v3_check.py --assess
```

The optional check reads CLI JSON and checks five Junie command files. If the CLI lacks JSON support, verify status and files manually or follow the [upgrade guide](https://github.github.io/spec-kit/upgrade.html). For missing commands, review local edits before refreshing the active Junie integration with `specify integration upgrade junie`. Refreshing a non-default integration updates its core commands only. You can use the initiative template and funding decision without Assess.

Reopen the trusted project in a fresh local Junie session. Confirm `/skills` lists all 14 starter skills including `/map-information`. Check `/commands` for the core and enabled Assess commands. Resolve conflicting `.junie/AGENTS.md` or duplicate skills. See the [Air walkthrough](engineering/initiative-guide.md).

## 4. Start a v5 cycle

Choose an initiative slug and a fresh cycle ID in the project root. You can reuse the existing initiative slug. Skip initialization if you created the disposable exercise, which already has this example cycle.

```powershell
python tools/ssw.py init allocation-rework pilot
python tools/ssw.py status allocation-rework pilot
```

Start with a business decision and trace one metric to its originating records. Draft the initiative, funding packet, `current.json` and supporting evidence. Inspect the current-state map before deciding whether to fund.

```powershell
python tools/ssw.py flow allocation-rework pilot --view current --html
```

Open `initiatives/allocation-rework/controls/pilot/evidence/flow-current.html` locally. Select an output to trace its inputs, or a source to inspect its consumers. Run the same command without `--html` for Markdown and Mermaid.

Run the following individually. Only the human owner should run `decide`.

```powershell
python tools/ssw.py check allocation-rework pilot fund
python tools/ssw.py decide allocation-rework pilot fund
python tools/ssw.py require allocation-rework pilot fund
```

A successful check leaves approval pending. For a software cycle, complete `planned.json` before design approval and compare actual trace evidence during verification. Complete `provenance.json` for the benefits review. See the [workflow](engineering/workflow.md) for the process-only route and subsequent decisions.

## Official references

[Junie with Spec Kit](https://github.github.io/spec-kit/integrations/junie.html) · [Integration management](https://github.github.io/spec-kit/integrations/cli.html) · [Extension commands](https://github.github.io/spec-kit/extensions/cli.html) · [Idea assessment](https://github.github.io/spec-kit/guides/assessment.html) · [Junie in Air](https://junie.jetbrains.com/docs/junie-in-air.html) · [Agent skills](https://junie.jetbrains.com/docs/agent-skills.html)
