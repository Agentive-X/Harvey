# Harvey handoff and plan

Last updated: 2026-12-12

## Source of truth

- Public page: https://www.agentivex.online/agents/harvey (Legal Agent: contract review, drafting, compliance monitoring; not legal representation; no signing, sending or filing; high-stakes matters escalated).
- Owner direction: global legal assistance; the review-only candidate scope is U.S. federal plus selected states for commercial SaaS/services contracts ([legal-scope-proposal.md](legal-scope-proposal.md)). Jurisdictions and practice areas are not yet approved (platform decision PD-002).

## Plan

| # | Step | Status |
|---|---|---|
| 1 | Synthetic contract section explorer. | Done (earlier PR) |
| 2 | Jurisdiction-neutral **clause inventory**: paste contract text, split into sections, locate 14 common SaaS/services clause types with exact quoted excerpts, list types not located. No interpretation or advice. | Done (PR feat/harvey-clause-inventory) |
| 3 | Clause checklist profiles per contract type (SaaS subscription, professional services, DPA) with "expected but missing" flags reviewed by a lawyer. | Built, awaiting lawyer review: `GET /api/checklist-profiles`, `POST /api/clause-checklist`; 9 new clause categories (deliverables/acceptance, contractor status, non-solicitation, and six DPA categories). Profiles live in `services/api/app/checklists.py` with `reviewed_by=None`, so every result says it is an unreviewed draft. A lawyer needs to confirm or change the expected/common lists, then set `reviewed_by`. UI: contract type picker in the clause panel. |
| 4 | Upload `.docx`/`.pdf` text extraction (local, no storage). | Done: `POST /api/extract-text` reads the file in memory (≤5 MB; `.docx` checked for a document body and ≤50 MB uncompressed; PDFs ≤300 pages, password-protected rejected), returns text plus warnings for pages without a text layer, and stores nothing. New dependencies: `pypdf` (BSD), `python-docx` (MIT), `python-multipart` (Apache-2.0), `lxml` (BSD). UI: upload control fills the clause panel. Scanned PDFs need OCR, which is not included. |
| 5 | Jurisdiction-specific review notes with citations, starting with the approved state list and a licensed source corpus. | Blocked on PD-002 (states, corpus licensing, attorney reviewer) |
| 6 | Drafting from approved templates; redline comparison. | After step 5 |

## Verification (2026-12-12)

- `python -m pytest tests` in `services/api`: 19 passed (adds 5 extraction tests).
- `npm run build` in `apps/web` (includes typecheck): passed.
- Not verified: UI in a browser; pattern accuracy on real contracts (no evaluation set yet).

## Known gaps

- Keyword patterns produce false positives (e.g. "fees" in an unrelated section) and miss unusual wording; results are a navigation aid only.
- Section splitting relies on numbered or upper-case headings.

## Open decisions for the owner

1. Approve the first state list and contract types (unblocks step 5).
2. Source corpus and licensing for statutes/case law; attorney reviewer and escalation path.
