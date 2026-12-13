import { lazy, Suspense, type ReactNode } from 'react';
import { HashRouter, NavLink, Route, Routes, useLocation } from 'react-router-dom';
import { AuthProvider, useAuth } from './state/AuthContext';
import { TrackerProvider, useTracker } from './state/TrackerContext';
import Dashboard from './pages/Dashboard';
import Live from './pages/Live';
import { cx } from './components/ui';
import { fmtClock } from './lib/format';

const Trips = lazy(() => import('./pages/Trips'));
const TripDetail = lazy(() => import('./pages/TripDetail'));
const Analytics = lazy(() => import('./pages/Analytics'));
const Settings = lazy(() => import('./pages/Settings'));
const Login = lazy(() => import('./pages/Login'));

const NAV: { to: string; label: string; icon: ReactNode }[] = [
  { to: '/', label: 'Dashboard', icon: <Icon d="M3 12 12 3l9 9M5 10v10h5v-6h4v6h5V10" /> },
  { to: '/live', label: 'Live', icon: <Icon d="M12 21a9 9 0 1 1 0-18 9 9 0 0 1 0 18Zm0-9 4-4M12 12h.01" /> },
  { to: '/trips', label: 'My Trips', icon: <Icon d="M4 6h16M4 12h16M4 18h10" /> },
  { to: '/analytics', label: 'Analytics', icon: <Icon d="M4 20V10M10 20V4M16 20v-7M22 20H2" /> },
  { to: '/settings', label: 'Settings', icon: <Icon d="M12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6Zm7.4-3a7.4 7.4 0 0 0-.1-1.2l2-1.6-2-3.4-2.4 1a7.6 7.6 0 0 0-2-1.2L14.5 3h-5l-.4 2.6a7.6 7.6 0 0 0-2 1.2l-2.4-1-2 3.4 2 1.6a7.4 7.4 0 0 0 0 2.4l-2 1.6 2 3.4 2.4-1a7.6 7.6 0 0 0 2 1.2l.4 2.6h5l.4-2.6a7.6 7.6 0 0 0 2-1.2l2.4 1 2-3.4-2-1.6c.1-.4.1-.8.1-1.2Z" /> },
];

function Icon({ d }: { d: string }) {
  return (
    <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round" aria-hidden>
      <path d={d} />
    </svg>
  );
}

function Logo() {
  return (
    <div className="flex items-center gap-2.5">
      <img src={`${import.meta.env.BASE_URL}icon.svg`} alt="" className="h-8 w-8" />
      <span className="text-lg font-bold tracking-tight text-white">
        TrackMy<span className="text-accent">Trip</span>
      </span>
    </div>
  );
}

function RecordingPill() {
  const { snapshot: s } = useTracker();
  const loc = useLocation();
  if ((s.phase !== 'recording' && s.phase !== 'paused') || loc.pathname === '/live') return null;
  return (
    <NavLink
      to="/live"
      className="fixed left-1/2 top-[calc(env(safe-area-inset-top)+8px)] z-40 -translate-x-1/2 rounded-full bg-rose-500/90 px-4 py-1.5 text-xs font-semibold text-white shadow-lg backdrop-blur md:left-auto md:right-6 md:translate-x-0"
    >
      {s.phase === 'paused' ? '⏸ Trip paused' : '● Recording'} · {fmtClock(s.stats.duration)}
    </NavLink>
  );
}

function Shell() {
  const { loading } = useAuth();
  return (
    <div className="min-h-full">
      {/* Desktop sidebar */}
      <aside className="fixed inset-y-0 left-0 z-30 hidden w-60 flex-col border-r border-white/5 bg-ink-900 px-4 py-6 md:flex">
        <Logo />
        <nav className="mt-8 space-y-1">
          {NAV.map((n) => (
            <NavLink
              key={n.to}
              to={n.to}
              end={n.to === '/'}
              className={({ isActive }) =>
                cx('flex items-center gap-3 rounded-xl px-3 py-2.5 text-sm font-medium transition', isActive ? 'bg-accent/10 text-accent' : 'text-slate-400 hover:bg-white/5 hover:text-white')
              }
            >
              {n.icon}
              {n.label === 'Live' ? 'Live Tracking' : n.label}
            </NavLink>
          ))}
        </nav>
      </aside>

      {/* Mobile top bar */}
      <header className="pt-safe sticky top-0 z-20 border-b border-white/5 bg-ink-950/80 px-4 backdrop-blur-xl md:hidden">
        <div className="flex h-14 items-center">
          <Logo />
        </div>
      </header>

      <RecordingPill />

      <main className="px-4 pb-28 pt-4 md:ml-60 md:px-8 md:pb-10 md:pt-8">
        {loading ? (
          <div className="py-20 text-center text-slate-500">Loading…</div>
        ) : (
          <Suspense fallback={<div className="py-20 text-center text-slate-500">Loading…</div>}>
            <Routes>
              <Route path="/" element={<Dashboard />} />
              <Route path="/live" element={<Live />} />
              <Route path="/trips" element={<Trips />} />
              <Route path="/trips/:id" element={<TripDetail />} />
              <Route path="/analytics" element={<Analytics />} />
              <Route path="/settings" element={<Settings />} />
              <Route path="/login" element={<Login />} />
              <Route path="*" element={<Dashboard />} />
            </Routes>
          </Suspense>
        )}
      </main>

      {/* Mobile bottom tabs */}
      <nav className="pb-safe fixed inset-x-0 bottom-0 z-40 border-t border-white/5 bg-ink-900/95 backdrop-blur-xl md:hidden">
        <div className="grid h-16 grid-cols-5">
          {NAV.map((n) => (
            <NavLink
              key={n.to}
              to={n.to}
              end={n.to === '/'}
              className={({ isActive }) => cx('flex flex-col items-center justify-center gap-0.5 text-[10px] font-medium transition', isActive ? 'text-accent' : 'text-slate-500')}
            >
              {n.icon}
              {n.label}
            </NavLink>
          ))}
        </div>
      </nav>
    </div>
  );
}

export default function App() {
  return (
    <HashRouter>
      <AuthProvider>
        <TrackerProvider>
          <Shell />
        </TrackerProvider>
      </AuthProvider>
    </HashRouter>
  );
}
