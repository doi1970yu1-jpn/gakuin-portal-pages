-- 学院ポータル 試作：Supabase の台帳を作る SQL
-- Supabase の画面の左の「SQL Editor」に全部貼って「Run」を押す。1回だけでよい（2回押しても壊れない）。
--
-- 試作なので、ページを開いた人は誰でも読み書きできる（ログインは何を入れても入れるため）。
-- 架空のデータだけを入れること。本物の学生・保護者・教職員の情報は入れない。
-- 本番では、本当のログインと、立場ごとに見られる範囲の制限（RLS）を作り直す。

create table if not exists public.docs (
  col        text        not null,               -- 台帳の名前（students, attendance など）
  id         text        not null,               -- 台帳の中の1件の番号
  ord        bigint      not null default 0,     -- 並び順
  data       jsonb       not null,               -- 1件の中身
  updated_at timestamptz not null default now(),
  primary key (col, id),
  constraint docs_size check (octet_length(data::text) < 200000)
);

alter table public.docs enable row level security;

grant select, insert, update, delete on public.docs to anon;

drop policy if exists "shisaku_read"   on public.docs;
drop policy if exists "shisaku_insert" on public.docs;
drop policy if exists "shisaku_update" on public.docs;
drop policy if exists "shisaku_delete" on public.docs;

create policy "shisaku_read"   on public.docs for select to anon using (true);
create policy "shisaku_insert" on public.docs for insert to anon with check (true);
create policy "shisaku_update" on public.docs for update to anon using (true) with check (true);
create policy "shisaku_delete" on public.docs for delete to anon using (true);
