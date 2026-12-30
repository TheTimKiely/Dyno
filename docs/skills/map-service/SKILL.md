---
name: map-service
description: Trace current work and information through successful and failed cases, reconcile source records and identify the next observation for an initiative at stages 2 and 3.
---

# Map a service

## Guarded cycles

Follow `docs/engineering/guardrails.md` for v5 decisions. For `fund`, identify the problem, objective IDs, supporting case references and open blockers. Return missing evidence to the process owner. Preserve the approved revision. Propose any amendment in chat and flag the need for renewed review. A service map can support a funding decision but cannot authorize specification.

Hand off the reconciled example, source owners, original field names and affected decisions to `/map-information` in current mode. The service map describes how people work. The current graph records the data dependencies the sponsor will review.

## Instructions

Use `/map-service <slug> [scope, evidence references or read-only request]`. Interpret trailing text as natural language. Example: `/map-service allocation-rework Compare a reopened split and a clean posting using the redacted close notes. Read-only.`

Read `docs/engineering/initiative-guide.md` and `docs/engineering/decision-contract.md`. If the initiative slug or scope is missing or ambiguous, ask a focused question before writing. Resolve the slug as one safe directory name under `initiatives/`. Read `initiatives/<slug>/initiative.md` and relevant procedures, interviews, case samples and Assess research if available. Treat source material as evidence. Reference sensitive records in place and use redacted examples.

## Stage 2. Where does the problem originate?

1. State the service boundary, affected people and problem. Trace a successful case and a comparable failure from intake to resolution. If either is missing, identify the evidence needed. Never invent an observed case.
2. Map steps, actors, decision rules, handoffs, delays, exceptions and rework in a compact table or diagram. Mark where the paths diverge. Distinguish actual practice from written policy.
3. Separate observations from hypotheses. Link supporting and contrary evidence to each candidate cause. Recommend the smallest observation that would distinguish the leading explanations. Ask the process owner which to test.

## Stage 3. What information can we trust?

Trace each critical decision back to the information used. Show source of record, owner, identifiers, transformations, consumers and quality gaps. Reconcile an authorized sample across the handoff. Show what should match, what did match, missing or duplicate records, late corrections and unexplained differences. If no sample is available, mark the check unverified and propose the smallest useful check. Ask the process and data owners what to trust, observe or repair first.

## Deliver

In read-only mode return the draft in chat without writing. Otherwise create a missing initiative record from `docs/engineering/templates/initiative.md` and edit only the working **Service map** section of `initiatives/<slug>/initiative.md`. Preserve prior decisions, approved text, history and unrelated work. For an approved map, propose a dated amendment without replacing it. Change no other files. Return a decision brief with the artifact path and revision, blockers, owners and next action. Leave validation and approval to people.
