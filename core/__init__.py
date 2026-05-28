from flask import Flask
from flask_login import LoginManager
from .config import Config
from .extensions import db, migrate
from user.routes import user_bp
from chunk.routes import chunk_bp
from user.models import User


login_manager = LoginManager()


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


def create_app():
    app = Flask(__name__, template_folder="../templates")
    app.config.from_object(Config)

    login_manager.init_app(app)
    login_manager.login_view = "users.login"

    db.init_app(app)
    migrate.init_app(app, db)

    app.register_blueprint(user_bp)
    app.register_blueprint(chunk_bp)

    return app