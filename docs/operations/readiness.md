# Operations readiness

## Current status

Phase 1 provides a local-only synthetic section explorer and FastAPI read API.
There is no production deployment, authentication, user document ingestion,
database, external model/source connection, or persistent storage. The
prototype is not production ready and must not be exposed publicly.

## Local prototype checks

- API tests: `python -m pytest tests` from `services/api`
- Web typecheck and production build: `npm ci` then `npm run build` in `apps/web`
- Run instructions and local binding details: [repository README](../../README.md)

All domain material is fixed synthetic text. No external legal source is fetched
or verified, and no legal conclusion or attorney review is performed.

## Before any production launch

- Assign service, security, privacy, and domain owners; approve data flows and retention/deletion.
- Document environments, configuration names, secret sources, deployment steps, and access boundaries.
- Define SLOs, health/readiness checks, dashboards, alerts, support escalation, and cost limits.
- Exercise backup restoration, incident response, credential revocation, rollback, and provider outage behavior.
- Validate accessibility and user-visible escalation/approval flows.
- Complete product-specific safety, security, and domain acceptance in a non-production environment.
- Confirm production external actions are disabled until required approvals and guardrails are proven.

## Runbook links

No product runbook exists yet; legal corpus update and incident-response procedures are phase gates.

## Release status

Do not infer production readiness from a successful build, a marketing page, or a passing local test. Record evidence, reviewers, known limitations, and rollback criteria for each release.
