# Harvey
Harvey is a proposed legal-assistance product with a global direction; this is not a claim of supported jurisdiction or legal coverage. The current review-only candidate is commercial services/SaaS contract review using synthetic cases and public primary sources. The state list and attorney-review path remain open. See the [legal scope proposal](docs/legal-scope-proposal.md).

See [docs/HANDOFF.md](docs/HANDOFF.md) for the current plan and status, including the pattern-based clause inventory (`POST /api/clause-inventory`).

## Engineering documentation

- [Product overview](docs/product/overview.md)
- [Legal scope proposal](docs/legal-scope-proposal.md)
- [Architecture](docs/architecture/overview.md)
- [Security baseline](docs/security/baseline.md)
- [Operations readiness](docs/operations/readiness.md)
- [Contributing](CONTRIBUTING.md)
- [Security reporting](SECURITY.md)

## Phase 1 prototype

The local prototype lets you browse fixed, fictional commercial-services
samples by section. It displays sample headings and text only. It does not
interpret clauses, apply law, fetch legal sources, accept uploads, use a model,
or store data. Do not use it to review a real contract.

## Run locally (PowerShell)

Start the API in one terminal:

```powershell
Set-Location services/api
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8003
```

Start the web app in a second terminal:

```powershell
Set-Location apps/web
npm ci
npm run dev
```

Open `http://127.0.0.1:5176`. The web app proxies API requests to the local
service on `127.0.0.1:8003`.

## Verify

```powershell
Set-Location services/api
.\.venv\Scripts\python.exe -m pytest tests
```

```powershell
Set-Location apps/web
npm run build
```
