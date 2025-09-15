from pydantic import BaseModel
from typing import List, Dict, Optional
from datetime import time, datetime

class POI(BaseModel):
    id: str
    name: str
    lat: float
    lng: float
    source: str = "csv"
    address: Optional[str] = None
    rating: Optional[float] = None
    price_level: Optional[int] = None
    categories: List[str] = []
    open_hours: Dict[str, List[str]] = {}  # e.g., {"Mon": ["09:00-18:00"]}
    url: Optional[str] = None
    notes: Optional[str] = None
    city: Optional[str] = None
    country: Optional[str] = None

class UserPrefs(BaseModel):
    days: int = 3
    start_time: time = time(9, 0)
    end_time: time = time(18, 0)
    pace: str = "normal"  # slower|normal|fast
    transit_mode: str = "walk"  # walk|transit|car
    interests: Dict[str, float] = {}  # e.g., {"art":1.0,"food":0.8,"landmark":0.9}

class VisitBlock(BaseModel):
    poi_id: str
    start: datetime
    end: datetime
    transit_from_prev_min: int = 0
    notes: Optional[str] = None

class DayPlan(BaseModel):
    date: datetime
    blocks: List[VisitBlock] = []

class Itinerary(BaseModel):
    days: List[DayPlan]