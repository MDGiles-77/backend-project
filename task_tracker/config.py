import os

class Config:
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URL")
    JWT_SECRET = os.environ.get("JWT_SECRET")
    JWT_ALGORITHM = "HS256"
    TOKEN_TTL_MINUTES = 60

class DevelopmentConfig(Config):
    SQLALCHEMY_DATABASE_URI = "sqlite:///dev.db"
    DEBUG = True
    JWT_SECRET = "dev-secret-change-me"
   
class TestingConfig(Config):
    TESTING = True

class DockerConfig(Config):
    DEBUG = False   
