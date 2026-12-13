-- TrackMyTrip database schema for Supabase (Postgres).
-- Run the whole file in the Supabase SQL editor. It is safe to run again.
--
-- Units used everywhere:
--   distances  : metres
--   speeds     : metres per second (m/s)
--   durations  : milliseconds (bigint)
--   timestamps : timestamptz (UTC)

-- ---------------------------------------------------------------------------
-- profiles
-- ---------------------------------------------------------------------------
create table if not exists public.profiles (
  id          uuid primary key references auth.users (id) on delete cascade,
  name        text,
  email       text,
  created_at  timestamptz not null default now()
);

comment on table public.profiles is 'One row per auth user, created automatically on sign-up.';

-- Create a profile row whenever a user signs up.
create or replace function public.handle_new_user()
returns trigger
language plpgsql
security definer
set search_path = ''
as $$
begin
  insert into public.profiles (id, name, email)
  values (new.id, new.raw_user_meta_data ->> 'name', new.email)
  on conflict (id) do nothing;
  return new;
end;
$$;

drop trigger if exists on_auth_user_created on auth.users;
create trigger on_auth_user_created
  after insert on auth.users
  for each row execute function public.handle_new_user();

-- ---------------------------------------------------------------------------
-- trips
-- ---------------------------------------------------------------------------
create table if not exists public.trips (
  id                    uuid primary key,               -- generated on the device
  user_id               uuid not null default auth.uid() references auth.users (id) on delete cascade,
  trip_name             text not null default '',
  notes                 text not null default '',
  status                text not null default 'recording' check (status in ('recording', 'completed')),
  start_location        text,
  end_location          text,
  start_lat             double precision,
  start_lng             double precision,
  end_lat               double precision,
  end_lng               double precision,
  start_time            timestamptz not null,
  end_time              timestamptz,
  total_distance        double precision not null default 0,
  average_speed         double precision not null default 0,
  moving_average_speed  double precision not null default 0,
  maximum_speed         double precision not null default 0,
  moving_time           bigint not null default 0,
  stopped_time          bigint not null default 0,
  paused_time           bigint not null default 0,
  total_duration        bigint not null default 0,
  stop_count            integer not null default 0,
  created_at            timestamptz not null default now(),
  updated_at            timestamptz not null default now()
);

comment on column public.trips.id is 'Client-generated UUID so uploads are idempotent.';
comment on column public.trips.total_distance is 'Metres.';
comment on column public.trips.average_speed is 'm/s: distance / active duration (pauses excluded).';
comment on column public.trips.moving_average_speed is 'm/s: distance / moving time.';
comment on column public.trips.maximum_speed is 'm/s.';
comment on column public.trips.moving_time is 'Milliseconds spent moving.';
comment on column public.trips.stopped_time is 'Milliseconds stationary while recording.';
comment on column public.trips.paused_time is 'Milliseconds the recording was paused.';
comment on column public.trips.total_duration is 'Milliseconds of active recording (excludes pauses).';

create index if not exists trips_user_start_idx on public.trips (user_id, start_time desc);

-- Keep updated_at current.
create or replace function public.set_updated_at()
returns trigger
language plpgsql
set search_path = ''
as $$
begin
  new.updated_at = now();
  return new;
end;
$$;

drop trigger if exists trips_set_updated_at on public.trips;
create trigger trips_set_updated_at
  before update on public.trips
  for each row execute function public.set_updated_at();

-- ---------------------------------------------------------------------------
-- gps_points
-- ---------------------------------------------------------------------------
create table if not exists public.gps_points (
  id         bigserial primary key,
  trip_id    uuid not null references public.trips (id) on delete cascade,
  seq        integer not null,
  seg        integer not null default 0,
  latitude   double precision not null,
  longitude  double precision not null,
  speed      double precision,
  accuracy   double precision,
  "timestamp" timestamptz not null,
  unique (trip_id, seq)
);

comment on column public.gps_points.seq is 'Monotonic sequence number within the trip (idempotent upload key).';
comment on column public.gps_points.seg is 'Route segment; a new segment starts after a pause or GPS signal loss.';
comment on column public.gps_points.speed is 'm/s, null when unknown.';
comment on column public.gps_points.accuracy is 'Horizontal accuracy radius in metres.';

-- The unique (trip_id, seq) constraint creates the (trip_id, seq) index used to page a
-- trip's route in order, so no separate index is needed.

