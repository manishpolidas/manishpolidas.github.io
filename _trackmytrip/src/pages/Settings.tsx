import { useEffect, useState, type ReactNode } from 'react';
import { Link } from 'react-router-dom';
import { useAuth } from '../state/AuthContext';
import { Button, Card, Field, PageHeader, cx, inputCls } from '../components/ui';
import { getTrackerSettings, saveConfig, saveTrackerSettings, type AppConfig } from '../lib/config';
import { DEFAULT_SETTINGS, type TrackerSettings } from '../lib/types';
import { importLocalTripsToCloud, localTripsNotInCloud } from '../lib/repo';

const SIM_KEY = 'tmt.simulate';
const CONFIG_KEY = 'tmt.config';

function Section({ title, children, subtitle }: { title: string; subtitle?: ReactNode; children: ReactNode }) {
  return (
    <section className="mb-6">
      <h2 className="mb-1 px-1 text-xs font-semibold uppercase tracking-wider text-slate-400">{title}</h2>
      {subtitle && <p className="mb-2 px-1 text-xs text-slate-500">{subtitle}</p>}
      <Card className="space-y-4 p-4">{children}</Card>
    </section>
  );
}

function Notice({ tone = 'info', children }: { tone?: 'info' | 'error' | 'ok'; children: ReactNode }) {
  return (
    <div
      role={tone === 'error' ? 'alert' : 'status'}
      className={cx(
        'rounded-xl px-3 py-2 text-sm ring-1',
        tone === 'error' && 'bg-rose-500/10 text-rose-300 ring-rose-500/30',
        tone === 'ok' && 'bg-accent/10 text-accent ring-accent/30',
        tone === 'info' && 'bg-white/5 text-slate-300 ring-white/10',
      )}
    >
      {children}
    </div>
  );
}

// ------------------------------------------------------------------ Account

function AccountSection() {
  const { configured, user, loading, signOut, repo, localRepo, notifyChanged } = useAuth();
  const [pending, setPending] = useState<number | null>(null);
  const [busy, setBusy] = useState(false);
  const [msg, setMsg] = useState<{ tone: 'ok' | 'error'; text: string } | null>(null);

  const signedIn = Boolean(user) && repo.kind === 'cloud';

  useEffect(() => {
    let alive = true;
    setPending(null);
    if (!signedIn) return;
    localTripsNotInCloud(localRepo, repo)
      .then((l) => alive && setPending(l.length))
      .catch(() => alive && setPending(null));
    return () => {
      alive = false;
    };
  }, [signedIn, localRepo, repo]);

  async function upload() {
    setBusy(true);
    setMsg(null);
    try {
      const n = await importLocalTripsToCloud(localRepo, repo);
      setMsg({ tone: 'ok', text: n === 1 ? '1 trip uploaded to your account.' : `${n} trips uploaded to your account.` });
      setPending(0);
      notifyChanged();
    } catch (e) {
      setMsg({ tone: 'error', text: e instanceof Error ? e.message : String(e) });
    } finally {
      setBusy(false);
    }
  }

  if (!configured) {
    return (
      <Section title="Account">
        <p className="text-sm text-slate-300">
          Cloud sync isn't set up. Trips are saved on this device only. Add your Supabase URL and anon key under{' '}
          <span className="font-semibold text-white">API keys</span> below to enable accounts.
        </p>
      </Section>
    );
  }

  return (
    <Section title="Account">
      {loading ? (
        <p className="text-sm text-slate-400">Checking sign-in…</p>
      ) : user ? (
        <>
          <div className="flex items-center justify-between gap-3">
            <div className="min-w-0">
              <div className="text-xs text-slate-400">Signed in as</div>
              <div className="truncate text-sm font-semibold text-white">{user.name || user.email}</div>
              {user.name && <div className="truncate text-xs text-slate-400">{user.email}</div>}
            </div>
            <Button variant="secondary" onClick={() => void signOut()}>
              Sign out
            </Button>
          </div>
          <p className="text-xs text-slate-500">Your trips are synced to your account.</p>
          {pending !== null && pending > 0 && (
            <div className="space-y-2 rounded-2xl bg-ink-900 p-3">
              <p className="text-sm text-slate-300">
                {pending === 1 ? '1 trip is' : `${pending} trips are`} saved only on this device.
              </p>
              <Button variant="primary" className="w-full" disabled={busy} onClick={upload}>
                {busy ? 'Uploading…' : 'Upload trips saved on this device to your account'}
              </Button>
            </div>
          )}
          {msg && <Notice tone={msg.tone}>{msg.text}</Notice>}
        </>
      ) : (
        <div className="flex items-center justify-between gap-3">
          <p className="text-sm text-slate-300">Not signed in — trips are saved on this device.</p>
          <Link
            to="/login"
            className="shrink-0 rounded-2xl bg-accent px-4 py-2.5 text-sm font-semibold text-ink-950 hover:brightness-110"
          >
            Sign in
          </Link>
        </div>
      )}
    </Section>
  );
}

