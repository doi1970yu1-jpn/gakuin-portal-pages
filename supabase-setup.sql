-- 学院ポータル 試作：Supabase の台帳を作る SQL（見られる範囲を制限した版）
-- Supabase の画面の左の「SQL Editor」に全部貼って「Run」を押す。何回押しても壊れない。
-- 前の版（誰でも読み書き・削除できた版）から、この版に作りかえることもできる（中のデータは消えない）。
--
-- ■ この版で決めたこと（くわしくは README の「Supabase の台帳」）
--   ・ページに入れてよいのは、公開用の anon の鍵だけ。secret（service_role）の鍵は、どこにも入れない。
--   ・外の人（受験生・保護者・一般。ログインしていない人）は、表を直接は読めない・書けない・消せない。
--     下の「受け付け係の関数」だけを使える（見学・資料請求を送る、見学の状況を見る、HPのお知らせを読む）。
--   ・出願者・同窓生は、Supabase Auth（メールとパスワード）で自分で登録し、自分の1件だけを読める。
--     書くときは関数を通す（学院が付ける欄＝書類・検定料・合否・学院からのひとこと、は書けない）。
--   ・学院ポータルを使う人（専任・事務・教員・学生・保護者）は、先生が Supabase の画面でアカウントを作り、
--     下の表 members に立場を書く（自分では立場を変えられない）。
--   ・出願・見学・問い合わせ・同窓生・HPのお知らせを見られるのは、専任・事務（role='admin'）と、
--     nyushi=true にした人（学年主任・学院長・副学院長などを予定）だけ。
--   ・ページからは、どの台帳も消せない（消すのは Supabase の画面から）。
--   ・学生・保護者を1人ずつ分ける（ほかの学生の記録を見せない）のは次の段階。今は、ポータルに入れる人は
--     ポータルの台帳をすべて読み書きできる。本物の学生・保護者の記録は、次の段階まで入れない。
--
-- ■ 人をポータルに足すとき（先生が行う）
--   1. Supabase の画面の「Authentication」→「Users」→「Add user」で、メールとパスワードを入れて作る。
--   2. この SQL Editor で、次のように1行足す（メールと名前・立場を書きかえる）。
--      insert into public.members (user_id, role, name, info, nyushi)
--      select id, 'admin', '専任教員・事務', '{"uid":"A01"}', true from auth.users where email = 'staff@example.com'
--      on conflict (user_id) do update set role = excluded.role, name = excluded.name, info = excluded.info, nyushi = excluded.nyushi;
--      立場（role）：admin＝専任・事務、teacher＝教員、student＝学生、parent＝保護者
--      info の例：教員 {"uid":"T01","teacherId":"T01"}　学生 {"uid":"S004","studentId":"S004","grade":2}
--               保護者 {"uid":"G-S004","studentId":"S004","childName":"井上 結衣","grade":2}

-- ===== 台帳の表（前の版と同じ。持ち主の列 owner を足した）=====
create table if not exists public.docs (
  col        text        not null,               -- 台帳の名前（students, attendance など）
  id         text        not null,               -- 台帳の中の1件の番号
  ord        bigint      not null default 0,     -- 並び順
  data       jsonb       not null,               -- 1件の中身
  updated_at timestamptz not null default now(),
  primary key (col, id),
  constraint docs_size check (octet_length(data::text) < 200000)
);
alter table public.docs add column if not exists owner uuid default auth.uid();  -- 出願者・同窓生の自分の1件
create index if not exists docs_owner on public.docs (col, owner);
alter table public.docs enable row level security;

-- ===== ポータルを使う人と立場 =====
create table if not exists public.members (
  user_id    uuid primary key references auth.users (id) on delete cascade,
  role       text not null check (role in ('admin', 'teacher', 'student', 'parent')),
  name       text not null default '',
  info       jsonb not null default '{}',             -- 画面で使う番号（uid・studentId・teacherId など）
  nyushi     boolean not null default false,          -- 出願・見学・問い合わせ・同窓生を見られる
  created_at timestamptz not null default now()
);
alter table public.members enable row level security;

-- ===== だれが何をできるか =====
-- 前の版の「誰でも読み書き・削除」をやめる
drop policy if exists "shisaku_read"   on public.docs;
drop policy if exists "shisaku_insert" on public.docs;
drop policy if exists "shisaku_update" on public.docs;
drop policy if exists "shisaku_delete" on public.docs;
revoke all on public.docs    from anon, authenticated;
revoke all on public.members from anon, authenticated;
grant select, insert, update on public.docs to authenticated;   -- delete は渡さない（ページからは消せない）
grant select on public.members to authenticated;

