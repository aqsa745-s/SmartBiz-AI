# SmartBiz AI — no-login business workspace

SmartBiz AI opens directly into a shared business workspace. Login and registration are intentionally disabled at this stage. The navigation retains the 15 requested business modules.

## Important access limitation
Without login or user separation, anyone who can reach the deployed API may be able to view or change shared workspace records. Use sample/non-confidential data only until authentication and authorization are re-enabled. This is not suitable for confidential production business data.

## Run locally (Windows)

Backend:
```powershell
cd backend
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
$env:CORS_ORIGINS="http://localhost:3000"
uvicorn app.main:app --reload --port 8000
```

Frontend (second terminal, repository root):
```powershell
Set-Content .env.local "NEXT_PUBLIC_API_URL=http://localhost:8000"
npm install
npm run dev
```
Open http://localhost:3000. The shared workspace is created automatically on first API request.

## Current working areas
- Dashboard KPIs and low-stock alerts.
- Product, customer, supplier, employee and expense records (create/list/delete).
- Sales order creation with stock validation and deduction; cancellation/refund restores stock.
- Sales status updates and CSV export.
- AI assistant with optional Gemini integration and local fallback answers.
- Three-month moving-average sales forecast.
- Operational alerts for low inventory and pending orders.
- Live KPI-based 3D-style business view.

## Deployment
Deploy the Next.js frontend to Vercel and FastAPI separately to a Python-capable host. Configure `NEXT_PUBLIC_API_URL` with the backend HTTPS URL and set backend `CORS_ORIGINS` to the exact frontend domain. Configure persistent PostgreSQL through `DATABASE_URL`. Do not use confidential business data while authentication is disabled.
