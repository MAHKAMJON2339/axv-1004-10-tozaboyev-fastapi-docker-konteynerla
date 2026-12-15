# Loyiha: FastAPI + Docker Konteynerlashtirilgan Vazifalar (TaskFlow) API
# Muallif: Tozaboyev Eldorbek Xamid o'g'li (1004-guruh, 10-sinf)
import os
from pathlib import Path

APP_NAME = os.getenv("APP_NAME", "FastAPI + Docker Konteynerlashtirilgan Vazifalar (TaskFlow) API")
APP_AUTHOR = "Tozaboyev Eldorbek Xamid o'g'li"
DATA_DIR = Path(os.getenv("DATA_DIR", "data"))
DATA_DIR.mkdir(parents=True, exist_ok=True)
DB_PATH = DATA_DIR / "tasks.db"
