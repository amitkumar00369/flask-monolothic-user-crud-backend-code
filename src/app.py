from flask import Flask

from db.dbConfig import Config
from db.extent import db, migrate
from src.middleware.register import register_middleware
from src.routes.userRoutes import user_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)

    app.register_blueprint(user_bp, url_prefix="/api/user")

    register_middleware(app)

    return app
