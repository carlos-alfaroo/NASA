from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from ..extensions import db
from ..models import UserLocation

user_bp = Blueprint("user", __name__, url_prefix="/user")

@user_bp.route("/app-location", methods=["GET","POST"])
@login_required
def app_location():
    # 4.1
    if request.method == "POST":
        lat = float(request.form.get("lat"))
        lon = float(request.form.get("lon"))
        loc = UserLocation.query.filter_by(user_id=current_user.id).first()
        if not loc:
            loc = UserLocation(user_id=current_user.id, latitude=lat, longitude=lon)
            db.session.add(loc)
        else:
            loc.latitude, loc.longitude = lat, lon
        db.session.commit()
        flash("Ubicación de la app guardada", "success")
        return redirect(url_for("weather.main"))
    loc = UserLocation.query.filter_by(user_id=current_user.id).first()
    return render_template("app_location.html", location=loc)

@user_bp.route("/api/location", methods=["GET"])
@login_required
def get_location():
    loc = UserLocation.query.filter_by(user_id=current_user.id).first()
    if not loc:
        return jsonify({"location": None})
    return jsonify({"location": {"lat": loc.latitude, "lon": loc.longitude}})
