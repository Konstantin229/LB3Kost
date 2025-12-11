from flask import Flask
from .models import init_storage

def create_app():
    app = Flask(__name__)
    app.config["SECRET_KEY"] = "change-me-in-prod"

    # Простое хранилище пользователей
    init_storage()

    from .routes import auth_bp
    app.register_blueprint(auth_bp)

    return app