-- 立場を調べる小さな関数（表 members を、立場の確認のためだけに読む）
create or replace function public.gk_role() returns text
language sql stable security definer set search_path = public as $$
  select role from public.members where user_id = auth.uid()
$$;
create or replace function public.gk_office() returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.members where user_id = auth.uid() and (role = 'admin' or nyushi))
$$;
-- 外から届く台帳（専任・事務などだけが見られる）
create or replace function public.gk_soto(c text) returns boolean
language sql immutable set search_path = public as $$
  select c in ('shutsugan_apps', 'kengaku_reqs', 'hp_contacts', 'dosokai_members', 'hp_news')
$$;
-- 読めるか
create or replace function public.gk_can_read(c text, d jsonb, o uuid) returns boolean
language sql stable set search_path = public as $$
  select case
    when public.gk_soto(c) then public.gk_office() or (c in ('shutsugan_apps', 'dosokai_members') and o = auth.uid())
    when c = 'mailLog' then public.gk_office()
      or (public.gk_role() is not null and coalesce(d->>'kind', '') not in ('shutsugan', 'kengaku', 'contact'))
    else public.gk_role() is not null
  end
$$;
-- 書けるか（出願者・同窓生は、ここでは書けない。下の関数を通す）
create or replace function public.gk_can_write(c text) returns boolean
language sql stable set search_path = public as $$
  select case when public.gk_soto(c) then public.gk_office() else public.gk_role() is not null end
$$;
revoke execute on function public.gk_role(), public.gk_office(), public.gk_soto(text),
  public.gk_can_read(text, jsonb, uuid), public.gk_can_write(text) from public, anon;
grant execute on function public.gk_role(), public.gk_office(), public.gk_soto(text),
  public.gk_can_read(text, jsonb, uuid), public.gk_can_write(text) to authenticated;

drop policy if exists "gk_read"   on public.docs;
drop policy if exists "gk_insert" on public.docs;
drop policy if exists "gk_update" on public.docs;
create policy "gk_read"   on public.docs for select to authenticated using (public.gk_can_read(col, data, owner));
create policy "gk_insert" on public.docs for insert to authenticated with check (public.gk_can_write(col));
create policy "gk_update" on public.docs for update to authenticated
  using (public.gk_can_read(col, data, owner) and public.gk_can_write(col)) with check (public.gk_can_write(col));

drop policy if exists "gk_members_self" on public.members;
create policy "gk_members_self" on public.members for select to authenticated using (user_id = auth.uid());

-- ===== 受け付け係の関数（表を直接さわらせず、決まったことだけをする）=====
-- 今日の日付・時刻（日本時間）
create or replace function public.gk_today() returns text language sql stable set search_path = public as $$
  select to_char(now() at time zone 'Asia/Tokyo', 'YYYY-MM-DD') $$;
create or replace function public.gk_ms() returns bigint language sql stable set search_path = public as $$
  select (extract(epoch from clock_timestamp()) * 1000)::bigint $$;
-- 決まった項目だけを、長さを切って取り出す
create or replace function public.gk_pick(d jsonb, keys text[], maxlen int default 2000) returns jsonb
language sql immutable set search_path = public as $$
  select coalesce(jsonb_object_agg(k, left(d->>k, maxlen)), '{}'::jsonb)
  from unnest(keys) k where nullif(btrim(coalesce(d->>k, '')), '') is not null
$$;
-- 専任・事務に、通知の記録を残す（ポータルの「メール通知」で種類を選んだ人へ。試作のため実際のメールは送らない）
create or replace function public.gk_notify(subject text, kind text) returns void
language plpgsql security definer set search_path = public as $$
declare r record; mid text;
begin
  for r in select data from public.docs where col = 'mailSettings'
      and coalesce(data->>'email', '') <> '' and coalesce(data->'kinds', '[]'::jsonb) ? kind loop
    mid := 'm' || substr(md5(random()::text || clock_timestamp()::text), 1, 10);
    insert into public.docs (col, id, ord, data, owner) values ('mailLog', mid, public.gk_ms(),
      jsonb_build_object('id', mid, 'to', r.data->>'email', 'who', '専任教員・事務', 'subject', subject, 'kind', kind,
        'when', to_char(now() at time zone 'Asia/Tokyo', 'FMMM/FMDD HH24:MI'), 'at', now()), null);
  end loop;
