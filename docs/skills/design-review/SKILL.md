---
name: design-review
description: Generate and iteratively review GUI prototypes or architecture artifacts for a selected feature without implementing production software.
---

# Design Review

## Guarded cycles

Follow `docs/engineering/guardrails.md` for v5 decisions. Before drafting a guarded feature, run `python tools/ssw.py require <slug> <cycle> fund`. Stop on failure and report the blocker. Include visible requirement and criterion IDs in the spec. Once the spec, plan and tasks exist, trace each requirement to a funded objective and benefit, and each criterion to a configured executable check. Use `python tools/ssw.py check <slug> <cycle> design` to test the draft. A passing check only prepares the design for human review. Freeze approved inputs, including task checkboxes. If they need revision, explain the effect on approvals before changing them.

Inspect `current.json` and `planned.json` with `docs/engineering/information-architecture.md`. Explain new dependencies, downstream effects, quality constraints and how a test will capture each planned path. A source outside the funded inventory requires funding review.

## Instructions

Use the feature directory the user names; if omitted, resolve .specify/feature.json or ask when ambiguous. Read its spec.md, applicable context and approved decisions. Read docs/engineering/decision-contract.md. Use the user's argument to select story/interaction review or architecture review; ask only if the choice is unclear.

For story/interaction review, start with the selected prioritized story and its intended value. Sketch a concise story map (actor actions across the journey and independent release slices) or scenario table, identify domain vocabulary, conceptual entities and relationships, business invariants and important state transitions. Use a shared glossary and existing ADRs where present; do not invent domain concepts without labeling proposals. Ask one consequential question at a time; refine spec.md with authorization when design exploration exposes a new requirement. Map each prototype screen or state to story/scenario IDs. Identify the most consequential design choice. Generate one clear self-contained HTML prototype in the feature's design/ directory; create a second alternative only if it exposes a meaningful tradeoff. Use synthetic data, credible navigation, working controls, expected results and important validation/recovery states. Reuse the product's existing visual patterns where known. No network calls, secrets, or production dependencies. Label simulated behavior and verify in a browser if available. If a browser is unavailable say what was not verified.

For architecture review, use plan.md and relevant code, contracts and data models. Show changed versus reused components, module responsibilities and dependencies, critical request/transaction sequences, persistence and failure behavior, and any significant data or interface changes. Use Mermaid in versioned Markdown and optionally a self-contained architecture.html with an interactive or visual explanation. Explain substantive alternatives and their ramifications. Prefer concise visuals rather than lengthy narrative.

Show the actual artifact paths and revision with a concise decision brief: recommendation, unresolved tradeoffs, one high-value question, evidence, and the specific approval boundary. Present the long artifact as optional detail, not a chat dump. If Plannotator is installed and the user wants annotation, call `plannotator annotate <actual-file> --render-html` for HTML or `plannotator annotate <actual-file>` for Markdown in the local project environment. Quote the file path correctly. Allow for human review; if the shell cannot wait, have the user open the file and paste feedback. Use Air's interactive responses as an additional preview when available. Never upload or publish the design merely to view it.

Iterate on feedback. In legacy reviews only, record explicit decisions in feature design/review.md with the reviewed revision. For a guarded cycle, leave approvals in the external ledger. Synchronize approved behavioral decisions into spec.md, and architecture decisions into plan.md/contracts as appropriate, with the user's authorization. Do not mark unreviewed custom checklists complete. Capture broader guidance separately as candidates. Stop before implementing production code, tests, dependencies, or database changes.
