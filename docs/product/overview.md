# Harvey product overview

## Status and source

This working product brief is based on the public product page reviewed on 2026-11-30. It describes intended behavior, not proof of implementation or production readiness. See https://www.agentivex.online/agents/harvey.

## Users and outcome

Owner-confirmed product direction (2026-11-30): global legal assistance. The public page remains US-focused for contract review, document drafting, compliance tracking, legal research, risk flags, and business guidance with jurisdiction-specific citations. The global direction does not establish coverage in any jurisdiction.

## Primary workflows

- Capture the matter, customer role, goals, and applicable jurisdiction(s).
- Analyze authorized documents and return ranked issues, citations, and uncertainty.
- Prepare editable drafts or an attorney-ready brief for human review.

## Current Phase 1 boundary

The local prototype has two parts, both jurisdiction-neutral and review-only:

- A synthetic section explorer for fixed invented samples.
- A clause inventory: pasted contract text is split into sections and 14 common SaaS/services clause types are located by heading/keyword patterns, quoting the matched text and listing types not located.

It does not interpret clauses, apply law, provide citations, assess risk, or generate legal advice. See [HANDOFF](../HANDOFF.md).

## Open product decisions

- Select the state list, supported contract forms, party position, and legal issue categories for the first workflow.
- Approve source corpus, licensing/update cadence, attorney review, and escalation policy before jurisdiction-specific analysis.
- Define country-by-country validation and maintenance gates; global direction is not a coverage claim.

The owner-selected, review-only candidate is U.S. federal materials plus selected
states (state list pending), focused on commercial services/SaaS contract review,
with synthetic tests and public primary sources only. A qualified attorney
reviewer is not yet arranged, so legal conclusions remain blocked. See the
[legal scope proposal](../legal-scope-proposal.md); it does not approve coverage.
