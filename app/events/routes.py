from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from flask_login import login_required, current_user
from datetime import datetime, timezone
from ..extensions import db
from ..models import Event

events_bp = Blueprint("events", __name__, url_prefix="/events")

@events_bp.route("")
@login_required
def list_events():
    items = Event.query.filter_by(user_id=current_user.id).order_by(Event.datetime_utc.asc()).all()
    return render_template("events.html", events=items)

@events_bp.route("/new", methods=["GET", "POST"])
@login_required
def new_event():
    if request.method == "POST":
        title = request.form.get("title","").strip()
        lat = float(request.form.get("lat"))
        lon = float(request.form.get("lon"))
        dt_iso = request.form.get("datetime_utc")  # 2025-10-04T18:00
        if not (title and dt_iso):
            flash("Faltan datos", "error"); return redirect(url_for("events.new_event"))
        dt = datetime.fromisoformat(dt_iso)
        dt = dt.replace(tzinfo=timezone.utc)  # guardar como UTC
        e = Event(user_id=current_user.id, title=title, latitude=lat, longitude=lon, datetime_utc=dt)
        db.session.add(e); db.session.commit()
        flash("Evento creado", "success")
        return redirect(url_for("events.list_events"))
    # GET: muestra formulario
    return render_template("event_form.html")

@events_bp.route("/pick-location")
@login_required
def pick_location():
    # 3.2
    return render_template("location_picker.html")
