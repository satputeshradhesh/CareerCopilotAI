from pathlib import Path
from dotenv import load_dotenv
import os

BASE_DIR = Path(__file__).resolve().parents[2]

load_dotenv(BASE_DIR / ".env")

PROJECT_NAME = "CareerCopilot AI"

VERSION = "0.1.0"

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "sqlite:///careercopilot.db"
)

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN", "")

TELEGRAM_CHAT_ID = os.getenv("TELEGRAM_CHAT_ID", "")

JOB_SEARCH_INTERVAL = 3

REPORT_TIME = "08:00"