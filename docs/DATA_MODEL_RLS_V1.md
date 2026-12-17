# Data Model + RLS V1.0 - P0/P1
Status: LOCKED design. No code before approval.
Stack target: PostgreSQL (Supabase) + Prisma + NestJS
Rule: No table without tenant isolation fields.

## 1. Mandatory fields on EVERY business table
id uuid primary key
tenant_id uuid not null
organization_id uuid not null
created_by uuid not null
ownership text not null
scopes text[] not null default '{}'
project_id uuid null
created_at timestamptz not null default now()
updated_at timestamptz not null default now()

## 2. P1 Identity tables
users: id, tenant_id, organization_id, email, role, status
organizations: id, tenant_id, organization_id, type (factory/distributor/retailer), name, status
organization_members: id, tenant_id, organization_id, user_id, role, scopes
roles: owner, admin, manager, staff, viewer

## 3. RLS rules - mandatory
- ENABLE ROW LEVEL SECURITY on every table
- FORCE ROW LEVEL SECURITY on every table
- Default deny: no policy = no access
- SELECT/INSERT/UPDATE/DELETE only if:
  tenant_id = current_setting('app.tenant_id')::uuid
  AND organization_id = current_setting('app.organization_id')::uuid
- Cross-organization access only via Governance Kernel approval

## 4. Forbidden
- service_role key in browser / frontend / mobile
- Direct DB access bypassing Governance Kernel
- Tables without tenant_id and organization_id
- Weakening RLS for convenience

## 5. Governance Kernel gate
Every write passes: identity -> organization -> scopes -> policy -> audit log
No approval = no execution.

## 6. Audit
audit_logs: id, tenant_id, organization_id, user_id, action, entity, entity_id, before, after, created_at
Append only. No update. No delete.
