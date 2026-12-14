-- =====================================================================
-- Đăng nhập tên + mã PIN + trang Admin – DÙNG CHUNG 1 project Supabase cho nhiều lớp
-- Mỗi học sinh có nhãn "site": 'e11' = web lớp 11 (k112627), 'e10' = web lớp 10 (english10).
-- Học sinh web nào chỉ đăng nhập được web đó; trang Admin mỗi web chỉ thấy học sinh của web đó.
--
-- Chạy TOÀN BỘ file này trong Supabase: SQL Editor → New query → Run
-- Chạy lại nhiều lần cũng không sao: không mất dữ liệu. Học sinh đã có từ trước được giữ là lớp 11 ('e11').
-- =====================================================================

create extension if not exists pgcrypto with schema extensions;
create extension if not exists unaccent with schema extensions;

-- Bỏ các hàm của bản trước (cách gọi cũ) để không bị trùng tên
drop function if exists public.student_login(text);
drop function if exists public.student_login(text, text);
drop function if exists public.student_get(text);
drop function if exists public.student_save(text, jsonb, bigint);
drop function if exists public.admin_overview();
drop function if exists public.admin_add_students(jsonb);
drop function if exists public.admin_update_student(uuid, text, text);
drop function if exists public._unique_username(text, uuid);
drop function if exists public._sid(text);

-- ---------- Bảng ----------
create table if not exists public.students (
  id         uuid primary key default gen_random_uuid(),
  name       text not null,
  class      text not null default '',
  pin        text not null unique check (pin ~ '^[0-9]{6}$'),
  active     boolean not null default true,
  created_at timestamptz not null default now()
);
alter table public.students add column if not exists username text;
alter table public.students add column if not exists site text not null default 'e11';

create table if not exists public.progress (
  student_id uuid primary key references public.students(id) on delete cascade,
  state      jsonb  not null default '{}'::jsonb,
  xp         integer not null default 0,
  client_ts  bigint  not null default 0,
  updated_at timestamptz not null default now()
);

create table if not exists public.sessions (
  token_hash text primary key,
  student_id uuid not null references public.students(id) on delete cascade,
  created_at timestamptz not null default now()
);

create table if not exists public.login_fails (
  ip text not null,
  at timestamptz not null default now()
);
create index if not exists login_fails_ip_at on public.login_fails (ip, at);
alter table public.login_fails add column if not exists username text;
create index if not exists login_fails_user_at on public.login_fails (username, at);

create table if not exists public.admins (
  user_id uuid primary key references auth.users(id) on delete cascade,
  email   text
);

-- ---------- Bảo mật: khoá mọi bảng, chỉ mở qua hàm bên dưới ----------
alter table public.students    enable row level security;
alter table public.progress    enable row level security;
alter table public.sessions    enable row level security;
alter table public.login_fails enable row level security;
alter table public.admins      enable row level security;

revoke all on public.students, public.progress, public.sessions, public.login_fails, public.admins from anon, authenticated;
grant select on public.admins to authenticated;

drop policy if exists "admin reads own row" on public.admins;
create policy "admin reads own row" on public.admins
  for select to authenticated using (user_id = auth.uid());

create or replace function public.is_admin() returns boolean
language sql stable security definer set search_path = public as $$
  select exists (select 1 from public.admins where user_id = auth.uid());
$$;

-- ---------- Hàm nội bộ ----------
create or replace function public._hash(t text) returns text
language sql immutable set search_path = public, extensions as $$
  select encode(extensions.digest(t, 'sha256'), 'hex');
$$;

create or replace function public._site(p_site text) returns text
language sql immutable as $$
  select coalesce(nullif(lower(trim(p_site)), ''), 'e11');
$$;

-- Phiên đăng nhập còn hiệu lực VÀ đúng web
create or replace function public._sid(p_token text, p_site text) returns uuid
language sql stable security definer set search_path = public as $$
  select s.student_id from public.sessions s
  join public.students st on st.id = s.student_id and st.active and st.site = public._site(p_site)
  where s.token_hash = public._hash(coalesce(p_token, ''));
$$;

create or replace function public._new_pin() returns text
language plpgsql volatile set search_path = public, extensions as $$
declare v text;
begin
  loop
    v := lpad(((('x' || encode(extensions.gen_random_bytes(4), 'hex'))::bit(32)::bigint) % 1000000)::text, 6, '0');
    exit when not exists (select 1 from public.students where pin = v);
  end loop;
  return v;
end $$;

-- "Nguyễn Văn An" → "nguyenvanan"
create or replace function public._slug(t text) returns text
language sql stable set search_path = public, extensions as $$
  select left(regexp_replace(lower(extensions.unaccent(translate(coalesce(t, ''), 'đĐ', 'dD'))), '[^a-z0-9._]', '', 'g'), 30);