end $$;
-- 次の番号（K101・Q101 など）。同時に送られても重ならないよう、順番待ちをする
create or replace function public.gk_next(c text, start int) returns int
language plpgsql security definer set search_path = public as $$
begin
  perform pg_advisory_xact_lock(hashtext('gk_next_' || c));
  return coalesce((select max(nullif(regexp_replace(id, '\D', '', 'g'), '')::int) from public.docs where col = c), start) + 1;
end $$;

-- 学院見学の申し込み（/shutsugan/#kengaku）。受付番号を返す
create or replace function public.kengaku_submit(d jsonb) returns text
language plpgsql security definer set search_path = public as $$
declare v jsonb; kid text;
begin
  v := public.gk_pick(d, array['name','kana','who','school','tel','mail','d1','t1','d2','t2','n','q']);
  if v->>'name' is null or v->>'tel' is null or v->>'d1' is null then
    raise exception 'お名前・電話番号・第1希望の日を入れてください';
  end if;
  kid := 'K' || public.gk_next('kengaku_reqs', 100);
  v := v || jsonb_build_object('id', kid, 'ord', public.gk_ms(), 'date', public.gk_today(), 'status', '受付', 'check', '未確認');
  insert into public.docs (col, id, ord, data, owner) values ('kengaku_reqs', kid, (v->>'ord')::bigint, v, null);
  perform public.gk_notify(format('見学の申し込みが届きました（%s・%s・第1希望 %s %s）', kid, v->>'name', v->>'d1',
    regexp_replace(coalesce(v->>'t1', ''), '（.*', '')), 'kengaku');
  return kid;
end $$;

-- 見学の申し込みの状況（受付番号と電話番号が合ったときだけ、見せてよい項目を返す）
create or replace function public.kengaku_check(no text, tel text) returns jsonb
language sql stable security definer set search_path = public as $$
  select public.gk_pick(data, array['id','name','n','status','fixed','d1','t1','d2','t2','msg'])
  from public.docs where col = 'kengaku_reqs' and id = upper(btrim(no))
    and regexp_replace(coalesce(data->>'tel', ''), '\D', '', 'g') = regexp_replace(coalesce(tel, ''), '\D', '', 'g')
    and regexp_replace(coalesce(tel, ''), '\D', '', 'g') <> ''
$$;

-- 資料請求・お問い合わせ（/hp/contact.html）。受付番号を返す
create or replace function public.contact_submit(d jsonb) returns text
language plpgsql security definer set search_path = public as $$
declare v jsonb; qid text;
begin
  v := public.gk_pick(d, array['kind','name','who','mail','tel','zip','addr','body']);
  if v->>'name' is null or (v->>'mail' is null and v->>'tel' is null) then
    raise exception 'お名前と、メールアドレスか電話番号のどちらかを入れてください';
  end if;
  qid := 'Q' || public.gk_next('hp_contacts', 100);
  v := v || jsonb_build_object('id', qid, 'ord', public.gk_ms(), 'date', public.gk_today(), 'status', '受付', 'check', '未確認');
  insert into public.docs (col, id, ord, data, owner) values ('hp_contacts', qid, (v->>'ord')::bigint, v, null);
  perform public.gk_notify(format('ホームページから%sが届きました（%s・%s）', coalesce(v->>'kind', 'お問い合わせ'), qid, v->>'name'), 'contact');
  return qid;
end $$;

-- HPのお知らせ（載せているものだけと、台帳の件数）
create or replace function public.hp_news_list() returns jsonb
language sql stable security definer set search_path = public as $$
  select jsonb_build_object('n', count(*),
    'items', coalesce(jsonb_agg(data) filter (where not coalesce((data->>'hidden')::boolean, false)), '[]'::jsonb))
  from public.docs where col = 'hp_news'
$$;

