---
name: wiki-audit
description: Check the engineering wiki for broken links, unsupported claims, drift and conflicts with current sources.
---

# Wiki Audit

## Guarded cycles

Follow `docs/engineering/guardrails.md` for active cycles. Compare material wiki claims to the dated initiative evidence and current approved revision. Flag stale guidance even when its link resolves. Ask the practice owner which sources should be reconciled. Keep any requested repair outside an active increment unless explicitly in scope.

Check flow links against the intended initiative, cycle and revision. Flag stale snapshots, proposed flows presented as observed, and claims with no record-level evidence. Keep raw source data out of wiki pages.

## Instructions

Run `python tools/ssw_wiki_lint.py` from the repository root. Read docs/wiki/index.md and relevant topics. Check links manually where automated checking is not possible. Compare verified claims against cited source files, versioned specs, ADRs and tests. Check external claims using the exact primary source when available; flag offline/unverified references. Look for stale conclusions, duplicates, unsupported generalizations, contradictions, orphan topics, pending proposals that appear to have become instructions, and obsolete decisions with no successor. A valid link is not evidence that the claim is true. Report findings by severity, source, and proposed repair.

Read-only by default. When the user asks to repair factual index/link/reference problems, fix those directly without changing policy. Propose material changes to approved standards, decisions or requirements through /capture-learning and apply only after explicit approval. Do not treat the wiki as a source of new requirements. Run the structural checker again after any repairs and state what remains unverified.

Present only actionable drift, conflict or provenance gaps, with source, severity, recommended disposition and whether human approval is needed. If no issues are found, state the scope checked and what was not verified.