$$;

-- Tên đăng nhập không trùng TRONG CÙNG MỘT WEB (lớp 10 và lớp 11 có thể trùng nhau)
create or replace function public._unique_username(p_base text, p_except uuid, p_site text) returns text
language plpgsql volatile set search_path = public as $$
declare b text := coalesce(nullif(public._slug(p_base), ''), 'hocsinh'); v text := b; n integer := 1;
begin
  while exists (select 1 from public.students
                 where site = public._site(p_site) and username = v and id is distinct from p_except) loop
    n := n + 1; v := b || n;
  end loop;
  return v;
end $$;

-- Học sinh chưa có tên đăng nhập: tự tạo từ họ tên
do $$
declare r record;
begin
  for r in select id, name, site from public.students where username is null or username = '' order by created_at loop
    update public.students set username = public._unique_username(r.name, r.id, r.site) where id = r.id;
  end loop;
end $$;
drop index if exists public.students_username_key;
create unique index if not exists students_site_username_key on public.students (site, username);

create or replace function public._client_ip() returns text
language sql stable as $$
  select coalesce(
    nullif(current_setting('request.headers', true), '')::json ->> 'cf-connecting-ip',
    split_part(nullif(current_setting('request.headers', true), '')::json ->> 'x-forwarded-for', ',', 1),
    '?');
$$;

-- ---------- Hàm cho HỌC SINH (p_site: 'e10' hoặc 'e11'; bỏ trống = 'e11') ----------
create or replace function public.student_login(p_username text, p_pin text, p_site text default 'e11') returns json
language plpgsql volatile security definer set search_path = public, extensions as $$
declare v_ip text := public._client_ip(); v_site text := public._site(p_site); v_user text := public._slug(p_username);
        s public.students; p public.progress; tok text;
begin
  delete from public.login_fails where at < now() - interval '1 day';
  if (select count(*) from public.login_fails where ip = v_ip and at > now() - interval '10 minutes') >= 30
     or (select count(*) from public.login_fails where username = v_site || ':' || v_user and at > now() - interval '10 minutes') >= 10 then
    return json_build_object('ok', false, 'error', 'too_many');
  end if;
  select * into s from public.students
   where site = v_site and username = v_user and pin = trim(coalesce(p_pin, '')) and active;
  if not found then
    insert into public.login_fails(ip, username) values (v_ip, v_site || ':' || v_user);
    return json_build_object('ok', false, 'error', 'wrong');
  end if;
  tok := encode(extensions.gen_random_bytes(24), 'hex');
  insert into public.sessions(token_hash, student_id) values (public._hash(tok), s.id);
  select * into p from public.progress where student_id = s.id;
  return json_build_object('ok', true, 'token', tok, 'name', s.name, 'class', s.class, 'username', s.username,
                           'state', p.state, 'ts', coalesce(p.client_ts, 0));
end $$;

create or replace function public.student_get(p_token text, p_site text default 'e11') returns json
language plpgsql stable security definer set search_path = public as $$
declare sid uuid := public._sid(p_token, p_site); s public.students; p public.progress;
begin
  if sid is null then return json_build_object('ok', false); end if;
  select * into s from public.students where id = sid;
  select * into p from public.progress where student_id = sid;
  return json_build_object('ok', true, 'name', s.name, 'class', s.class,
                           'state', p.state, 'ts', coalesce(p.client_ts, 0));
end $$;

create or replace function public.student_save(p_token text, p_state jsonb, p_ts bigint, p_site text default 'e11') returns json
language plpgsql volatile security definer set search_path = public as $$
declare sid uuid := public._sid(p_token, p_site);
begin
  if sid is null then return json_build_object('ok', false); end if;
  if octet_length(p_state::text) > 300000 then return json_build_object('ok', false, 'error', 'too_big'); end if;
  insert into public.progress(student_id, state, xp, client_ts, updated_at)
  values (sid, p_state, coalesce((p_state ->> 'xp')::numeric, 0)::int, p_ts, now())
  on conflict (student_id) do update
    set state = excluded.state, xp = excluded.xp, client_ts = excluded.client_ts, updated_at = now()
    where public.progress.client_ts <= excluded.client_ts;
  return json_build_object('ok', true);
end $$;

create or replace function public.student_logout(p_token text) returns void
language sql volatile security definer set search_path = public as $$
  delete from public.sessions where token_hash = public._hash(coalesce(p_token, ''));
$$;

-- ---------- Hàm cho ADMIN (chỉ tài khoản có trong bảng admins; một admin dùng cho mọi web) ----------
create or replace function public.admin_overview(p_site text default 'e11')
returns table (id uuid, name text, class text, username text, pin text, active boolean, created_at timestamptz,
               xp integer, state jsonb, updated_at timestamptz)
