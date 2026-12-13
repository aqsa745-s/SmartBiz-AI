# SmartBiz AI — Complete Starter Project

A premium, responsive business-management starter based on the dashboard files supplied for this project. It includes a Next.js frontend, interactive demo modules, a FastAPI backend scaffold, and an initial PostgreSQL schema.

## Included modules

- Overview dashboard and sample analytics
- Sales: add and search demo transactions
- Inventory: add products and highlight low stock
- Customers: customer directory derived from sales
- Finance: totals calculated from current demo sales
- Reports: export sales to CSV
- AI Assistant: local rule-based demo answers (Gemini is not connected)
- Automation: preview cards for planned workflows
- Settings and API health endpoint
- FastAPI starter API and PostgreSQL multi-business schema proposal

## Requirements

- Node.js 20.9 or newer (Node 22 LTS is recommended)
- npm
- Optional for backend: Python 3.10+ and PostgreSQL

## Run the frontend on Windows

1. Extract `SmartBiz-AI-Complete.zip`.
2. Open the extracted `smartbiz-ai` folder in VS Code.
3. In VS Code select **Terminal → New Terminal**.
4. Run:

   ```powershell
   npm install
   npm run dev
   ```

5. Open http://localhost:3000 in your browser.
6. Check http://localhost:3000/api/health for the frontend API health response.

Stop the development server with `Ctrl + C` in the terminal.

## Run the optional FastAPI backend

Open a second terminal in the project folder:

```powershell
cd backend
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Then open http://localhost:8000/docs.

## Important current limitations

This is a runnable development starter, not a production-ready commercial SaaS yet. The frontend demo data is held in React state and resets when the page is refreshed. The FastAPI service currently exposes health and module-list endpoints only. The SQL file is a proposed initial schema and is not automatically applied. Authentication, tenant authorization, database CRUD, Gemini/RAG integration, payments, backups, audit logs, and production security still need implementation and testing before real customer use.

Never put a Gemini API key in frontend code. Store secrets on the backend in environment variables. Before launch, enforce business-level access checks on every database query and test tenant isolation.


## SmartBiz AI Command Center (v1.1)
This upgrade adds a premium dark business command center, a CSS 3D interactive department map, end-to-end order lifecycle, operations health, alerts, channel mix, inventory and procurement views, finance estimates, team view, CRM, analytics export and a demo AI copilot.

### Run
1. Install Node.js LTS.
2. Open this folder in VS Code.
3. Run `npm install`.
4. Run `npm run dev`.
5. Open http://localhost:3000.

### Important
All displayed records and performance indicators are sample/demo data stored in page state. The 3D map is an interactive CSS 3D visualization, not a live ERP integration. Real multi-tenant authentication, persistent database, live payment, Gemini API, accounting ledger, shipping and production security still require backend configuration and testing.
