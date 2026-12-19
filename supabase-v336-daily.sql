-- 적용됨: 2026-12-19 (v337, 마이그레이션 punch_tower_v336_daily). 시험 기록으로 날짜 붙는 것·지난 날짜 거절(bad_day) 확인 후 삭제.
-- v336 오늘의 도전: 하루(한국 날짜)마다 모두 같은 탑, 난이도 어려움 고정, 날짜별 랭킹.
-- 기존 표에 day 칸만 추가 (일반 판은 null). 기존 함수(punch_tower_submit 등)는 그대로 두고 트리거로 day를 붙임.
begin;
alter table public.punch_tower_runs   add column if not exists day date;
alter table public.punch_tower_scores add column if not exists day date;
create index if not exists punch_tower_scores_day_idx on public.punch_tower_scores (day, score desc, secs) where (day is not null and not hidden);

-- 오늘의 도전 판 시작: 오늘(한국 날짜)만 허용
create or replace function public.punch_tower_start_day(p_player text, p_day date)
 returns uuid language plpgsql security definer set search_path to 'public'
as $function$
declare v_id uuid;
begin
  if p_player is null or p_player !~ '^[A-Za-z0-9_-]{8,40}$' then raise exception 'bad_player'; end if;
  if p_day is null or p_day <> (now() at time zone 'Asia/Seoul')::date then raise exception 'bad_day'; end if;
  if (select count(*) from punch_tower_runs where player_id = p_player and started_at > now() - interval '1 minute') >= 30 then
    raise exception 'slow_down';
  end if;
  delete from punch_tower_runs where started_at < now() - interval '1 day';
  insert into punch_tower_runs (player_id, diff, day) values (p_player, 'hard', p_day) returning id into v_id;
  return v_id;
end $function$;
revoke execute on function public.punch_tower_start_day(text,date) from public;
grant execute on function public.punch_tower_start_day(text,date) to anon, authenticated;

-- 판 토큰을 쓰는 순간과 기록이 들어가는 순간은 같은 트랜잭션(now()가 같음): 어느 쪽이 먼저든 day를 기록에 붙임
create or replace function public.punch_tower_score_day() returns trigger language plpgsql security definer set search_path to 'public' as $$
begin
  if new.day is null then
    select r.day into new.day from punch_tower_runs r
     where r.player_id = new.player_id and r.day is not null and r.used_at = now() limit 1;
  end if;
  return new;
end $$;
drop trigger if exists punch_tower_score_day on public.punch_tower_scores;
create trigger punch_tower_score_day before insert on public.punch_tower_scores for each row execute function public.punch_tower_score_day();

create or replace function public.punch_tower_run_day() returns trigger language plpgsql security definer set search_path to 'public' as $$
begin
  if new.day is not null and new.used_at is not null and old.used_at is null then
    update punch_tower_scores set day = new.day where player_id = new.player_id and day is null and created_at = now();
  end if;
  return new;
end $$;
drop trigger if exists punch_tower_run_day on public.punch_tower_runs;
create trigger punch_tower_run_day after update of used_at on public.punch_tower_runs for each row execute function public.punch_tower_run_day();

-- 날짜별 랭킹 (사람마다 그날 최고 기록 1개)
create or replace function public.punch_tower_board_day(p_player text, p_day date, p_limit integer default 20)
returns json language sql stable security definer set search_path to 'public' as $$
  with best as (
    select distinct on (player_id) player_id, run_key, name, diff, floor, bonus, secs, score, created_at
    from punch_tower_scores where not hidden and day = p_day
    order by player_id, score desc, secs asc, created_at asc
  ), ranked as (
    select *, row_number() over (order by score desc, secs asc, created_at asc) as rk from best
  )
  select json_build_object(
    'top', coalesce((select json_agg(t order by t.rk) from
             (select rk, player_id, run_key, name, diff, floor, bonus, secs from ranked where rk <= least(greatest(coalesce(p_limit, 20), 1), 50)) t), '[]'::json),
    'me',  (select row_to_json(m) from (select rk, player_id, run_key, name, diff, floor, bonus, secs from ranked where player_id = p_player) m)
  );
$$;
revoke execute on function public.punch_tower_board_day(text,date,integer) from public;
grant execute on function public.punch_tower_board_day(text,date,integer) to anon, authenticated;
commit;
