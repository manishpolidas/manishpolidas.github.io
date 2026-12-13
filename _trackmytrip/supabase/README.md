# Supabase setup for TrackMyTrip

Cloud sync is optional. Without it, trips are stored on the device (IndexedDB).

## 1. Create a project

1. Sign in at <https://supabase.com> and create a new project (any region close to you).
2. Wait for it to finish provisioning.

## 2. Create the tables

1. Open **SQL Editor → New query**.
2. Paste the whole of [`schema.sql`](./schema.sql) and click **Run**.
   The script is idempotent, so you can run it again after updates.

It creates `profiles`, `trips`, `gps_points` and `stops`, a trigger that creates a profile
on sign-up, and Row Level Security policies so every user can only read and write their
own rows.

Units: distances in metres, speeds in m/s, durations in milliseconds, times as `timestamptz`.

## 3. Auth settings

**Authentication → Sign In / Providers**

- Enable the **Email** provider (email + password).
- "Confirm email" can stay on; the app shows a "check your email" message after sign-up.

**Authentication → URL Configuration**

- **Site URL:** `https://manishpolidas.github.io/trackmytrip/`
- **Redirect URLs:** add
  - `https://manishpolidas.github.io/trackmytrip/`
  - `https://manishpolidas.github.io/trackmytrip/**`
  - `http://localhost:5173/**` (local development, optional)

## 4. Connect the app

From **Project Settings → API** copy:

- **Project URL** → `VITE_SUPABASE_URL`
- **anon / publishable key** → `VITE_SUPABASE_ANON_KEY`

Either set them as build-time environment variables, or paste them in the app under
**Settings → API keys** (stored only on that device).

## Security

- Only the **anon (public) key** ever goes into the browser. It is public by design; your
  data is protected by the Row Level Security policies in `schema.sql`.
- **Never** put the `service_role` (secret) key in the app, in `.env` files that get built,
  or in the Settings screen. It bypasses Row Level Security and gives full database access.
- If a `service_role` key is ever exposed, rotate it immediately in the Supabase dashboard.
