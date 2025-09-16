from typing import Iterable, Optional
from .schemas import POI
from .geocode_cache import load_cache, save_cache

# SSL / HTTP
import ssl, certifi
from geopy.geocoders import Nominatim
from geopy.extra.rate_limiter import RateLimiter

# Optional fallback
try:
    from geopy.geocoders import Photon
    _has_photon = True
except Exception:
    _has_photon = False

def _make_ssl_context():
    # Force requests to use certifi’s CA bundle
    return ssl.create_default_context(cafile=certifi.where())

def _nominatim_geocoder():
    # Respect Nominatim: unique user_agent required
    return Nominatim(
        user_agent="travel-itin-agent/0.1 (github.com/armintz/travel-itin-agent)",
        ssl_context=_make_ssl_context(),
        scheme="https", timeout=10
    )

def _photon_geocoder():
    # Photon is OSM-based; good fallback if Nominatim has SSL/rate issues
    return Photon(
        user_agent="travel-itin-agent/0.1 (github.com/armintz/travel-itin-agent)",
        ssl_context=_make_ssl_context(), timeout=10
    )

def geocode_pois(pois: Iterable[POI]) -> list[POI]:
    cache = load_cache()

    geocode_primary = RateLimiter(_nominatim_geocoder().geocode, min_delay_seconds=1)
    geocode_fallback = None
    if _has_photon:
        geocode_fallback = RateLimiter(_photon_geocoder().geocode, min_delay_seconds=1)

    out = []
    for p in pois:
        if p.lat and p.lng:
            p.lat, p.lng = cache[query]
            out.append(p); continue

        query = p.address or p.name
        loc = None
        # Try primary (Nominatim)
        try:
            loc = geocode_primary(query)
        except Exception as e:
            print(f"[geocode] Nominatim error for '{query}': {e}")

        # Fallback (Photon) if needed
        if not loc and geocode_fallback:
            try:
                loc = geocode_fallback(query)
            except Exception as e:
                print(f"[geocode] Photon error for '{query}': {e}")

        if loc:
            p.lat = float(loc.latitude); p.lng = float(loc.longitude)
            cache[query] = [p.lat, p.lng]

        else:
            # Leave zeros if everything failed; app will skip un-geocoded rows
            print(f"[geocode] Could not geocode: '{query}'")
        out.append(p)
    save_cache(cache)
    return out
