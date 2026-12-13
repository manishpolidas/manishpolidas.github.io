/** Auth state + storage selection. See auth.types.ts. */
import { createContext, useCallback, useContext, useEffect, useMemo, useState, type ReactNode } from 'react';
import type { Session, User } from '@supabase/supabase-js';
import { getSupabase } from '../lib/supabase';
import { CloudRepo, LocalRepo } from '../lib/repo';
import type { AppUser, AuthApi } from './auth.types';

const AuthCtx = createContext<AuthApi | null>(null);

function toAppUser(u: User | null | undefined): AppUser | null {
  if (!u) return null;
  const meta = (u.user_metadata ?? {}) as Record<string, unknown>;
  return { id: u.id, email: u.email ?? '', name: typeof meta.name === 'string' && meta.name ? meta.name : null };
}

function authMessage(e: { message?: string } | null | undefined, fallback: string): string {
  const m = e?.message || fallback;
  if (/Invalid login credentials/i.test(m)) return 'Wrong email or password.';
  if (/Email not confirmed/i.test(m)) return 'Please confirm your email first — check your inbox for the link.';
  if (/User already registered/i.test(m)) return 'An account with this email already exists. Sign in instead.';
  if (/Failed to fetch|NetworkError|Load failed/i.test(m)) return 'No connection to the server. Check your internet connection.';
  return m;
}

/** URL the confirmation email should return to (current page without hash/query). */
function redirectUrl(): string {
  return `${window.location.origin}${window.location.pathname}`;
}

export function AuthProvider({ children }: { children: ReactNode }) {
  const sb = useMemo(() => getSupabase(), []);
  const configured = sb !== null;
  const [session, setSession] = useState<Session | null>(null);
  const [loading, setLoading] = useState(configured);
  const [version, setVersion] = useState(0);

  useEffect(() => {
    if (!sb) return;
    let alive = true;
    sb.auth
      .getSession()
      .then(({ data }) => {
        if (alive) setSession(data.session);
      })
      .catch(() => {})
      .finally(() => {
        if (alive) setLoading(false);
      });
    const { data } = sb.auth.onAuthStateChange((event, s) => {
      // Keep this callback synchronous: awaiting supabase calls here can deadlock the auth lock.
      if (!alive) return;
      setSession(s);
      setLoading(false);
      if (event === 'SIGNED_IN' || event === 'SIGNED_OUT') setVersion((v) => v + 1);
    });
    // Remove the PKCE ?code=... from the address bar once it has been handled.
    if (/[?&]code=/.test(window.location.search)) {
      sb.auth.getSession().finally(() => {
        window.history.replaceState(null, '', `${window.location.pathname}${window.location.hash}`);
      });
    }
    return () => {
      alive = false;
      data.subscription.unsubscribe();
    };
  }, [sb]);

  const authUser = session?.user ?? null;
  const userId = authUser?.id ?? null;
  const user = useMemo(() => toAppUser(authUser), [userId, authUser?.email, authUser?.user_metadata?.name]); // eslint-disable-line react-hooks/exhaustive-deps

  const localRepo = useMemo(() => new LocalRepo(), []);
  const cloudRepo = useMemo(() => (sb && userId ? new CloudRepo(sb) : null), [sb, userId]);
  const repo = cloudRepo ?? localRepo;

  const signIn = useCallback(
    async (email: string, password: string) => {
      if (!sb) throw new Error('Cloud sync is not set up. Add your Supabase URL and anon key in Settings.');
      const { error } = await sb.auth.signInWithPassword({ email: email.trim(), password });
      if (error) throw new Error(authMessage(error, 'Sign-in failed.'));
    },
    [sb],
  );

  const signUp = useCallback(
    async (email: string, password: string, name: string) => {
      if (!sb) throw new Error('Cloud sync is not set up. Add your Supabase URL and anon key in Settings.');
      const { data, error } = await sb.auth.signUp({
        email: email.trim(),
        password,
        options: { data: { name: name.trim() }, emailRedirectTo: redirectUrl() },
      });
      if (error) throw new Error(authMessage(error, 'Sign-up failed.'));
      // With "Confirm email" on, no session is returned until the link is clicked. When the
      // email already exists, Supabase returns a user with no identities (to avoid leaking it).
      if (data.user && data.user.identities && data.user.identities.length === 0) {
        throw new Error('An account with this email already exists. Sign in instead.');
      }
      return { needsConfirmation: !data.session };
    },
    [sb],
  );

  const signOut = useCallback(async () => {
    if (!sb) return;
    const { error } = await sb.auth.signOut();
    if (error) {
      // Still clear the local session so the user is not stuck signed in.
      await sb.auth.signOut({ scope: 'local' }).catch(() => {});
    }
  }, [sb]);

  const notifyChanged = useCallback(() => setVersion((v) => v + 1), []);

  const value = useMemo<AuthApi>(
    () => ({ configured, loading, user, repo, localRepo, signIn, signUp, signOut, version, notifyChanged }),
    [configured, loading, user, repo, localRepo, signIn, signUp, signOut, version, notifyChanged],
  );

  return <AuthCtx.Provider value={value}>{children}</AuthCtx.Provider>;
}

export function useAuth(): AuthApi {
  const v = useContext(AuthCtx);
  if (!v) throw new Error('useAuth must be used inside <AuthProvider>');
  return v;
}