// ------------------------------------------------------------------ Tracking

interface NumFieldProps {
  label: string;
  hint?: string;
  unit: string;
  value: number;
  min: number;
  max: number;
  step: number;
  onChange: (v: number) => void;
}

function NumField({ label, hint, unit, value, min, max, step, onChange }: NumFieldProps) {
  return (
    <Field label={label} hint={hint}>
      <div className="flex items-center gap-2">
        <input
          className={inputCls}
          type="number"
          inputMode="decimal"
          min={min}
          max={max}
          step={step}
          value={Number.isFinite(value) ? value : ''}
          onChange={(e) => onChange(e.target.value === '' ? NaN : Number(e.target.value))}
        />
        <span className="w-12 shrink-0 text-xs text-slate-400">{unit}</span>
      </div>
    </Field>
  );
}

/** Form values in display units. */
interface TrackForm {
  maxAccuracy: number;
  movingSpeedKmh: number;
  stoppedSpeedKmh: number;
  stopMinSeconds: number;
  breakMinMinutes: number;
  signalLostSeconds: number;
}

const toForm = (s: TrackerSettings): TrackForm => ({
  maxAccuracy: s.maxAccuracy,
  movingSpeedKmh: s.movingSpeedKmh,
  stoppedSpeedKmh: s.stoppedSpeedKmh,
  stopMinSeconds: s.stopMinSeconds,
  breakMinMinutes: Math.round((s.breakMinSeconds / 60) * 10) / 10,
  signalLostSeconds: s.signalLostSeconds,
});

const RANGES: Record<keyof TrackForm, [number, number]> = {
  maxAccuracy: [5, 200],
  movingSpeedKmh: [1, 30],
  stoppedSpeedKmh: [0.5, 20],
  stopMinSeconds: [5, 600],
  breakMinMinutes: [1, 120],
  signalLostSeconds: [3, 120],
};

function validate(f: TrackForm): string | null {
  for (const k of Object.keys(RANGES) as (keyof TrackForm)[]) {
    const [lo, hi] = RANGES[k];
    if (!Number.isFinite(f[k]) || f[k] < lo || f[k] > hi) return `Values must be within the allowed ranges (${lo}–${hi}).`;
  }
  if (f.stoppedSpeedKmh >= f.movingSpeedKmh) return 'The stopped speed must be lower than the moving speed.';
  if (f.breakMinMinutes * 60 <= f.stopMinSeconds) return 'A break must be longer than the minimum stop time.';
  return null;
}

