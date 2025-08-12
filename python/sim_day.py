import os, random, math
from datetime import datetime
from utils import now_iso, save_json
from sensors import simulate_radar, simulate_sonar, simulate_camera, fuse_sensors
from energy import EnergyState

LOG_DIR = "../logs"
if not os.path.exists(LOG_DIR):
    os.makedirs(LOG_DIR)

def fake_gps_step(lat, lon, heading, speed_kmh=5.0):
    d_km = speed_kmh
    lat += (d_km/111.0) * math.cos(math.radians(heading))
    lon += (d_km/111.0) * math.sin(math.radians(heading)) / max(0.1, math.cos(math.radians(lat)))
    lat += random.uniform(-0.001,0.001)
    lon += random.uniform(-0.001,0.001)
    heading = (heading + random.uniform(-5,5)) % 360
    return round(lat,6), round(lon,6), round(heading,1)

def CheckRouteDeviation(current_lat, current_lon, planned_lat, planned_lon):
    dlat = (current_lat - planned_lat) * 111.0
    dlon = (current_lon - planned_lon) * 111.0
    dist = (dlat**2 + dlon**2)**0.5
    return dist

def run_24h_sim(initial_lat=36.0, initial_lon=29.0):
    energy = EnergyState(battery_capacity_wh=1500, soc=0.8)
    lat, lon, heading = initial_lat, initial_lon, 90.0
    planned_lat, planned_lon = initial_lat + 0.2, initial_lon
    logs = []
    for hour in range(24):
        radar = simulate_radar(hour)
        sonar = simulate_sonar(hour)
        camera = simulate_camera(hour)
        fusion = fuse_sensors(radar, sonar, camera)
        energy_info = energy.UpdateEnergyState(hour, consumption_wh=30 if energy.mode=="normal" else 12)
        lat, lon, heading = fake_gps_step(lat, lon, heading, speed_kmh=5.0)
        deviation_km = CheckRouteDeviation(lat, lon, planned_lat, planned_lon)
        route_alert = deviation_km > 0.05
        entry = {
            "timestamp": now_iso(),
            "hour": hour,
            "gps":{"lat":lat,"lon":lon,"heading":heading},
            "fusion":fusion,
            "energy":energy_info,
            "route_deviation_km": round(deviation_km,4),
            "route_alert": route_alert
        }
        logs.append(entry)
    fname = os.path.join(LOG_DIR, f"run_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}.json")
    save_json(fname, logs)
    print("Saved log:", fname)
    return fname

if __name__ == "__main__":
    run_24h_sim()
