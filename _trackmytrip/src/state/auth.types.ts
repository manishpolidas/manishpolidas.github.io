/** CONTRACT for auth + storage selection (implemented in src/state/AuthContext.tsx, hook `useAuth`). */
import type { TripRepo } from '../lib/repo.types';

export interface AppUser {
  id: string;
  email: string;
  name: string | null;
}

export interface AuthApi {
  /** Supabase URL + anon key are configured. */
  configured: boolean;
  loading: boolean;
  user: AppUser | null;
  /** Cloud repo when signed in, otherwise the on-device IndexedDB repo. */
  repo: TripRepo;
  /** Always the on-device repo (used for crash-safe recording and local->cloud import). */
  localRepo: TripRepo;
  signIn(email: string, password: string): Promise<void>;
  signUp(email: string, password: string, name: string): Promise<{ needsConfirmation: boolean }>;
  signOut(): Promise<void>;
  /** Bumps whenever trips change so lists can refetch. */
  version: number;
  notifyChanged(): void;
}