function TrackingSection() {
  const [form, setForm] = useState<TrackForm>(() => toForm(getTrackerSettings()));
  const [msg, setMsg] = useState<{ tone: 'ok' | 'error'; text: string } | null>(null);
  const set = (k: keyof TrackForm) => (v: number) => {
    setForm((f) => ({ ...f, [k]: v }));
    setMsg(null);
  };

  function save() {
    const err = validate(form);
    if (err) {
      setMsg({ tone: 'error', text: err });
      return;
    }
    const current = getTrackerSettings();
    saveTrackerSettings({
      ...current,
      maxAccuracy: form.maxAccuracy,
      movingSpeedKmh: form.movingSpeedKmh,
      stoppedSpeedKmh: form.stoppedSpeedKmh,
      stopMinSeconds: Math.round(form.stopMinSeconds),
      breakMinSeconds: Math.round(form.breakMinMinutes * 60),
      signalLostSeconds: Math.round(form.signalLostSeconds),
    });
    setMsg({ tone: 'ok', text: 'Saved. New settings apply to the next trip you start.' });
  }

  function reset() {
    saveTrackerSettings(DEFAULT_SETTINGS);
    setForm(toForm(DEFAULT_SETTINGS));
    setMsg({ tone: 'ok', text: 'Restored the default tracking settings.' });
  }

  return (
    <Section title="Tracking" subtitle="Tune how GPS fixes become distance, stops and breaks.">
      <div className="grid grid-cols-1 gap-4 sm:grid-cols-2">
        <NumField
          label="Ignore fixes less accurate than"
          hint="Lower = cleaner route, but more fixes dropped."
          unit="m"
          value={form.maxAccuracy}
          min={RANGES.maxAccuracy[0]}
          max={RANGES.maxAccuracy[1]}
          step={1}
          onChange={set('maxAccuracy')}
        />
        <NumField
          label="Moving above"
          unit="km/h"
          value={form.movingSpeedKmh}
          min={RANGES.movingSpeedKmh[0]}
          max={RANGES.movingSpeedKmh[1]}
          step={0.5}
          onChange={set('movingSpeedKmh')}
        />
        <NumField
          label="Stopped below"
          hint="Must be lower than the moving speed."
          unit="km/h"
          value={form.stoppedSpeedKmh}
          min={RANGES.stoppedSpeedKmh[0]}
          max={RANGES.stoppedSpeedKmh[1]}
          step={0.5}
          onChange={set('stoppedSpeedKmh')}
        />
        <NumField
          label="Count a stop after"
          unit="s"
          value={form.stopMinSeconds}
          min={RANGES.stopMinSeconds[0]}
          max={RANGES.stopMinSeconds[1]}
          step={5}
          onChange={set('stopMinSeconds')}
        />
        <NumField
          label="Stops longer than this are breaks"
          unit="min"
          value={form.breakMinMinutes}
          min={RANGES.breakMinMinutes[0]}
          max={RANGES.breakMinMinutes[1]}
          step={1}
          onChange={set('breakMinMinutes')}
        />
        <NumField
          label="GPS signal lost after"
          unit="s"
          value={form.signalLostSeconds}
          min={RANGES.signalLostSeconds[0]}
          max={RANGES.signalLostSeconds[1]}
          step={1}
          onChange={set('signalLostSeconds')}
        />
      </div>
      {msg && <Notice tone={msg.tone}>{msg.text}</Notice>}
      <div className="flex gap-2">
        <Button variant="primary" className="flex-1" onClick={save}>
          Save
        </Button>
        <Button variant="ghost" onClick={reset}>
          Reset to defaults
        </Button>
      </div>
    </Section>
  );
}

// ------------------------------------------------------------------ API keys

function readDeviceConfig(): Partial<AppConfig> {
  try {
    return JSON.parse(localStorage.getItem(CONFIG_KEY) || '{}');
  } catch {
    return {};
  }
}

const ENV: Record<keyof AppConfig, string> = {
  googleMapsKey: import.meta.env.VITE_GOOGLE_MAPS_API_KEY || '',
  googleMapId: import.meta.env.VITE_GOOGLE_MAPS_MAP_ID || '',
  supabaseUrl: import.meta.env.VITE_SUPABASE_URL || '',
  supabaseAnonKey: import.meta.env.VITE_SUPABASE_ANON_KEY || '',
};

