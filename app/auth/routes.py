from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user
from ..extensions import db
from ..models import User

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/preview")
def preview():
    return render_template("preview.html")

@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email", "").lower().strip()
        password = request.form.get("password", "")
        user = User.query.filter_by(email=email).first()
        if not user or not user.check_password(password):
            flash("Credenciales inválidas", "error")
            return redirect(url_for("auth.login"))
        login_user(user)
        return redirect(url_for("weather.main"))
    return render_template("login.html")

@auth_bp.route("/register", methods=["GET","POST"])
def register():
    if request.method == "POST":
        name = request.form.get("name","").strip()
        email = request.form.get("email","").lower().strip()
        password = request.form.get("password","")
        if not (name and email and password):
            flash("Completa todos los campos", "error"); return redirect(url_for("auth.register"))
        if User.query.filter_by(email=email).first():
            flash("El email ya está registrado", "error"); return redirect(url_for("auth.register"))
        u = User(name=name, email=email)
        u.set_password(password)
        db.session.add(u); db.session.commit()
        flash("Registro exitoso. Inicia sesión.", "success")
        return redirect(url_for("auth.login"))
    return render_template("register.html")

@auth_bp.route("/logout")
@login_required
def logout():
    logout_user()
    return redirect(url_for("auth.login"))
