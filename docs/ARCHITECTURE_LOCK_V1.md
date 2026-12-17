# KVRAT.ai Architecture LOCK V1.0
Status: LOCKED - Binding
In case of conflict, this LOCK prevails over any other document, code, or AI suggestion.
This is a target architecture, not a description of current implementation.

## Identity
K.V.R = Parent system: Intelligence, Engineering, Management, Governance
KVRAT.ai = Product: Intelligent digital commerce, independent business logic
Final products only. 10 sectors. 200 categories. No raw materials.
Launch: Cairo, Giza, Qalyubia
Channels: B2B + B2C + B2B2C together

## 8 Layers - No layer skipped, no layers merged
1. Governance - K.V.R: Brain, Planner, Orchestrator, Governance Kernel, Audit
2. Channels: Marketplaces, Business & Supplier Portal, Consumer Experience
3. Commerce Backend: IAM, Tenants, Catalog, Suppliers, Marketplace, Orders, RFQ, Pricing, Inventory, CRM
4. Commerce Intelligence: Matching, Discovery, Analytics, Recommendations, Forecasting - recommendation only
5. Logistics KBA: Warehouse, Fulfillment, Packaging, Shipping, Tracking
6. Digital Services: QR Identity, Loyalty, Promotions, Ratings
7. Shared Platform: API Gateway, Events, Files, Payments, Integrations
8. Data Infrastructure: PostgreSQL, Search, Analytics, Cache, Audit Logs

## Governance Kernel Flow - Mandatory
Analyze -> Plan -> Governance Kernel -> Approve (human, logged) -> Execute -> Verify -> Document -> Report
No automatic execution. No order, payment, or shipping without human approval.
AI reads within user permissions. AI never executes or modifies a transaction.
Rejection stops execution, is logged and reported.

## Data Isolation - Mandatory
Every data table: tenant_id, organization_id, user_id, ownership, scopes, project_id
Row Level Security + FORCE ROW LEVEL SECURITY
App role: does not own tables, no BYPASSRLS
Prisma: user context inside same transaction
service_role: never in browser, never for user requests
Hiding in UI is NOT isolation.

## Build Rules
Modular Monolith on NestJS first. No microservice without proven need.
No new Backend before auditing current repository.
Frontend: Next.js + React + TypeScript
Backend: NestJS + Prisma
Data: PostgreSQL (Supabase)
Automation: n8n only through Governance Kernel

## Change Control
No change except: written owner request -> impact analysis -> governance review -> V1.1 release
Any deviation must be rejected with reference to this LOCK.

Build Once, Govern Always, Scale Forever.