const KEY_FIELDS: { key: keyof AppConfig; label: string; placeholder: string; secretish?: boolean }[] = [
  { key: 'googleMapsKey', label: 'Google Maps API key', placeholder: 'AIza…', secretish: true },
  { key: 'googleMapId', label: 'Google Maps Map ID', placeholder: 'optional, for vector maps' },
  { key: 'supabaseUrl', label: 'Supabase project URL', placeholder: 'https://xxxx.supabase.co' },
  { key: 'supabaseAnonKey', label: 'Supabase anon (public) key', placeholder: 'eyJ… or sb_publishable_…', secretish: true },
];

function looksLikeServiceRole(v: string): boolean {
  if (/^sb_secret_/i.test(v)) return true;
  const parts = v.split('.');
  if (parts.length !== 3) return false;
  try {
    const payload = JSON.parse(atob(parts[1].replace(/-/g, '+').replace(/_/g, '/')));
    return payload?.role === 'service_role';
  } catch {
    return false;
  }
}

function KeysSection() {
  const [vals, setVals] = useState<Partial<AppConfig>>(() => readDeviceConfig());
  const [error, setError] = useState<string | null>(null);

  function save() {
    const clean: Partial<AppConfig> = {};
    for (const f of KEY_FIELDS) {
      const v = (vals[f.key] || '').trim();
      if (v) clean[f.key] = v;
    }
    if (clean.supabaseAnonKey && looksLikeServiceRole(clean.supabaseAnonKey)) {
      setError('That is a service_role / secret key. Never put it in the app — use the anon (public) key.');
      return;
    }
    if (clean.supabaseUrl && !/^https:\/\/.+/i.test(clean.supabaseUrl)) {
      setError('The Supabase URL should start with https://');
      return;
    }
    saveConfig(clean);
    location.reload();
  }

  function clearAll() {
    saveConfig({});
    location.reload();
  }

  return (
    <Section title="API keys" subtitle="Saved on this device only. Leave a field empty to use the value built into the app.">
      {KEY_FIELDS.map((f) => {
        const fromEnv = Boolean(ENV[f.key]);
        const onDevice = Boolean((readDeviceConfig()[f.key] || '').trim());
        const status = onDevice ? 'Set on this device' : fromEnv ? 'Set in the app build' : 'Not set';
        return (
          <Field
            key={f.key}
            label={f.label}
            hint={
              <span className={cx(onDevice || fromEnv ? 'text-accent/80' : 'text-slate-500')}>
                {status}
                {onDevice && fromEnv ? ' (overrides the app build)' : ''}
              </span>
            }
          >
            <input
              className={inputCls}
              value={vals[f.key] || ''}
              onChange={(e) => {
                setVals((v) => ({ ...v, [f.key]: e.target.value }));
                setError(null);
              }}
              placeholder={fromEnv ? 'Using the app build value' : f.placeholder}
              autoComplete="off"
              autoCapitalize="off"
              spellCheck={false}
              type={f.secretish ? 'password' : 'text'}
            />
          </Field>
        );
      })}

      {error && <Notice tone="error">{error}</Notice>}

      <div className="flex gap-2">
        <Button variant="primary" className="flex-1" onClick={save}>
          Save and reload
        </Button>
        <Button variant="ghost" onClick={clearAll}>
          Clear
        </Button>
      </div>

      <div className="space-y-2 rounded-2xl bg-ink-900 p-3 text-xs leading-relaxed text-slate-400">
        <p>
          <span className="font-semibold text-slate-200">Google Maps key:</span> restrict it in Google Cloud Console by
          HTTP referrer to <code className="text-slate-300">https://manishpolidas.github.io/trackmytrip/*</code> and to
          the <span className="text-slate-300">Maps JavaScript API</span> and{' '}
          <span className="text-slate-300">Geocoding API</span> only.
        </p>
        <p>
          <span className="font-semibold text-slate-200">Supabase anon key:</span> public by design — it is meant to be
          in the browser. Your data is protected by Row Level Security, so each user can only see their own trips.
        </p>
        <p className="text-amber-300">
          Never paste the <code>service_role</code> (secret) key here or anywhere in the app. It bypasses all security.
        </p>
      </div>
    </Section>
  );
}

