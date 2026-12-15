-- v312: 클라우드 저장 (기기 옮기기 코드). 코드 10자리 = 그 저장 자료의 열쇠.
-- 표는 정책 없이 RLS만 켜서 직접 접근은 막고, 아래 두 함수로만 읽고 씀.
create table if not exists public.punch_tower_saves(
  code text primary key check (code ~ '^[A-HJ-NP-Z2-9]{10}$'),
  data jsonb not null,
  updated_at timestamptz not null default now(),
  created_at timestamptz not null default now()
);
alter table public.punch_tower_saves enable row level security;
revoke all on public.punch_tower_saves from anon, authenticated;

create or replace function public.punch_tower_cloud_put(p_code text, p_data jsonb)
returns timestamptz language plpgsql security definer set search_path = public as $$
declare t timestamptz := now();
begin
  if p_code is null or p_code !~ '^[A-HJ-NP-Z2-9]{10}$' then raise exception 'bad code'; end if;
  if p_data is null or jsonb_typeof(p_data) <> 'object' or pg_column_size(p_data) > 200000 then raise exception 'bad data'; end if;
  insert into punch_tower_saves(code,data,updated_at) values(p_code,p_data,t)
  on conflict (code) do update set data = excluded.data, updated_at = t;
  return t;
end $$;

create or replace function public.punch_tower_cloud_get(p_code text)
returns jsonb language sql stable security definer set search_path = public as $$
  select jsonb_build_object('data',data,'at',updated_at) from punch_tower_saves
  where p_code ~ '^[A-HJ-NP-Z2-9]{10}$' and code = p_code;
$$;

revoke all on function public.punch_tower_cloud_put(text,jsonb) from public;
revoke all on function public.punch_tower_cloud_get(text) from public;
grant execute on function public.punch_tower_cloud_put(text,jsonb) to anon, authenticated;
grant execute on function public.punch_tower_cloud_get(text) to anon, authenticated;
