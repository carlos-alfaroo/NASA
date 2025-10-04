import requests
from datetime import datetime

BASE_URL = "https://power.larc.nasa.gov/api/temporal"
DEFAULT_PARS = ["T2M", "T2M_MAX", "T2M_MIN", "RH2M", "WS10M", "PRECTOT"]

def hourly_point(lat, lon, yyyymmdd, parameters=None, community="ag"):
    parameters = parameters or DEFAULT_PARS
    params = {
        "parameters": ",".join(parameters),
        "community": community,
        "latitude": lat,
        "longitude": lon,
        "start": yyyymmdd,
        "end": yyyymmdd,
        "format": "JSON",
    }
    r = requests.get(f"{BASE_URL}/hourly/point", params=params, timeout=30)
    r.raise_for_status()
    return r.json()

def daily_point(lat, lon, start, end, parameters=None, community="ag"):
    parameters = parameters or DEFAULT_PARS
    params = {
        "parameters": ",".join(parameters),
        "community": community,
        "latitude": lat,
        "longitude": lon,
        "start": start,
        "end": end,
        "format": "JSON",
    }
    r = requests.get(f"{BASE_URL}/daily/point", params=params, timeout=30)
    r.raise_for_status()
    return r.json()

def latest(power_json, key):
    try:
        data = power_json["properties"]["parameter"][key]
        last_key = sorted(data.keys())[-1]  # YYYYMMDDHH
        return {"timestamp": last_key, "value": data[last_key]}
    except Exception:
        return None