// ------------------------------------------------------------------ Developer

function DeveloperSection() {
  const [sim, setSim] = useState(() => localStorage.getItem(SIM_KEY) === '1');

  function toggle() {
    const next = !sim;
    if (next) localStorage.setItem(SIM_KEY, '1');
    else localStorage.removeItem(SIM_KEY);
    setSim(next);
  }

  return (
    <Section title="Developer">
      <div className="flex items-center justify-between gap-3">
        <div>
          <div className="text-sm font-semibold text-white">Simulate GPS (testing only)</div>
          <div className="text-xs text-slate-500">Feeds a fake drive instead of real location. Applies to the next trip.</div>
        </div>
        <button
          type="button"
          role="switch"
          aria-checked={sim}
          aria-label="Simulate GPS"
          onClick={toggle}
          className={cx(
            'relative h-7 w-12 shrink-0 rounded-full transition',
            sim ? 'bg-accent' : 'bg-ink-600',
          )}
        >
          <span
            className={cx(
              'absolute top-1 h-5 w-5 rounded-full bg-white shadow transition-all',
              sim ? 'left-6' : 'left-1',
            )}
          />
        </button>
      </div>
      {sim && <Notice>GPS simulation is on. Recorded trips will not reflect your real location.</Notice>}
    </Section>
  );
}

// ------------------------------------------------------------------ About

interface BeforeInstallPromptEvent extends Event {
  prompt(): Promise<void>;
  userChoice: Promise<{ outcome: 'accepted' | 'dismissed' }>;
}

function AboutSection() {
  const [installEvt, setInstallEvt] = useState<BeforeInstallPromptEvent | null>(null);
  const standalone =
    typeof window !== 'undefined' &&
    (window.matchMedia?.('(display-mode: standalone)').matches ||
      (navigator as Navigator & { standalone?: boolean }).standalone === true);

  useEffect(() => {
    const h = (e: Event) => {
      e.preventDefault();
      setInstallEvt(e as BeforeInstallPromptEvent);
    };
    window.addEventListener('beforeinstallprompt', h);
    return () => window.removeEventListener('beforeinstallprompt', h);
  }, []);

  async function install() {
    if (!installEvt) return;
    await installEvt.prompt();
    await installEvt.userChoice.catch(() => {});
    setInstallEvt(null);
  }

  return (
    <Section title="About & limitations">
      <div className="space-y-2 text-sm text-slate-300">
        <p>
          TrackMyTrip runs in your browser. Browsers may <span className="font-semibold text-white">pause GPS</span> when
          the screen locks or the app goes to the background, which can leave gaps in the route.
        </p>
        <p className="text-slate-400">
          For best results keep the screen on and the app in the foreground while recording (the app asks the screen to
          stay awake when it can), and keep the phone charging on long drives.
        </p>
      </div>
      <div className="rounded-2xl bg-ink-900 p-3">
        <div className="text-sm font-semibold text-white">Install as an app</div>
        {standalone ? (
          <p className="mt-1 text-xs text-slate-400">Installed — you're using the app version.</p>
        ) : installEvt ? (
          <Button variant="primary" className="mt-2 w-full" onClick={install}>
            Install TrackMyTrip
          </Button>
        ) : (
          <p className="mt-1 text-xs text-slate-400">
            Android/Chrome: browser menu → <span className="text-slate-200">Install app</span> or{' '}
            <span className="text-slate-200">Add to Home screen</span>. iPhone/Safari: Share →{' '}
            <span className="text-slate-200">Add to Home Screen</span>.
          </p>
        )}
      </div>
    </Section>
  );
}

// ------------------------------------------------------------------ page

export default function Settings() {
  return (
    <div className="mx-auto max-w-2xl">
      <PageHeader title="Settings" />
      <AccountSection />
      <TrackingSection />
      <KeysSection />
      <DeveloperSection />
      <AboutSection />
    </div>
  );
}
