import pandas as pd
import hashlib
from .schemas import POI

def _mk_id(name: str, address: str) -> str:
    return hashlib.sha1(f"{name}|{address}".encode()).hexdigest()[:12]

def read_csv(path_or_buffer) -> list[POI]:
    df = pd.read_csv(path_or_buffer)
    rows = []
    for _, r in df.iterrows():
        name = str(r.get("name","")).strip()
        addr = str(r.get("address","")).strip()
        cat  = str(r.get("category","")).strip().lower()
        notes= str(r.get("notes","")).strip()
        rows.append(POI(
            id=_mk_id(name, addr or name),
            name=name,
            address=addr or None,
            categories=[c.strip() for c in cat.split(",") if c.strip()] if cat else [],
            notes=notes or None,
            lat=0.0, lng=0.0  # will be filled by geocode
        ))
    return rows
