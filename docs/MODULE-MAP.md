# SmartBiz AI — 15 Module Functional Map

All modules use the same business workspace, identity, permission and audit services. Each capability below is a delivery contract, not a claim that it is already implemented.

| # | Module | Core records | Required working behavior |
|---|---|---|---|
| 1 | Smart Executive Dashboard | KPI snapshots, activity events | Tenant-scoped live KPIs, trends, alerts and drill-down links. |
| 2 | Business Operations Management | departments, tasks, projects, operational events | Create/assign/update tasks, due dates, status tracking and activity history. |
| 3 | Intelligent Inventory Management | products, categories, warehouses, stock movements | CRUD, stock adjustments, reorder thresholds, valuation and movement history. |
| 4 | Sales & Revenue Intelligence | orders, order items, invoices, payments, returns | Transactional order lifecycle, revenue recognition views, sales trends and customer/product breakdowns. |
| 5 | Financial Management | accounts, expenses, journal entries, payment records | Categorized expenses, balanced journal entries, cash-flow and profit/loss reporting. |
| 6 | Customer Relationship Management | customers, contacts, interactions, segments | Customer lifecycle, interaction timeline, segmentation and follow-up reminders. |
| 7 | Human Resource Management | employees, departments, attendance, leave, payroll runs | Employee records, attendance/leave workflows and permission-controlled payroll summaries. |
| 8 | Supplier & Procurement Management | suppliers, purchase orders, purchase items, receipts | Supplier records, PO approval, receiving and automatic inventory ledger updates. |
| 9 | Predictive Business Intelligence | datasets, model runs, predictions, metrics | Reproducible forecasts with evaluation metrics, model versions and clear limitations. |
| 10 | AI Business Assistant | conversations, messages, tool invocations | Ground answers in authorized business data; require confirmation before any write action. |
| 11 | Workflow Automation Center | automation rules, runs, schedules, execution logs | Create/enable/pause rules, idempotent execution, retry history and manual run. |
| 12 | Risk & Anomaly Detection | risk signals, detection runs, review decisions | Explainable rule/statistical flags, severity, evidence and review/resolve workflow. |
| 13 | Business Simulation & What-if Analysis | scenarios, assumptions, simulation runs | Change assumptions and recalculate projected revenue, costs, inventory and cash impact without altering live records. |
| 14 | Smart Reports & Analytics | report definitions, exports, saved filters | Filtered, permission-aware reports and downloadable CSV/PDF outputs. |
| 15 | Security & Administration | roles, permissions, memberships, sessions, audit logs | Role-based access, session revocation, user management, security settings and audit review. |

## Shared workflows
- Sales order → payment status → revenue/finance reporting → customer history.
- Purchase order → goods receipt → stock movement → inventory availability and supplier history.
- Expense entry → finance ledger → dashboard profit/cash-flow reporting.
- Employee record → attendance/leave → payroll summary → finance reporting.
- Inventory movement and sales history → forecast/risk signals → replenishment recommendation.
- Automation rule → scoped trigger → execution log → notification/activity feed.
- AI assistant → authorized read-only tools by default → explicit user confirmation for mutations → audit event.

## Non-functional acceptance
- Tenant isolation tested for every router.
- Role checks tested for every privileged action.
- All financial and stock-changing workflows are transactional.
- API validation rejects negative quantities, invalid money values and cross-tenant identifiers.
- UI loading, empty, success and error states exist for each module.
- No mock metrics are shown as live values.
