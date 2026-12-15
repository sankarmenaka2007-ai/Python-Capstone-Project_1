import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "change-this-in-production")
    API_KEY = os.environ.get("API_KEY", "my-secret-key")
    DATABASE = os.environ.get("DATABASE_PATH", os.path.join(BASE_DIR, "students.db"))
    DEBUG = os.environ.get("FLASK_DEBUG", "1") == "1"
