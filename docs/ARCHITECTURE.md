# SmartBiz AI — Target Application Architecture

## Product scope
SmartBiz AI is a multi-tenant business operations platform. Its 15 modules share one authenticated workspace, one relational data model, a common audit trail, and a permission-aware service layer. The product must not present demo values as live business data.

## Existing technology baseline
- Frontend: Next.js 15 App Router, React 19, TypeScript.
- Backend: FastAPI, Pydantic, SQLAlchemy 2.
- Database: PostgreSQL for production; SQLite only for local development and automated tests.
- Authentication: short-lived access tokens plus refresh-session revocation, password hashing, and business-scoped authorization.
- AI/ML: Python service layer using scikit-learn for explainable baseline models; optional LLM provider accessed only from the backend.
- Deployment: Next.js on Vercel; FastAPI and PostgreSQL on managed services. Vercel must not be treated as the Python API host.

## Runtime architecture
```text
Browser
  |
  v
Next.js App Router (UI, forms, charts, server-safe API client)
  |
  | HTTPS + access token
  v
FastAPI /api/v1
  |-- Auth & authorization
  |-- Module routers
  |-- Domain services
  |-- AI/ML services
  |-- Automation scheduler/worker
  |-- Reporting/export services
  |
  v
SQLAlchemy repositories / transaction boundary
  |
  v
PostgreSQL
  |-- tenant-owned operational records
  |-- inventory and finance ledgers
  |-- automation and AI audit records
  |-- user, role, permission and session records
```

## Target repository structure
```text
SmartBiz-AI/
├── app/                         # Next.js App Router
│   ├── (auth)/                  # sign-in, registration, recovery
│   ├── (workspace)/             # authenticated workspace routes
│   │   ├── dashboard/
│   │   ├── operations/
│   │   ├── inventory/
│   │   ├── sales/
│   │   ├── finance/
│   │   ├── customers/
│   │   ├── people/
│   │   ├── procurement/
│   │   ├── intelligence/
│   │   ├── assistant/
│   │   ├── automations/
│   │   ├── risk/
│   │   ├── simulations/
│   │   ├── reports/
│   │   └── administration/
│   ├── components/              # reusable UI components
│   ├── lib/                     # typed API client and UI utilities
│   └── globals.css
├── backend/
│   ├── app/
│   │   ├── api/v1/              # versioned routers
│   │   ├── core/                # settings, security, dependencies
│   │   ├── db/                  # engine, session, base
│   │   ├── models/              # SQLAlchemy entities
│   │   ├── schemas/             # Pydantic request/response types
│   │   ├── repositories/         # tenant-scoped persistence
│   │   ├── services/             # business rules and transactions
│   │   ├── ml/                   # training, inference, evaluation
│   │   ├── automation/            # rules, scheduler, task execution
│   │   └── main.py
│   ├── tests/
│   │   ├── unit/
│   │   ├── integration/
│   │   └── security/
│   ├── alembic/                  # versioned database migrations
│   └── requirements.txt
├── database/
│   ├── schema-v2.sql             # target PostgreSQL relational schema
│   └── seeds/                    # clearly-labelled optional demo data
├── docs/
├── scripts/
├── .env.example
├── package.json
└── README.md
```

## Cross-cutting engineering rules
1. Every tenant-owned table carries a non-null business_id, directly or through a parent relation.
2. Every read and write is scoped to the authenticated user's business and permission.
3. Money uses fixed-precision NUMERIC/Decimal, never binary floating-point.
4. Inventory changes are recorded in an immutable movement ledger; sales and purchase receiving update stock inside database transactions.
5. Financial transactions are ledger-backed; dashboard profit is derived from recorded revenue and expenses, not a guessed percentage.
6. Critical mutations write audit events with actor, action, entity, timestamp and safe metadata.
7. AI responses are labelled as generated; model outputs never silently mutate operational records.
8. ML predictions expose training window, target, model version, evaluation metrics and confidence/limitations.
9. Automations are idempotent, logged, retryable and permission-scoped.
10. Secrets are environment variables; no API keys or credentials enter source control.
11. Schema changes use Alembic migrations. Production startup must not silently mutate schema.
12. API errors are structured and do not leak stack traces, tokens, hashes or private tenant data.

## Delivery sequence
- Stage 1: architecture, module boundaries, database model, configuration and repository baseline.
- Stage 2: backend modularization, migrations, authentication, tenant isolation and audit foundations.
- Stage 3: core operations, inventory, sales, finance, CRM, HR and procurement.
- Stage 4: dashboard, reporting and operational analytics.
- Stage 5: ML forecasting, AI assistant, risk detection and what-if simulation.
- Stage 6: workflow automation, administration, security hardening and integration tests.
- Stage 7: deployment, monitoring, backup/restore and acceptance testing.

## Stage 1 acceptance criteria
- [x] Existing repository and technology baseline inspected.
- [x] Existing MVP gaps recorded in docs/PHASE-1-AUDIT.md.
- [x] Target frontend/backend folder architecture documented.
- [x] Fifteen module boundaries documented.
- [x] Relational target schema drafted.
- [ ] Backend refactor and database migrations implemented in Stage 2.
- [ ] Full module acceptance tests completed in later stages.
