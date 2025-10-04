from flask import Blueprint, render_template, request, jsonify
from flask_login import login_required, current_user
from datetime import datetime
from ..services import nasa_power
from ..models import UserLocation

weather_bp = Blueprint("weather", __name__, url_prefix="")

def greet(dt: datetime):
    h = dt.hour
    if 5 <= h < 12: return "Buenos días"
    if 12 <= h < 19: return "Buenas tardes"
    return "Buenas noches"

@weather_bp.route("/main")
@login_required
def main():
    # 2.main
    return render_template("main.html")

@weather_bp.route("/daily")
@login_required
def daily():
    # 4.daily notice
    return render_template("daily.html")

@weather_bp.route("/api/weather/summary", methods=["POST"])
@login_required
def weather_summary():
    # usado por main (gif) y daily (avisos)
    lat = float(request.form.get("lat"))
    lon = float(request.form.get("lon"))
    today = datetime.utcnow().strftime("%Y%m%d")
    data = nasa_power.hourly_point(lat, lon, today)
    t = nasa_power.latest(data, "T2M") or {"value": None}
    rh = nasa_power.latest(data, "RH2M") or {"value": None}
    ws = nasa_power.latest(data, "WS10M") or {"value": None}
    pr = nasa_power.latest(data, "PRECTOT") or {"value": None}
    state = "soleado"
    if pr["value"] and pr["value"] > 0.1: state = "lluvia"
    elif ws["value"] and ws["value"] >= 8: state = "viento"
    elif rh["value"] and rh["value"] >= 80: state = "nublado"
    return jsonify({
        "greeting": greet(datetime.now()),
        "state": state,
        "latest": {"T2M": t, "RH2M": rh, "WS10M": ws, "PRECTOT": pr},
        "date": today
    })

@weather_bp.route("/api/weather/current", methods=["POST"])
@login_required
def weather_current():
    lat = float(request.form.get("lat"))
    lon = float(request.form.get("lon"))
    today = datetime.utcnow().strftime("%Y%m%d")
    data = nasa_power.hourly_point(lat, lon, today)
    return jsonify({"parameters": data.get("properties",{}).get("parameter",{}), "date": today})
