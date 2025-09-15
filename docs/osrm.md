# OSRM with Docker (Europe extracts)

## 1) Download a country extract (Geofabrik)
mkdir -p osrm-data && cd osrm-data
wget https://download.geofabrik.de/europe/austria-latest.osm.pbf

## 2) Prepare extract
docker pull osrm/osrm-backend
docker run -t -v "$(pwd)":/data osrm/osrm-backend osrm-extract -p /opt/osrm/profiles/car.lua /data/austria-latest.osm.pbf
docker run -t -v "$(pwd)":/data osrm/osrm-backend osrm-partition /data/austria-latest.osrm
docker run -t -v "$(pwd)":/data osrm/osrm-backend osrm-customize /data/austria-latest.osrm

## 3) Run the server
docker run -it -p 5000:5000 -v "$(pwd)":/data osrm/osrm-backend osrm-routed --algorithm mld /data/austria-latest.osrm

# Server at http://localhost:5000 (endpoints: /route, /table, /nearest)