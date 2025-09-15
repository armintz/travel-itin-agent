# Travel Itinerary Agent (OSRM + OSM + Hugging Face)

Plan better trips from your own Google Maps lists. Upload POIs (CSV/KML), set preferences (days, hours, pace), and get a ranked, hour-aware, routed itinerary with a friendly write-up.

## Features
- CSV/KML ingestion for POIs
- OSM/OSRM-based routing (no Google billing)
- Ranking by popularity, interests, proximity, and open-hours feasibility
- Streamlit UI + map preview (folium)
- Export (planned): .ics to Calendar and shareable map links

## Stack
Python, Streamlit, pandas, scikit-learn, geopy, OSRM (Docker), Hugging Face (transformers)

## Quickstart (coming soon)
- Create virtualenv
- `pip install -r requirements.txt`
- `streamlit run app/main.py`

## License
MIT