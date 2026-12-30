---
name: capture-learning
description: Identify reusable guidance from the current feature, feedback, review or standalone observation and record it as a proposal, without changing approved rules.
---

# Capture Learning

## Guarded cycles

Follow `docs/engineering/guardrails.md` for active cycles. Keep proposals separate from the decision record. Link the relevant stage and reviewed revision. If writing the proposal would cross an approved work boundary, return it in chat for later recording. Ask which wording, if any, the practice owner wants to adopt.

## Instructions

Accept a feature directory and/or the user's recent feedback. Review the relevant design/decision record, verification evidence, and existing docs/wiki/index.md and approved authorities. Capture only information that adds value beyond the immediate work. Distinguish a factual finding from a preference, project rule, architectural decision, reusable procedure, feature-specific requirement, or external research claim. If the user's chosen scope is uncertain, suggest it and request a decision.

Outside an active implementation boundary, write proposal entries into the active feature's design/learning.md (link them from docs/wiki/inbox.md if useful), or directly into the inbox for standalone or cross-project discoveries. Do not duplicate a previous proposal. Use a stable local ID and these fields:

- ID and status (pending)
- Observation or preference, accurately paraphrased
- Evidence (actual file, user's instruction, test output, or cited primary source)
- Suggested scope (feature, project, personal, or reference only)
- Suggested authoritative destination (specific path or personal guideline)
- Proposed wording/change and rationale
- Existing rule potentially affected, or 'none identified'
- Decision (pending)

Show only meaningful proposals and invite the user to select or revise them. Do not add unverifiable facts, credentials or raw sensitive content to the wiki. Do not update the constitution, AGENTS.md, existing standards, code, tests, global preferences, or accepted decision records during capture. No proposal is also a valid outcome.

Use the decision contract: present a short list of proposed enduring changes, each with observed evidence, recurrence/risk, exact proposed wording and chosen scope. Recommend changing a deterministic guide/sensor (test, linter, or script) when that would prevent the same mistake more reliably than another instruction. A candidate for a new executable control is still a proposal. Avoid capturing routine implementation history or speculative lessons.
