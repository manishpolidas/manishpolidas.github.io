/** Lazily created Supabase client (null when URL / anon key are not configured). */
import { createClient, type SupabaseClient } from '@supabase/supabase-js';
import { getConfig } from './config';

let client: SupabaseClient | null | undefined;

export function isSupabaseConfigured(): boolean {
  const c = getConfig();
  return Boolean(c.supabaseUrl && c.supabaseAnonKey);
}

export function getSupabase(): SupabaseClient | null {
  if (client !== undefined) return client;
  const c = getConfig();
  if (!c.supabaseUrl || !c.supabaseAnonKey) {
    client = null;
    return client;
  }
  try {
    client = createClient(c.supabaseUrl, c.supabaseAnonKey, {
      auth: {
        persistSession: true,
        autoRefreshToken: true,
        detectSessionInUrl: true,
        // PKCE puts the confirmation code in the query string (?code=...), which does not
        // clash with HashRouter's #/route URLs.
        flowType: 'pkce',
        storageKey: 'tmt.auth',
      },
    });
  } catch (e) {
    console.error('Supabase client could not be created', e);
    client = null;
  }
  return client;
}
