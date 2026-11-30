# Harvey product overview

## Status and source

This working product brief is based on the public product page reviewed on 2026-11-30. It describes intended behavior, not proof of implementation or production readiness. See https://www.agentivex.online/agents/harvey.

## Users and outcome

Owner-confirmed product direction (2026-11-30): global legal assistance. The public page remains US-focused for contract review, document drafting, compliance tracking, legal research, risk flags, and business guidance with jurisdiction-specific citations. The global direction does not establish coverage in any jurisdiction.

## Primary workflows

- Capture the matter, customer role, goals, and applicable jurisdiction(s).
- Analyze authorized documents and return ranked issues, citations, and uncertainty.
- Prepare editable drafts or an attorney-ready brief for human review.

## Guardrails and non-goals

- Not a law firm and does not provide legal representation.
- Never sign, send, file, or represent a user; escalate litigation, criminal, and high-stakes matters.
- State jurisdiction and cite the source for every legal conclusion.

## Acceptance conditions

- The user can review inputs, evidence, output, and uncertainty before relying on consequential results.
- Every action is authorized for the current workspace and actor; cross-tenant access is denied and tested.
- External effects are disabled by default until the product owner approves a scoped policy and human-review path.
- Failures, incomplete data, and escalation are visible; retries do not duplicate irreversible work.
- Domain evaluation uses reviewed synthetic cases and named acceptance thresholds.

## Open product decisions

- Select initial jurisdictions and legal practice areas for the first supported workflow.
- Approve source corpus, licensing/update cadence, attorney review, and escalation policy before jurisdiction-specific analysis.
- Define country-by-country validation and maintenance gates; global direction is not a coverage claim.
