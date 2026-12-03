-- v190 (applied): ranking per difficulty. Read-only; existing tables untouched.
create or replace function public.punch_tower_board_diff(p_player text, p_diff text, p_limit integer default 20)
returns json language sql stable security definer set search_path to 'public' as $$
  with best as (
    select distinct on (player_id) player_id, run_key, name, diff, floor, bonus, secs, score, created_at
    from punch_tower_scores where not hidden and diff = p_diff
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
revoke execute on function public.punch_tower_board_diff(text,text,integer) from public;
grant execute on function public.punch_tower_board_diff(text,text,integer) to anon, authenticated;
