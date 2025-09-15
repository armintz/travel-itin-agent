from geopy.geocoders import Nominatim
from geopy.extra.rate_limiter import RateLimiter
from typing import Iterable
from .schemas import POI

def geocode_pois(pois: Iterable[POI]) -> list[POI]:
    geolocator = Nominatim(user_agent="travel-itin-agent")
    geocode = RateLimiter(geolocator.geocode, min_delay_seconds=1)  # be polite to OSM
    out = []
    for p in pois:
        if p.lat and p.lng:
            out.append(p); continue
        q = p.address or p.name
        loc = geocode(q)
        if loc:
            p.lat = float(loc.latitude)
            p.lng = float(loc.longitude)
        out.append(p)
    return out
