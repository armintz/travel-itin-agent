from datetime import datetime, timedelta
from typing import List, Tuple
from .schemas import POI, UserPrefs, DayPlan, VisitBlock

def build_itinerary(pois_in_order: List[Tuple[POI,int]], prefs: UserPrefs, start_date: datetime) -> List[DayPlan]:
    VISIT_MIN = 60  # MVP: 1 hour per POI
    days = []
    day_start = datetime.combine(start_date.date(), prefs.start_time)
    day_end   = datetime.combine(start_date.date(), prefs.end_time)
    cur_start = day_start
    blocks = []
    for i, (poi, transit_min) in enumerate(pois_in_order):
        cur_start += timedelta(minutes=transit_min)
        end = cur_start + timedelta(minutes=VISIT_MIN)
        if end > day_end or (i==0 and cur_start < day_start):
            days.append(DayPlan(date=day_start, blocks=blocks))
            day_start = day_start + timedelta(days=1)
            day_end   = day_end + timedelta(days=1)
            cur_start = day_start
            blocks = []
            end = cur_start + timedelta(minutes=VISIT_MIN)
        blocks.append(VisitBlock(
            poi_id=poi.id, start=cur_start, end=end, transit_from_prev_min=transit_min
        ))
        cur_start = end
    if blocks:
        days.append(DayPlan(date=day_start, blocks=blocks))
    return days[:prefs.days]