-- ---------------------------------------------------------------------------
-- stops
-- ---------------------------------------------------------------------------
create table if not exists public.stops (
  id              bigserial primary key,
  trip_id         uuid not null references public.trips (id) on delete cascade,
  latitude        double precision not null,
  longitude       double precision not null,
  arrival_time    timestamptz not null,
  departure_time  timestamptz,
  duration        bigint not null default 0,
  kind            text not null default 'short' check (kind in ('short', 'break')),
  label           text
);

comment on column public.stops.duration is 'Milliseconds.';
comment on column public.stops.kind is 'short = traffic/brief stop, break = longer stop.';

create index if not exists stops_trip_idx on public.stops (trip_id);

-- ---------------------------------------------------------------------------
-- Row Level Security
-- ---------------------------------------------------------------------------
alter table public.profiles   enable row level security;
alter table public.trips      enable row level security;
alter table public.gps_points enable row level security;
alter table public.stops      enable row level security;

-- profiles: own row only
drop policy if exists "profiles select own" on public.profiles;
create policy "profiles select own" on public.profiles
  for select to authenticated using (id = (select auth.uid()));

drop policy if exists "profiles insert own" on public.profiles;
create policy "profiles insert own" on public.profiles
  for insert to authenticated with check (id = (select auth.uid()));

drop policy if exists "profiles update own" on public.profiles;
create policy "profiles update own" on public.profiles
  for update to authenticated
  using (id = (select auth.uid())) with check (id = (select auth.uid()));

drop policy if exists "profiles delete own" on public.profiles;
create policy "profiles delete own" on public.profiles
  for delete to authenticated using (id = (select auth.uid()));

-- trips: own rows only
drop policy if exists "trips select own" on public.trips;
create policy "trips select own" on public.trips
  for select to authenticated using (user_id = (select auth.uid()));

drop policy if exists "trips insert own" on public.trips;
create policy "trips insert own" on public.trips
  for insert to authenticated with check (user_id = (select auth.uid()));

drop policy if exists "trips update own" on public.trips;
create policy "trips update own" on public.trips
  for update to authenticated
  using (user_id = (select auth.uid())) with check (user_id = (select auth.uid()));

drop policy if exists "trips delete own" on public.trips;
create policy "trips delete own" on public.trips
  for delete to authenticated using (user_id = (select auth.uid()));

-- gps_points: rows of own trips only
drop policy if exists "gps_points select own" on public.gps_points;
create policy "gps_points select own" on public.gps_points
  for select to authenticated using (
    exists (select 1 from public.trips t where t.id = gps_points.trip_id and t.user_id = (select auth.uid()))
  );

drop policy if exists "gps_points insert own" on public.gps_points;
create policy "gps_points insert own" on public.gps_points
  for insert to authenticated with check (
    exists (select 1 from public.trips t where t.id = gps_points.trip_id and t.user_id = (select auth.uid()))
  );

drop policy if exists "gps_points update own" on public.gps_points;
create policy "gps_points update own" on public.gps_points
  for update to authenticated
  using (
    exists (select 1 from public.trips t where t.id = gps_points.trip_id and t.user_id = (select auth.uid()))
  )
  with check (
    exists (select 1 from public.trips t where t.id = gps_points.trip_id and t.user_id = (select auth.uid()))
  );

drop policy if exists "gps_points delete own" on public.gps_points;
create policy "gps_points delete own" on public.gps_points
  for delete to authenticated using (
    exists (select 1 from public.trips t where t.id = gps_points.trip_id and t.user_id = (select auth.uid()))
  );

-- stops: rows of own trips only
drop policy if exists "stops select own" on public.stops;
create policy "stops select own" on public.stops
  for select to authenticated using (
    exists (select 1 from public.trips t where t.id = stops.trip_id and t.user_id = (select auth.uid()))
  );

drop policy if exists "stops insert own" on public.stops;
create policy "stops insert own" on public.stops
  for insert to authenticated with check (
    exists (select 1 from public.trips t where t.id = stops.trip_id and t.user_id = (select auth.uid()))
  );

drop policy if exists "stops update own" on public.stops;
create policy "stops update own" on public.stops
  for update to authenticated
  using (
    exists (select 1 from public.trips t where t.id = stops.trip_id and t.user_id = (select auth.uid()))
  )
  with check (
    exists (select 1 from public.trips t where t.id = stops.trip_id and t.user_id = (select auth.uid()))
  );

drop policy if exists "stops delete own" on public.stops;
create policy "stops delete own" on public.stops
  for delete to authenticated using (
    exists (select 1 from public.trips t where t.id = stops.trip_id and t.user_id = (select auth.uid()))
  );
