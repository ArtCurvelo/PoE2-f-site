-- Estudo PoE2: tabelas das contas e dos pedidos de build.
-- Cole tudo no Supabase em SQL Editor → New query → Run. Pode rodar de novo sem problema.

-- 1) Progresso de cada conta (uma linha por pessoa)
create table if not exists public.progress (
  user_id    uuid primary key references auth.users (id) on delete cascade,
  data       jsonb not null default '{}'::jsonb,
  updated_at timestamptz not null default now()
);
alter table public.progress enable row level security;

drop policy if exists "ler o proprio progresso" on public.progress;
create policy "ler o proprio progresso" on public.progress
  for select to authenticated using ((select auth.uid()) = user_id);

drop policy if exists "criar o proprio progresso" on public.progress;
create policy "criar o proprio progresso" on public.progress
  for insert to authenticated with check ((select auth.uid()) = user_id);

drop policy if exists "atualizar o proprio progresso" on public.progress;
create policy "atualizar o proprio progresso" on public.progress
  for update to authenticated using ((select auth.uid()) = user_id) with check ((select auth.uid()) = user_id);

grant select, insert, update on public.progress to authenticated;

-- 2) Pedidos de build (qualquer visitante envia; só você lê, pelo painel do Supabase)
create table if not exists public.build_requests (
  id         uuid primary key default gen_random_uuid(),
  created_at timestamptz not null default now(),
  link       text not null check (char_length(link) <= 500 and link ~* '^https?://'),
  class      text check (char_length(class) <= 40),
  level      int  check (level between 1 and 100),
  difficulty text check (char_length(difficulty) <= 600),
  contact    text check (char_length(contact) <= 80),
  user_id    uuid default auth.uid() references auth.users (id) on delete set null,
  status     text not null default 'novo'
);
alter table public.build_requests enable row level security;

drop policy if exists "enviar pedido" on public.build_requests;
create policy "enviar pedido" on public.build_requests
  for insert to anon, authenticated
  with check (status = 'novo' and (user_id is null or user_id = (select auth.uid())));

grant insert on public.build_requests to anon, authenticated;
-- Sem política de leitura: os pedidos só aparecem para você no painel (Table Editor).
