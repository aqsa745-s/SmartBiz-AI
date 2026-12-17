# SmartBiz AI — full-stack MVP

A Next.js frontend connected to a FastAPI backend. Includes account registration/login, business-scoped data, persistent database storage, inventory, sales, customers, suppliers, employees, expenses, dashboard KPIs and CSV export.

## Run on Windows

Requirements: Node.js 20.9+ and Python 3.10+.

### Backend (terminal 1)
```powershell
cd backend
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:JWT_SECRET="use-a-long-random-secret-here"
$env:CORS_ORIGINS="http://localhost:3000"
uvicorn app.main:app --reload --port 8000
```
SQLite database `backend/smartbiz.db` is created automatically. API docs: http://localhost:8000/docs

### Frontend (terminal 2, repository root)
Create `.env.local` containing:
```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```
Then run:
```powershell
npm install
npm run dev
```
Open http://localhost:3000 and register your business.

## Features
- Signup/login with PBKDF2 password hashing and signed JWT sessions.
- Tenant-scoped records for each registered business.
- Product/customer/supplier/employee/expense create, list and delete.
- Sales creation validates stock and deducts inventory in a database transaction.
- Cancel/refund order status restores sold inventory.
- Dashboard revenue, expenses, profit, orders, customers, product counts and reorder alerts.
- CSV sales export.

## Production checklist
This is a functional MVP, not a fully audited enterprise SaaS. Before public launch, use managed PostgreSQL (not serverless SQLite), set a unique strong JWT_SECRET, set exact production CORS_ORIGINS, use HTTPS, add rate limiting, email verification/password reset, database migrations, backups, monitoring and security review. Host FastAPI separately from Vercel and set NEXT_PUBLIC_API_URL to its public HTTPS URL. Never deploy with the sample JWT secret.
