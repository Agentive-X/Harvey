# Harvey architecture

## Status

Target architecture brief, not an implementation or compliance assertion. Keep this document synchronized with the actual deployment and approved product scope.

## Current repository evidence

The public page describes US federal and all 50 states; the product owner has confirmed global direction, but neither establishes implemented coverage. The owner-selected review-only candidate is US federal materials plus states not yet selected, focused on commercial services/SaaS contract review with synthetic cases and public primary sources. A qualified attorney reviewer is not yet arranged, so legal conclusions remain blocked. See the [legal scope proposal](../legal-scope-proposal.md).

## Phase 1 local prototype

- `apps/web` is a React/Vite/TypeScript interface for selecting one of two fixed synthetic samples and browsing its section headings and exact text.
- `services/api` serves those in-memory fixtures through `GET /api/contracts` and `GET /api/contracts/{contract_id}`. Unknown identifiers return `404`.
- The API binds to localhost for development and the Vite server proxies `/api` locally. No document upload, user-provided text, database, model, external source request, or persistence exists.
- The UI displays the fixtures verbatim. It does not classify legal issues, interpret clauses, verify authorities, assess risk, generate advice, or edit contracts.
- The fixtures are invented interface data, not legal documents. Synthetic test success does not establish legal accuracy or approval.

## Target service boundary

This product owns its domain workflow, API/UI, data model, evaluations, and product-specific integrations. Shared identity, authorization, model access, approvals, audit, and handoff capabilities are proposed platform contracts; no runtime dependency is assumed until it is implemented, versioned, and reviewed.

## Request flow

1. Authenticate and resolve workspace, role, product entitlement, and current policy.
2. Validate and classify the request; retrieve only tenant-authorized evidence.
3. Execute a versioned workflow using allowlisted models and tools; treat user documents and connector output as untrusted.
4. Validate the output and preserve required evidence/provenance.
5. Pause for approval before consequential external effects; reauthorize at execution time.
6. Record actor, workspace, workflow/policy/model versions, approval, outcome, and correlation ID with sensitive payloads minimized.

## Product-specific data and controls

Contracts, legal advice requests, employment/commercial records, and confidential documents. Workspace isolation, access controls, encryption, retention limits, and no-training vendor terms are required before customer uploads.

## Dependencies and failure behavior

Use explicit timeouts, bounded retries, idempotency for external actions, and visible escalation for unrecoverable failures. Model/provider outages must not silently produce success-shaped responses. Define degraded behavior and rollback before enabling a live integration.

## Not yet specified

Cloud topology, shared runtime contracts, data residency/retention, SLOs, and operational owners remain open until approved in the organization architecture and product decisions.
