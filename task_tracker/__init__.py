import os

from flask import Flask
from .extensions import db, migrate
from .routes import bp
from dotenv import load_dotenv

load_dotenv()

from .config import ( 
    Config, 
    DevelopmentConfig, 
    TestingConfig, 
)

def create_app(config_name="development"):
    app = Flask(__name__)
    config_map = {
        "development": DevelopmentConfig,
        "testing": TestingConfig
       }

    config_class = config_map.get(config_name, Config)
    app.config.from_object(config_class)
    print("DB URL at runtime:", app.config["SQLALCHEMY_DATABASE_URI"])
    db.init_app(app)
    migrate.init_app(app, db)
    app.register_blueprint(bp)

    return app 