import math, requests
from typing import List, Tuple
from .schemas import POI

def haversine_minutes(a: Tuple[float,float], b: Tuple[float,float], km_per_h=4.0) -> int:
    R = 6371.0
    import math
    lat1, lon1 = math.radians(a[0]), math.radians(a[1])
    lat2, lon2 = math.radians(b[0]), math.radians(b[1])
    dlat, dlon = lat2-lat1, lon2-lon1
    h = math.sin(dlat/2)**2 + math.cos(lat1)*math.cos(lat2)*math.sin(dlon/2)**2
    km = 2*R*math.asin(math.sqrt(h))
    hours = km / km_per_h
    return int(round(hours*60))

def osrm_minutes(a: Tuple[float,float], b: Tuple[float,float], base_url="http://localhost:5000") -> int:
    try:
        url = f"{base_url}/route/v1/foot/{a[1]},{a[0]};{b[1]},{b[0]}?overview=false"
        r = requests.get(url, timeout=5)
        r.raise_for_status()
        data = r.json()
        seconds = data["routes"][0]["duration"]
        return int(round(seconds/60))
    except Exception:
        return haversine_minutes(a,b)

def greedy_order(pois: List[POI], use_osrm=False, osrm_url=None) -> List[Tuple[POI,int]]:
    if not pois: return []
    unvisited = pois[:]
    curr = unvisited.pop(0)
    order = [ (curr, 0) ]
    while unvisited:
        best = None
        best_t = 10**9
        for p in unvisited:
            t = osrm_minutes((curr.lat,curr.lng), (p.lat,p.lng), osrm_url) if use_osrm else \
                haversine_minutes((curr.lat,curr.lng), (p.lat,p.lng))
            if t < best_t:
                best, best_t = p, t
        unvisited.remove(best)
        order.append((best, best_t))
        curr = best
    return order
