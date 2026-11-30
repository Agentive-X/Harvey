# Harvey product overview

## Status and source

This working product brief is based on the public product page reviewed on 2026-11-30. It describes intended behavior, not proof of implementation or production readiness. See https://www.agentivex.online/agents/harvey.

## Users and outcome

Public target: US-focused contract review, document drafting, compliance tracking, legal research, risk flags, and business guidance with jurisdiction-specific citations.

## Primary workflows

- Capture the matter, customer role, goals, and US jurisdiction.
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

- Resolve US scope versus the existing global claim before publishing or implementing legal coverage.
- Approve jurisdictions, source licensing/update cadence, attorney review, and escalation policy.
