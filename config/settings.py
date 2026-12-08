import os
from dotenv import load_dotenv

load_dotenv()
BASE_URL = os.getenv("BASE_URL", "https://airportgap.com/api").rstrip("/")
API_EMAIL = os.getenv("AIRPORT_GAP_EMAIL", "")
API_PASSWORD = os.getenv("AIRPORT_GAP_PASSWORD", "")
API_TIMEOUT = int(os.getenv("API_TIMEOUT", "20"))
