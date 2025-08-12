import random

def simulate_radar(hour:int):
    count = random.choices([0,1,2], weights=[0.4,0.45,0.15])[0]
    out = []
    for _ in range(count):
        out.append({
            "type":"obstacle",
            "distance": round(random.uniform(5,200),1),
            "bearing": round(random.uniform(0,359),1),
            "confidence": round(random.uniform(0.4,0.99),2)
        })
    return out

def simulate_sonar(hour:int):
    if random.random() < 0.3:
        return {"distance": round(random.uniform(2,50),1), "bearing": round(random.uniform(0,359),1), "confidence": round(random.uniform(0.6,0.99),2)}
    return None

def simulate_camera(hour:int):
    roll = random.random()
    if roll < 0.15:
        return {"label":"wave", "severity": random.choice(["low","medium","high"]), "direction": round(random.uniform(0,359),1)}
    if roll < 0.25:
        return {"label":"boat", "distance": round(random.uniform(20,300),1), "direction": round(random.uniform(0,359),1)}
    return {"label":"clear"}

def fuse_sensors(radar, sonar, camera):
    if camera and camera.get("label") == "wave":
        severity = camera.get("severity", "medium")
        return {"obstacle":"wave", "severity":severity, "direction": camera.get("direction",0)}
    if sonar:
        if sonar["distance"] < 10:
            return {"obstacle":"underwater", "severity":"high", "direction": sonar["bearing"]}
        else:
            return {"obstacle":"underwater", "severity":"medium", "direction": sonar["bearing"]}
    if len(radar) >= 2:
        avg_bearing = sum([r["bearing"] for r in radar]) / len(radar)
        return {"obstacle":"cluster", "severity":"medium", "direction": round(avg_bearing,1)}
    return {"obstacle":"none"}
