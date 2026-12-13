/**
 * Runtime configuration. Values come from build-time env (VITE_*) and can be overridden
 * on the device in Settings (stored in localStorage), so the static GitHub Pages build
 * works without committing any key. These are browser credentials by nature: they are
 * protected by Google API key referrer/API restrictions and Supabase Row Level Security.
 */
import { DEFAULT_SETTINGS, type TrackerSettings } from './types';

export interface AppConfig {
  googleMapsKey: string;
  googleMapId: string;
  supabaseUrl: string;
  supabaseAnonKey: string;
}

const KEY = 'tmt.config';
const SETTINGS_KEY = 'tmt.tracker';

export function getConfig(): AppConfig {
  let o: Partial<AppConfig> = {};
  try {
    o = JSON.parse(localStorage.getItem(KEY) || '{}');
  } catch {
    /* ignore */
  }
  const env = import.meta.env;
  return {
    googleMapsKey: o.googleMapsKey || env.VITE_GOOGLE_MAPS_API_KEY || '',
    googleMapId: o.googleMapId || env.VITE_GOOGLE_MAPS_MAP_ID || '',
    supabaseUrl: o.supabaseUrl || env.VITE_SUPABASE_URL || '',
    supabaseAnonKey: o.supabaseAnonKey || env.VITE_SUPABASE_ANON_KEY || '',
  };
}

/** Saves device overrides and reloads (Maps/Supabase clients are created once per load). */
export function saveConfig(c: Partial<AppConfig>) {
  localStorage.setItem(KEY, JSON.stringify(c));
}

export function getTrackerSettings(): TrackerSettings {
  try {
    return { ...DEFAULT_SETTINGS, ...JSON.parse(localStorage.getItem(SETTINGS_KEY) || '{}') };
  } catch {
    return DEFAULT_SETTINGS;
  }
}

export function saveTrackerSettings(s: TrackerSettings) {
  localStorage.setItem(SETTINGS_KEY, JSON.stringify(s));
}

export type Units = 'metric';
