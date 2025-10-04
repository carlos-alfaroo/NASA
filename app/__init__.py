from flask import Flask, redirect, url_for
from .config import Config
from .extensions import db, migrate, login_manager
from .auth.routes import auth_bp
from .weather.routes import weather_bp
from .events.routes import events_bp
from .user.routes import user_bp
from .models import User

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    app.register_blueprint(auth_bp)
    app.register_blueprint(weather_bp)
    app.register_blueprint(events_bp)
    app.register_blueprint(user_bp)

    @app.route("/")
    def index():
        # Arranca con la animación 0.preview
        return redirect(url_for("auth.preview"))

    return app
