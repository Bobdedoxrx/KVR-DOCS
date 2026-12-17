# P1 Identity Schema V1.0
Status: REVIEW ONLY. Do not execute without owner approval.
Depends on: docs/DATA_MODEL_RLS_V1.md

## Tables
organizations:
  id uuid PK, tenant_id uuid NOT NULL, organization_id uuid NOT NULL,
  type text CHECK (type IN ('factory','distributor','retailer','platform')),
  name text NOT NULL, status text NOT NULL DEFAULT 'active',
  created_by uuid NOT NULL, ownership text NOT NULL,
  scopes text[] NOT NULL DEFAULT '{}', project_id uuid NULL,
  created_at timestamptz DEFAULT now(), updated_at timestamptz DEFAULT now()

users:
  id uuid PK, tenant_id uuid NOT NULL, organization_id uuid NOT NULL,
  email text NOT NULL, role text CHECK (role IN ('owner','admin','manager','staff','viewer')),
  status text NOT NULL DEFAULT 'active',
  created_by uuid NOT NULL, ownership text NOT NULL,
  scopes text[] NOT NULL DEFAULT '{}', project_id uuid NULL,
  created_at timestamptz DEFAULT now(), updated_at timestamptz DEFAULT now(),
  UNIQUE (tenant_id, email)

organization_members:
  id uuid PK, tenant_id uuid NOT NULL, organization_id uuid NOT NULL,
  user_id uuid NOT NULL REFERENCES users(id),
  role text NOT NULL, scopes text[] NOT NULL DEFAULT '{}',
  created_by uuid NOT NULL, ownership text NOT NULL, project_id uuid NULL,
  created_at timestamptz DEFAULT now(), updated_at timestamptz DEFAULT now(),
  UNIQUE (organization_id, user_id)

audit_logs:
  id uuid PK, tenant_id uuid NOT NULL, organization_id uuid NOT NULL,
  user_id uuid NOT NULL, action text NOT NULL,
  entity text NOT NULL, entity_id uuid NOT NULL,
  before jsonb NULL, after jsonb NULL,
  created_at timestamptz DEFAULT now()
  -- Append only: no UPDATE, no DELETE policy

## RLS template for every table above
ALTER TABLE <table> ENABLE ROW LEVEL SECURITY;
ALTER TABLE <table> FORCE ROW LEVEL SECURITY;

CREATE POLICY tenant_isolation ON <table>
USING (
  tenant_id = current_setting('app.tenant_id', true)::uuid
  AND organization_id = current_setting('app.organization_id', true)::uuid
)
WITH CHECK (
  tenant_id = current_setting('app.tenant_id', true)::uuid
  AND organization_id = current_setting('app.organization_id', true)::uuid
);

## Rules
- No service_role in browser/frontend/mobile
- Cross-organization access only via Governance Kernel approval
- Every write: identity -> organization -> scopes -> policy -> audit log
