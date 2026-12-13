/**
 * Route map. Uses Google Maps when an API key is configured and the API loads; otherwise
 * (or on load/auth failure) renders a dependency-free SVG route view.
 */
import { useEffect, useState } from 'react';
import { getMapsError, hasMapsKey, isMapsReady, loadGoogleMaps, onMapsError } from '../../lib/maps/loader';
import FallbackRouteMap from './FallbackRouteMap';
import GoogleRouteMap from './GoogleRouteMap';
import type { RouteMapProps } from './RouteMap.types';

export type { RouteMapProps } from './RouteMap.types';

export interface RouteMapExtraProps {
  /** Called when following turns off (user dragged the map) or on (Re-centre pressed). */
  onFollowChange?: (following: boolean) => void;
  /** Show the "add a Google Maps key" notice in fallback mode. Default true. */
  showNotice?: boolean;
}

type Status = 'nokey' | 'loading' | 'ready' | 'error';

function initialStatus(): Status {
  if (!hasMapsKey()) return 'nokey';
  if (getMapsError()) return 'error';
  return isMapsReady() ? 'ready' : 'loading';
}

export default function RouteMap(props: RouteMapProps & RouteMapExtraProps) {
  const [status, setStatus] = useState<Status>(initialStatus);
  const keyed = status !== 'nokey';

  useEffect(() => {
    if (!keyed) return;
    let alive = true;
    loadGoogleMaps().then(
      () => alive && setStatus('ready'),
      () => alive && setStatus('error'),
    );
    const off = onMapsError(() => alive && setStatus('error'));
    return () => {
      alive = false;
      off();
    };
  }, [keyed]);

  const { showNotice = true, ...rest } = props;

  if (status === 'ready') return <GoogleRouteMap {...rest} />;
  if (status === 'loading') {
    return (
      <div className={`relative min-h-[12rem] overflow-hidden bg-ink-900 ${props.className ?? ''}`}>
        <div className="absolute inset-0 flex items-center justify-center gap-2 text-sm text-slate-500">
          <span className="h-4 w-4 animate-spin rounded-full border-2 border-slate-600 border-t-accent" />
          Loading map…
        </div>
      </div>
    );
  }
  const { onFollowChange: _ignored, ...fallbackProps } = rest;
  void _ignored;
  return <FallbackRouteMap {...fallbackProps} reason={showNotice ? (status === 'error' ? 'error' : 'no-key') : null} />;
}
