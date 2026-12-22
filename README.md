# Smart Business Management & Automation System

A dark enterprise-style business workspace being rebuilt in stages. The current interface opens without login or registration, as requested.

## Current deployment mode

- **No login / registration screen.**
- The backend creates or reuses one shared synthetic demo workspace for unauthenticated requests.
- Use synthetic demonstration records only. Do not enter private customer, employee, financial or other confidential business information.
- This shared demo mode is temporary and is not secure multi-tenant production operation.

## Stack

- Frontend: Next.js 15, React 19, TypeScript, Tailwind CSS.
- Backend: FastAPI, SQLAlchemy, SQLite by default; PostgreSQL can be configured through `DATABASE_URL`.
- API prefix: `/api/v1`.

## Run locally on Windows

### Backend
```powershell
cd backend
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

### Frontend
Create `.env.local` in the repository root:
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```
Then:
```powershell
npm install
npm run dev
```
Open http://localhost:3000.

## Implemented in the current build

- Fifteen module workspaces are present in the navigation.
- Existing database-backed records and endpoints for products, customers, suppliers, employees, expenses and sales.
- Sales creation validates stock and deducts inventory; cancelling/refunding restores stock.
- Dashboard totals are calculated from saved demo records.
- CSV sales export.
- Low-stock and pending-order operational alerts.
- Rules-based AI assistant responses; optional Gemini integration if configured server-side.
- A three-month moving-average sales estimate.
- Interactive what-if calculator for price, sales-volume and operating-expense assumptions.
- Rules-based inventory/expense review signals.

## Not yet complete

The current build is **not yet the complete 15-module enterprise platform** described in the master specification. Branches/departments, full task and attendance management, warehouse transfers, purchase-order approvals, normalized finance ledgers, CRM segmentation/churn models, evaluated ML pipelines, RAG, multi-agent orchestration, workflow authoring/execution, explainable risk models, scheduled reporting, PDF/Excel exports, RBAC, tenant isolation, audit/backup controls and comprehensive automated tests remain pending or require further implementation.

Do not interpret visible navigation entries as proof that every capability is complete. The README and implementation checklist must be updated as each feature is actually built and tested.

## Production cautions

Before using real business data, remove shared demo access and implement authentication, role-based authorization, tenant isolation, managed PostgreSQL, migrations, rate limiting, secure file handling, audit logging, backups, monitoring and a security review. Host FastAPI separately from Vercel and configure `NEXT_PUBLIC_API_URL` to the backend's public HTTPS URL. Keep API keys on the server only.
