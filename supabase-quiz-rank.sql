-- 国試クイズ「今月のランキング」の台帳を作る SQL（土居先生の確認のあとで実行する）
-- Supabase の画面の左の「SQL Editor」に全部貼って「Run」を押す。1回だけでよい（2回押しても壊れない）。
--
-- 決まり：
--   ・だれでもできるのは「記録を足す」と「見る」だけ。書きかえ・削除は、ページからはできない。
--     （学院ポータルの台帳 docs とは別の台帳。docs の設定は変えない）
--   ・1回の挑戦で1行。順位は、ページの側で「その月のいちばん良い記録」にまとめて出す。
--   ・本人のしるし（owner）は、スマホの中の合言葉（secret）から、この台帳の側で作る。
--     合言葉そのものは残さないので、ほかの人がその人になりすまして記録を足すことはできない。
--   ・月（ym）と時刻は、台帳の側で日本時間から決める（スマホの時計を変えても、前の月には入らない）。
--   ・まちがった名前などを消すときは、先生が Supabase の画面（Table Editor）から消す。
--
-- できないこと（試作の限り）：点数の採点はスマホの中でしているので、くわしい人が台帳に
-- 直接「ありえない良い点」を足すことは防げない。本番で必要なら、採点を台帳の側に移す。

create extension if not exists pgcrypto with schema extensions;

create table if not exists public.quiz_rank (
  id         bigint generated always as identity primary key,
  ym         text        not null,                 -- 何年何月の記録か（例 2026-12）。台帳の側で入れる
  owner      text        not null,                 -- 本人のしるし（合言葉から作る）。台帳の側で入れる
  secret     text,                                 -- 合言葉。受け取ったらすぐ消す（いつも空）
  nick       text        not null check (char_length(nick) between 1 and 10),
  no         int         not null check (no between 1 and 99),
  grade      text        not null check (grade in ('1年','2年','3年')),
  c          int         not null,                          -- 正解数（0〜問題数。下の quiz_rank_c_check）
  t          int         not null default 25 check (t in (25, 30, 50)), -- 問題数（2026-12から25問。前の50問の記録も残す）
  ms         int         not null check (ms between 0 and 750000), -- 回答にかかった時間の合計（ミリ秒。50問×15秒まで）
  created_at timestamptz not null default now()
);
create index if not exists quiz_rank_ym on public.quiz_rank (ym, created_at);

-- 2026-12-18 ランキングを25問にする（30問も許す）。すでに台帳がある場合は、この5行で決まりを変える（何度流しても同じ結果）
alter table public.quiz_rank drop constraint if exists quiz_rank_t_check;
alter table public.quiz_rank add  constraint quiz_rank_t_check check (t in (25, 30, 50));
alter table public.quiz_rank alter column t set default 25;
alter table public.quiz_rank drop constraint if exists quiz_rank_c_check;
alter table public.quiz_rank add  constraint quiz_rank_c_check check (c between 0 and t);

-- 足すときに、合言葉から本人のしるしを作り、合言葉を消し、月と時刻を台帳の側で決める
create or replace function public.quiz_rank_before_insert() returns trigger
language plpgsql security definer set search_path = '' as $$
begin
  if new.secret is null or char_length(new.secret) < 32 then
    raise exception 'quiz_rank: secret required';
  end if;
  new.owner      := encode(extensions.digest(new.secret, 'sha256'), 'hex');
  new.secret     := null;
  new.ym         := to_char(now() at time zone 'Asia/Tokyo', 'YYYY-MM');
  new.created_at := now();
  return new;
end $$;

drop trigger if exists quiz_rank_before_insert on public.quiz_rank;
create trigger quiz_rank_before_insert before insert on public.quiz_rank
  for each row execute function public.quiz_rank_before_insert();

alter table public.quiz_rank enable row level security;

-- ページ（anon）に許すのは、決まった列を「見る」「足す」だけ。書きかえ・削除の権利は渡さない
revoke all on public.quiz_rank from anon, authenticated;
grant select (id, ym, owner, nick, no, grade, c, t, ms, created_at) on public.quiz_rank to anon;
grant insert (secret, nick, no, grade, c, t, ms) on public.quiz_rank to anon;

drop policy if exists "quiz_rank_read" on public.quiz_rank;
drop policy if exists "quiz_rank_add"  on public.quiz_rank;
create policy "quiz_rank_read" on public.quiz_rank for select to anon using (true);
create policy "quiz_rank_add"  on public.quiz_rank for insert to anon with check (true);
