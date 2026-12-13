import { useEffect, useState, type FormEvent } from 'react';
import { Link, useNavigate } from 'react-router-dom';
import { useAuth } from '../state/AuthContext';
import { Button, Card, Field, PageHeader, cx, inputCls } from '../components/ui';

type Tab = 'signin' | 'signup';

export default function Login() {
  const { configured, user, loading, signIn, signUp } = useAuth();
  const nav = useNavigate();
  const [tab, setTab] = useState<Tab>('signin');
  const [name, setName] = useState('');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [checkEmail, setCheckEmail] = useState<string | null>(null);

  useEffect(() => {
    if (!loading && user) nav('/', { replace: true });
  }, [loading, user, nav]);

  if (!configured) {
    return (
      <div className="mx-auto max-w-md">
        <PageHeader title="Sign in" />
        <Card className="space-y-3 p-5 text-sm text-slate-300">
          <p className="font-semibold text-white">Cloud sync isn't set up yet.</p>
          <p>
            Accounts need a Supabase project. Add its URL and anon key in{' '}
            <Link to="/settings" className="font-semibold text-accent underline-offset-2 hover:underline">
              Settings → API keys
            </Link>
            .
          </p>
          <p className="text-slate-400">You can still record trips — they are saved on this device.</p>
          <Link
            to="/"
            className="flex w-full items-center justify-center rounded-2xl bg-accent px-4 py-3 text-sm font-semibold text-ink-950 hover:brightness-110"
          >
            Continue without an account
          </Link>
        </Card>
      </div>
    );
  }

  async function submit(e: FormEvent) {
    e.preventDefault();
    setError(null);
    setCheckEmail(null);
    if (tab === 'signup' && password.length < 6) {
      setError('Password must be at least 6 characters.');
      return;
    }
    setBusy(true);
    try {
      if (tab === 'signin') {
        await signIn(email, password);
        nav('/', { replace: true });
      } else {
        const { needsConfirmation } = await signUp(email, password, name);
        if (needsConfirmation) setCheckEmail(email.trim());
        else nav('/', { replace: true });
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : String(err));
    } finally {
      setBusy(false);
    }
  }

  const tabBtn = (t: Tab, label: string) => (
    <button
      type="button"
      onClick={() => {
        setTab(t);
        setError(null);
        setCheckEmail(null);
      }}
      className={cx(
        'flex-1 rounded-xl py-2 text-sm font-semibold transition',
        tab === t ? 'bg-ink-700 text-white' : 'text-slate-400 hover:text-white',
      )}
      aria-pressed={tab === t}
    >
      {label}
    </button>
  );

  return (
    <div className="mx-auto max-w-md">
      <PageHeader title={tab === 'signin' ? 'Welcome back' : 'Create account'} subtitle="Sync your trips across devices." />

      <Card className="p-5">
        <div className="mb-5 flex gap-1 rounded-2xl bg-ink-900 p-1">
          {tabBtn('signin', 'Sign in')}
          {tabBtn('signup', 'Sign up')}
        </div>

        {checkEmail ? (
          <div className="space-y-3 text-sm text-slate-300">
            <p className="text-base font-semibold text-white">Check your email</p>
            <p>
              We sent a confirmation link to <span className="font-semibold text-white">{checkEmail}</span>. Open it on
              this device, then sign in.
            </p>
            <Button
              variant="secondary"
              className="w-full"
              onClick={() => {
                setCheckEmail(null);
                setTab('signin');
              }}
            >
              Back to sign in
            </Button>
          </div>
        ) : (
          <form onSubmit={submit} className="space-y-4">
            {tab === 'signup' && (
              <Field label="Name">
                <input
                  className={inputCls}
                  value={name}
                  onChange={(e) => setName(e.target.value)}
                  autoComplete="name"
                  placeholder="Your name"
                />
              </Field>
            )}
            <Field label="Email">
              <input
                className={inputCls}
                type="email"
                required
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                autoComplete="email"
                inputMode="email"
                placeholder="you@example.com"
              />
            </Field>
            <Field label="Password" hint={tab === 'signup' ? 'At least 6 characters.' : undefined}>
              <input
                className={inputCls}
                type="password"
                required
                minLength={tab === 'signup' ? 6 : undefined}
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                autoComplete={tab === 'signin' ? 'current-password' : 'new-password'}
              />
            </Field>

            {error && (
              <div role="alert" className="rounded-xl bg-rose-500/10 px-3 py-2 text-sm text-rose-300 ring-1 ring-rose-500/30">
                {error}
              </div>
            )}

            <Button type="submit" variant="primary" className="w-full" disabled={busy}>
              {busy ? 'Please wait…' : tab === 'signin' ? 'Sign in' : 'Create account'}
            </Button>
          </form>
        )}
      </Card>

      <p className="mt-5 text-center text-sm">
        <Link to="/" className="text-slate-400 underline-offset-2 hover:text-white hover:underline">
          Continue without an account (trips stay on this device)
        </Link>
      </p>
    </div>
  );
}
