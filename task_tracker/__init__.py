import os

from flask import Flask
from .extensions import db
from flask_migrate import Migrate
from .routes import bp as main_bp
from dotenv import load_dotenv     
from .config import Config, DevelopmentConfig, TestingConfig, DockerConfig
from .tasks_blueprint import tasks_bp

migrate = Migrate()
load_dotenv()

def create_app(config_class=DevelopmentConfig):
    mode = os.environ.get("APP_CONFIG")
    if mode == "docker":
        config_class = DockerConfig
    app = Flask(__name__)
    app.config.from_object(config_class)
    
    print("DB URL at runtime:", app.config["SQLALCHEMY_DATABASE_URI"])
    
    db.init_app(app)
    migrate.init_app(app, db)
    
    from .models import User, Task
   
    app.register_blueprint(main_bp)
    app.register_blueprint(tasks_bp, url_prefix="/tasks")
    return app 

    