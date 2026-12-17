-- P1 Identity V1.0 - REVIEW BEFORE EXECUTE
create extension if not exists pgcrypto;

create table if not exists public.organizations (
  id uuid primary key default gen_random_uuid(),
  tenant_id uuid not null,
  organization_id uuid not null,
  type text not null check (type in ('factory','distributor','retailer','platform')),
  name text not null,
  status text not null default 'active',
  created_by uuid not null,
  ownership text not null,
  scopes text[] not null default '{}',
  project_id uuid,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now()
);

create table if not exists public.users (
  id uuid primary key default gen_random_uuid(),
  tenant_id uuid not null,
  organization_id uuid not null,
  email text not null,
  role text not null check (role in ('owner','admin','manager','staff','viewer')),
  status text not null default 'active',
  created_by uuid not null,
  ownership text not null,
  scopes text[] not null default '{}',
  project_id uuid,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique (tenant_id, email)
);

create table if not exists public.organization_members (
  id uuid primary key default gen_random_uuid(),
  tenant_id uuid not null,
  organization_id uuid not null,
  user_id uuid not null references public.users(id),
  role text not null,
  scopes text[] not null default '{}',
  created_by uuid not null,
  ownership text not null,
  project_id uuid,
  created_at timestamptz not null default now(),
  updated_at timestamptz not null default now(),
  unique (organization_id, user_id)
);

create table if not exists public.audit_logs (
  id uuid primary key default gen_random_uuid(),
  tenant_id uuid not null,
  organization_id uuid not null,
  user_id uuid not null,
  action text not null,
  entity text not null,
  entity_id uuid not null,
  before jsonb,
  after jsonb,
  created_at timestamptz not null default now()
);

alter table public.organizations enable row level security;
alter table public.organizations force row level security;
alter table public.users enable row level security;
alter table public.users force row level security;
alter table public.organization_members enable row level security;
alter table public.organization_members force row level security;
alter table public.audit_logs enable row level security;
alter table public.audit_logs force row level security;

create policy tenant_isolation on public.organizations
using (tenant_id = current_setting('app.tenant_id', true)::uuid and organization_id = current_setting('app.organization_id', true)::uuid)
with check (tenant_id = current_setting('app.tenant_id', true)::uuid and organization_id = current_setting('app.organization_id', true)::uuid);

create policy tenant_isolation on public.users
using (tenant_id = current_setting('app.tenant_id', true)::uuid and organization_id = current_setting('app.organization_id', true)::uuid)
with check (tenant_id = current_setting('app.tenant_id', true)::uuid and organization_id = current_setting('app.organization_id', true)::uuid);

create policy tenant_isolation on public.organization_members
using (tenant_id = current_setting('app.tenant_id', true)::uuid and organization_id = current_setting('app.organization_id', true)::uuid)
with check (tenant_id = current_setting('app.tenant_id', true)::uuid and organization_id = current_setting('app.organization_id', true)::uuid);

create policy audit_select on public.audit_logs for select
using (tenant_id = current_setting('app.tenant_id', true)::uuid and organization_id = current_setting('app.organization_id', true)::uuid);

create policy audit_insert on public.audit_logs for insert
with check (tenant_id = current_setting('app.tenant_id', true)::uuid and organization_id = current_setting('app.organization_id', true)::uuid);