language plpgsql stable security definer set search_path = public as $$
begin
  if not public.is_admin() then raise exception 'not_admin'; end if;
  return query
    select s.id, s.name, s.class, s.username, s.pin, s.active, s.created_at, coalesce(p.xp, 0), p.state, p.updated_at
    from public.students s left join public.progress p on p.student_id = s.id
    where s.site = public._site(p_site)
    order by s.class, s.name;
end $$;

create or replace function public.admin_add_students(p_rows jsonb, p_site text default 'e11') returns integer
language plpgsql volatile security definer set search_path = public as $$
declare r jsonb; n integer := 0; v_site text := public._site(p_site);
begin
  if not public.is_admin() then raise exception 'not_admin'; end if;
  for r in select * from jsonb_array_elements(p_rows) loop
    if length(trim(coalesce(r ->> 'name', ''))) > 0 then
      insert into public.students(name, class, username, pin, site)
      values (left(trim(r ->> 'name'), 80), left(trim(coalesce(r ->> 'class', '')), 20),
              public._unique_username(coalesce(nullif(trim(r ->> 'username'), ''), r ->> 'name'), null, v_site),
              public._new_pin(), v_site);
      n := n + 1;
    end if;
  end loop;
  return n;
end $$;

create or replace function public.admin_update_student(p_id uuid, p_name text, p_class text, p_username text) returns text
language plpgsql volatile security definer set search_path = public as $$
declare v text; v_site text;
begin
  if not public.is_admin() then raise exception 'not_admin'; end if;
  select site into v_site from public.students where id = p_id;
  v := public._unique_username(coalesce(nullif(trim(p_username), ''), p_name), p_id, v_site);
  update public.students
     set name = left(trim(p_name), 80), class = left(trim(coalesce(p_class, '')), 20), username = v
   where id = p_id;
  return v;
end $$;

create or replace function public.admin_reset_pin(p_id uuid) returns text
language plpgsql volatile security definer set search_path = public as $$
declare v text;
begin
  if not public.is_admin() then raise exception 'not_admin'; end if;
  v := public._new_pin();
  update public.students set pin = v where id = p_id;
  delete from public.sessions where student_id = p_id;   -- máy cũ phải đăng nhập lại
  return v;
end $$;

create or replace function public.admin_set_active(p_id uuid, p_active boolean) returns void
language plpgsql volatile security definer set search_path = public as $$
begin
  if not public.is_admin() then raise exception 'not_admin'; end if;
  update public.students set active = p_active where id = p_id;
  if not p_active then delete from public.sessions where student_id = p_id; end if;
end $$;

create or replace function public.admin_delete_student(p_id uuid) returns void
language plpgsql volatile security definer set search_path = public as $$
begin
  if not public.is_admin() then raise exception 'not_admin'; end if;
  delete from public.students where id = p_id;
end $$;

create or replace function public.admin_reset_progress(p_id uuid) returns void
language plpgsql volatile security definer set search_path = public as $$
begin
  if not public.is_admin() then raise exception 'not_admin'; end if;
  delete from public.progress where student_id = p_id;
end $$;

-- ---------- Quyền gọi hàm ----------
revoke execute on function public.is_admin(), public._hash(text), public._site(text), public._sid(text, text), public._new_pin(),
  public._client_ip(), public._slug(text), public._unique_username(text, uuid, text),
  public.student_login(text, text, text), public.student_get(text, text), public.student_save(text, jsonb, bigint, text),
  public.student_logout(text),
  public.admin_overview(text), public.admin_add_students(jsonb, text), public.admin_update_student(uuid, text, text, text),
  public.admin_reset_pin(uuid), public.admin_set_active(uuid, boolean), public.admin_delete_student(uuid),
  public.admin_reset_progress(uuid)
  from public, anon, authenticated;
grant execute on function public.student_login(text, text, text), public.student_get(text, text),
                          public.student_save(text, jsonb, bigint, text), public.student_logout(text)
  to anon, authenticated;
grant execute on function public.is_admin(), public.admin_overview(text), public.admin_add_students(jsonb, text),
                          public.admin_update_student(uuid, text, text, text), public.admin_reset_pin(uuid),
                          public.admin_set_active(uuid, boolean), public.admin_delete_student(uuid),
                          public.admin_reset_progress(uuid)
  to authenticated;

-- =====================================================================
-- Tài khoản admin: dùng chung cho mọi web. Nếu đã làm cho lớp 11 thì KHÔNG cần làm lại.
-- (Chưa có: Authentication → Users → Add user, rồi chạy:)
-- insert into public.admins(user_id, email)
--   select id, email from auth.users where email = 'EMAIL_CUA_CO@gmail.com'
--   on conflict do nothing;
-- =====================================================================
