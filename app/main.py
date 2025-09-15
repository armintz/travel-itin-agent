# ensure repo root is on the import path when running from app/
import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import streamlit as st
import folium
from folium.plugins import MarkerCluster
from datetime import datetime
from core.ingest import read_csv
from core.geocode import geocode_pois
from core.schemas import UserPrefs
from core.rank import rank_pois
from core.route import greedy_order
from core.itinerary import build_itinerary

st.set_page_config(page_title="Travel Itinerary Agent", layout="wide")
st.title("Travel Itinerary Agent (OSRM + OSM)")

with st.sidebar:
    st.header("Preferences")
    days = st.number_input("Days", 1, 14, 4)
    start_time = st.time_input("Start time", value=datetime.strptime("09:00","%H:%M").time())
    end_time   = st.time_input("End time", value=datetime.strptime("18:00","%H:%M").time())
    pace = st.selectbox("Pace", ["slower","normal","fast"])
    transit_mode = st.selectbox("Transit mode", ["walk","transit","car"])
    interests = st.multiselect("Interests", ["landmark","art","food","spa"], default=["landmark","food"])
    use_osrm = st.checkbox("Use local OSRM server", value=False)
    osrm_url = st.text_input("OSRM URL", value="http://localhost:5000")

prefs = UserPrefs(
    days=days, start_time=start_time, end_time=end_time,
    pace=pace, transit_mode=transit_mode,
    interests={k:1.0 for k in interests}
)

st.subheader("1) Upload POIs (CSV)")
uploaded = st.file_uploader("CSV with columns: name,address,notes,category", type=["csv"])
if uploaded:
    pois = read_csv(uploaded)
    with st.spinner("Geocoding..."):
        pois = geocode_pois(pois)

    ranked = rank_pois(pois, prefs)
    st.success(f"Loaded {len(ranked)} geocoded POIs.")

    ordered = [p for p,_ in ranked][:20]
    itinerary_order = greedy_order(ordered, use_osrm=use_osrm, osrm_url=osrm_url if use_osrm else None)

    start_date = datetime.now()
    day_plans = build_itinerary(itinerary_order, prefs, start_date)

    # Map
    if ordered:
        m = folium.Map(location=[ordered[0].lat, ordered[0].lng], zoom_start=13)
        mc = MarkerCluster().add_to(m)
        for idx, (p, tmin) in enumerate(itinerary_order, start=1):
            folium.Marker([p.lat, p.lng], popup=f"{idx}. {p.name} ({tmin} min from prev)").add_to(mc)
        st.subheader("2) Map Preview")
        st.components.v1.html(m._repr_html_(), height=500)

    # Table
    st.subheader("3) Itinerary")
    for d in day_plans:
        st.markdown(f"### {d.date.strftime('%Y-%m-%d')}")
        rows = []
        for b in d.blocks:
            poi = next(p for p,_ in ranked if p.id==b.poi_id)
            rows.append({
                "POI": poi.name,
                "Start": b.start.strftime("%H:%M"),
                "End": b.end.strftime("%H:%M"),
                "Transit from prev (min)": b.transit_from_prev_min,
                "Notes": poi.notes or "",
            })
        st.dataframe(rows, use_container_width=True)
else:
    st.info("Upload a CSV (see sample in `data/samples/central_europe.csv`).")