-- WEB出願の保存・出願（ログインした出願者だけ。自分の1件だけ）
--   p の中で使うのは f（入力した中身）と step（いまの手順）だけ。submit=true で出願する
create or replace function public.shutsugan_save(p jsonb, submit boolean default false) returns jsonb
language plpgsql security definer set search_path = public as $$
declare uid uuid := auth.uid(); cur jsonb; v jsonb; first boolean; no int;
begin
  if uid is null then raise exception 'ログインしてください'; end if;
  if jsonb_typeof(coalesce(p->'f', '{}'::jsonb)) <> 'object' then raise exception '入力の形がちがいます'; end if;
  select data into cur from public.docs where col = 'shutsugan_apps' and id = uid::text;
  if cur is null then
    cur := jsonb_build_object('id', uid::text, 'ord', public.gk_ms(), 'status', '入力中', 'step', 1, 'f', '{}'::jsonb);
  end if;
  v := cur || jsonb_build_object('f', coalesce(p->'f', cur->'f'), 'mail', auth.jwt()->>'email', 'updated', public.gk_today());
  if jsonb_typeof(p->'step') = 'number' then v := v || jsonb_build_object('step', least(5, greatest(1, (p->>'step')::int))); end if;
  if submit then
    if nullif(btrim(coalesce(v->'f'->>'name', '')), '') is null then raise exception '氏名が入っていません'; end if;
    first := coalesce(cur->>'status', '入力中') = '入力中';
    if first then
      perform pg_advisory_xact_lock(hashtext('gk_next_shutsugan'));
      select coalesce(max(nullif(regexp_replace(data->>'no', '\D', '', 'g'), '')::int), 1000) + 1 into no
        from public.docs where col = 'shutsugan_apps';
      v := v || jsonb_build_object('no', no::text, 'date', public.gk_today());
    end if;
    v := v || jsonb_build_object('status', '受付済み', 'check', '未確認', 'changed', not first);
  end if;
  insert into public.docs (col, id, ord, data, owner) values ('shutsugan_apps', uid::text, (v->>'ord')::bigint, v, uid)
    on conflict (col, id) do update set data = excluded.data, owner = excluded.owner, updated_at = now();
  if submit then
    perform public.gk_notify(format('%s（%s・受験番号 %s・%s）', case when first then 'WEB出願が届きました' else 'WEB出願の内容が直されました' end,
      v->'f'->>'kubun', v->>'no', v->'f'->>'name'), 'shutsugan');
  end if;
  return v;
end $$;

-- 同窓生の保存（ログインした同窓生だけ。自分の1件だけ）
create or replace function public.dosokai_save(p jsonb) returns jsonb
language plpgsql security definer set search_path = public as $$
declare uid uuid := auth.uid(); cur jsonb; v jsonb;
begin
  if uid is null then raise exception 'ログインしてください'; end if;
  select data into cur from public.docs where col = 'dosokai_members' and id = uid::text;
  v := coalesce(cur, jsonb_build_object('ord', public.gk_ms()))
    || coalesce((select jsonb_object_agg(key, value) from jsonb_each(p)
                 where key in ('att','fav','certs','profile','survey','support','profileDate')), '{}'::jsonb)
    || jsonb_build_object('id', uid::text, 'mail', auth.jwt()->>'email', 'updated', public.gk_today());
  insert into public.docs (col, id, ord, data, owner) values ('dosokai_members', uid::text, (v->>'ord')::bigint, v, uid)
    on conflict (col, id) do update set data = excluded.data, owner = excluded.owner, updated_at = now();
  return v;
end $$;

-- 同窓生の行事の出席人数と、調査の回答数（数だけ。だれかは返さない）
create or replace function public.dosokai_counts() returns jsonb
language sql stable security definer set search_path = public as $$
  select case when auth.uid() is null then null else jsonb_build_object(
    'att', (select coalesce(jsonb_object_agg(k, n), '{}'::jsonb) from (
              select e.key k, count(*) n from public.docs, jsonb_each_text(case when jsonb_typeof(data->'att') = 'object' then data->'att' else '{}'::jsonb end) e
              where col = 'dosokai_members' and e.value = '出席' group by e.key) x),
    'survey', (select count(*) from public.docs where col = 'dosokai_members' and coalesce(data->'survey'->>'date', '') <> '')) end
$$;

-- 関数を使える人を決める（Supabase は、はじめは誰でも使えるようにしているので、いったん全部止める）
revoke execute on function public.gk_today(), public.gk_ms(), public.gk_pick(jsonb, text[], int),
  public.gk_notify(text, text), public.gk_next(text, int), public.kengaku_submit(jsonb), public.kengaku_check(text, text),
  public.contact_submit(jsonb), public.hp_news_list(), public.shutsugan_save(jsonb, boolean),
  public.dosokai_save(jsonb), public.dosokai_counts() from public, anon, authenticated;
grant execute on function public.kengaku_submit(jsonb), public.kengaku_check(text, text),
  public.contact_submit(jsonb), public.hp_news_list() to anon, authenticated;
grant execute on function public.shutsugan_save(jsonb, boolean), public.dosokai_save(jsonb), public.dosokai_counts() to authenticated;
