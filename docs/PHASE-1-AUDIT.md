# SmartBiz AI — Phase 1 Repository Audit

Audit date: 2026-12-17
Repository: https://github.com/aqsa745-s/SmartBiz-AI
Audited branch: main
Audit branch: smartbiz-phase1-audit

## 1. Existing architecture

- Next.js 15 / React 19 / TypeScript frontend at the repository root, with route files under `app/`.
- FastAPI backend scaffold under `backend/app/main.py`.
- PostgreSQL schema draft under `database/schema.sql`.
- Vercel configuration exists at the repository root.
- The visual identity is a dark navy dashboard with cyan/turquoise accents and a CSS-based interactive workflow visualization.

## 2. Existing features

The single-page frontend contains navigation/views for:
- Overview dashboard
- Business Flow
- Sales & Orders
- Inventory
- Purchasing
- Customers / CRM
- Finance
- Employees
- Analytics & Reports
- AI Intelligence
- Automation
- Settings

The UI includes demo orders and products, order creation in React state, search, a CSV export, demo stock alerts, simple rule-based AI answers, and a workflow map.

## 3. What currently works (based on source inspection)

- The frontend has a Next.js development/build setup.
- Navigation switches between existing dashboard sections.
- Demo order creation updates local React state.
- Order search filters the current in-memory demo orders.
- The dashboard derives several totals from the current in-memory demo orders/products.
- The analytics view can export the current demo orders to CSV.
- The AI preview can answer a few hard-coded categories of questions from current demo state.
- The CSS workflow map has selectable department nodes.
- FastAPI exposes a root health response and a modules-list endpoint.
- A frontend health route exists at `app/api/health/route.ts`.

These are source-level findings, not a claim that a production deployment or all flows have been runtime-tested.

## 4. Incomplete or misleading demo behavior

- Frontend records are hard-coded and stored only in React state; refresh loses changes.
- The dashboard includes illustrative/static values and a hard-coded trend chart.
- Add Product, Add Employee, purchase-order creation, notification, and automation controls mostly show preview/toast messages rather than persisting records.
- Customer records are inferred from demo sales, not maintained as independent CRM records.
- Finance expenses/profit are estimated using a fixed percentage, not ledger transactions.
- AI is local rule-based demo logic; Gemini and RAG are not connected.
- The workflow visualization is CSS-based, not Three.js/React Three Fiber and not connected to live departmental records.
- Several labels describe operational states that are not backed by a live service.

## 5. Backend and database gaps

- FastAPI currently has only health and module-list endpoints.
- No SQLAlchemy models, database session, migrations, CRUD routers, or seed process were found in the audited tree.
- The SQL draft contains only businesses, users, products, customers, and sales; it is not a complete implementation and is not automatically applied.
- No order items, inventory movement ledger, suppliers, purchase orders, payments, expenses, employees, roles/permissions, notifications, automation logs, AI conversations/documents, audit logs, or subscriptions are implemented in the schema.
- No registration/login/session/password-reset API exists.
- No backend business-level authorization or tenant isolation is implemented.

## 6. Security and operational gaps

- The existing frontend demo is not an authentication boundary.
- Backend CORS currently allows only `http://localhost:3000`; production frontend origin configuration is missing.
- JWT secret and database URL placeholders exist in `.env.example`, but are not used by the current API.
- No migration or backup strategy is present.
- No automated test suite or CI workflow was found in the repository tree.
- No configured Gemini or payment provider integration was found.

## 7. Files inspected

- `package.json`
- `app/page.tsx`
- `app/globals.css`
- `app/layout.tsx`
- `app/api/health/route.ts`
- `backend/app/main.py`
- `backend/requirements.txt`
- `backend/.env.example`
- `database/schema.sql`
- `README.md`
- `vercel.json`

## 8. Recommended implementation order

1. Establish backend configuration, SQLAlchemy database connection, health/readiness checks, migrations, and repeatable demo seeding.
2. Implement secure authentication and business memberships with tenant-scoped authorization.
3. Implement product/category and inventory movement APIs, then connect the existing Inventory UI.
4. Implement customers, sales/orders, order items, payments, and transactional stock deduction.
5. Implement suppliers and purchase receiving with stock movement records.
6. Implement finance ledger and employee/role management.
7. Replace dashboard demo metrics/charts with scoped database aggregates.
8. Add notifications, reports, and CSV/PDF exports.
9. Add real background automation with execution logs and idempotency.
10. Integrate Gemini only through the backend with authorized business context; then add document RAG.
11. Add evidence-based forecasting and improve the operations visualization with live data.
12. Add subscription architecture only after core business operations and security are stable.
13. Add automated tests, deployment checks, observability, backups, and production hardening.

## 9. Phase 1 conclusion

The repository is a useful visual and interactive demo starter, not yet a functional SaaS backend. Preserve the existing Next.js dashboard and Vercel configuration. Build the backend and database in small, testable increments; do not replace the current dashboard wholesale.

No existing production files were overwritten during this audit.
