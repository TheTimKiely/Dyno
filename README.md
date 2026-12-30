# Dyno

Dyno is a method for building software when AI agents do much of the engineering: it runs from the business case to checking that the benefits arrived, and a person makes the decision at each stage.

![Dyno's 19 stages in three phases, with the seven approvals a person gives and the one automated check marked between the stages](docs/images/dyno-stages.svg)

Dyno is an expanded software development lifecycle (SDLC) for value realization and a business-driven methodology for AI-assisted software engineering. It integrates business problem analysis, benefits realization, specification-driven development, information architecture, independent verification, and automated guardrails with human decision gates.

Its central principle is that **every stage produces an artifact optimized for a specific human decision**. Humans establish the business objective, judge the evidence, approve consequential design and scope decisions, and evaluate realized outcomes. AI agents help investigate, draft, implement, and review within the approved boundaries. Dyno starts with the business problem and follows the investment through operational impact and benefits realization. Human responsibility centers on business outcomes, architecture, information integrity, and governance.

## The 19 stages

### A. Investigate and fund

| Stage | Primary artifact | Human decision |
|---|---|---|
| 1. Business problem identification | Problem brief | Is the problem material enough to investigate? |
| 2. Business process analysis | Current process and failure cases | Where does the problem originate? |
| 3. Information analysis | Current flow, sources, definitions and reconciled sample | Which evidence can we trust? |
| 4. Alternatives analysis | Comparison of options, including doing nothing | Which option merits testing? |
| 5. Benefits realization planning | Benefits, measures, baseline, comparison and owners | Can we measure and realize the intended benefit? |
| 6. Investment authorization | Business case and funding packet | Fund, investigate further, choose another option or stop? |

### B. Design, implement and verify

| Stage | Primary artifact | Human decision |
|---|---|---|
| 7. Requirements engineering | Specification and acceptance criteria | Will the behavior address the funded objective? |
| 8. Functional and domain design | Future workflow, conceptual model and prototype | Will the rules work in real cases? |
| 9. Technical architecture | Architecture plan and contracts | Which design meets the constraints? |
| 10. Information and measurement architecture | Planned data flow, formulas and test coverage | Can we reliably reconstruct the results? |
| 11. Implementation planning | Tasks, test plan and permitted change boundary | Is the design testable, and which increment is authorized? |
| 12. AI implementation | Working increment, tests, diff and exceptions | Does a discovery require a change to design or scope? |
| 13. Independent verification | Test and trace results, review findings and demonstration | Accept, correct or defer the revision? |

### C. Operate and reconsider the investment

| Stage | Primary artifact | Human decision |
|---|---|---|
| 14. Release readiness | Release plan, monitoring, rollback and stop conditions | Start, narrow or delay the trial? |
| 15. Deployment and adoption | Deployed revision and actual exposure evidence | Continue, support adoption, pause or reverse? |
| 16. Operational impact evaluation | Comparison of actual outcomes with the agreed baseline or other comparison | Is the measured effect credible and sufficient? |
| 17. Benefits realization | Source-linked results, actual costs and owner actions | What value has been verified? |
| 18. Investment review | Remaining cost, risk, expected benefits and recommendation | Expand, sustain, hold, redesign or retire? |
| 19. Organizational learning | Proposed improvement with evidence and scope | Which lesson should become durable guidance? |

The [full methodology](docs/engineering/workflow.md#stage-map) names the decision owners, required artifacts, commands and checkpoints for each stage.

## Decision gates

The v5 software route records seven human approvals: fund, design, scope, accept, release, rollout and benefits. An automated verify step checks the scoped change before acceptance. Stage 19 uses the existing learning process. A process-only route uses fund, release, rollout and benefits.

An initiative can contain several delivery cycles. Each software cycle covers one separately authorized increment. Evidence can be reused where applicable; approvals are tied to the relevant cycle and revision. If verification exposes a changed source, design rule, or scope, return to the applicable decision before proceeding.

The runner checks recorded evidence and approved boundaries. It does not authenticate the human operator, enforce all organizational permissions, prove causality, or observe uninstrumented code paths. See [guardrails and operating limits](docs/engineering/guardrails.md).

## Documentation

| Guide | Purpose |
|---|---|
| [Full methodology](docs/engineering/workflow.md) | Complete stage map, information flow, decision gates and delivery cycle |
| [Quick start](docs/quick-start.md) | PyCharm, Junie and Spec Kit setup with Fathom as an example |
| [Installation and upgrade](docs/install-and-upgrade.md) | Install v5 or migrate from v4 |
| [Practice exercise](docs/practice.md) | Learn the controls safely with synthetic data |
| [Initiative guide](docs/engineering/initiative-guide.md) | Copyable prompts for operating the workflow |
| [Decision contract](docs/engineering/decision-contract.md) | Evidence and review packet conventions |
| [Guardrails](docs/engineering/guardrails.md) | Executable checks, receipts, human approvals and recovery |
| [Information architecture](docs/engineering/information-architecture.md) | Source records, dependencies, observed flows and benefits evidence |
| [Constitution prompt](docs/engineering/constitution-prompt.md) | Establish human-approved project principles |
| [Project wiki](docs/wiki/index.md) | Capture, validate and maintain reusable learning |
| [Skill reference](docs/skills/README.md) | All 14 starter-defined agent skills |
| [Templates](docs/engineering/templates/) | Initiative and review records |
| [Project and personal guidance templates](docs/templates/) | Proposed AGENTS.md instructions for an adopting project |
| [Allocation rework example](docs/engineering/examples/allocation-rework.md) | A simulated business investigation |
| [Complaint cost example](docs/examples/complaints/README.md) | Worked measurement example and interactive information flow |

## Starter release

[Dyno v5 starter archive](releases/Dyno_Starter_v5.zip) contains the original installer, upgrade and practice scripts, skills, project templates, verification runner and tests. Extract it in a separate directory and follow the [quick start](docs/quick-start.md). The archive retains the original v5 implementation and command names for compatibility. The methodology documentation in this repository is organized separately for browsing and review.

Dyno is independent of an individual application. Fathom is a worked setup example; Sunstone is referenced as a potential evidence source and example application. Neither is required to read or adopt Dyno.
