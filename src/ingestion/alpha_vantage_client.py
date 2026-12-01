from pathlib import Path
import os
import requests
from dotenv import load_dotenv

import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[2]

load_dotenv(PROJECT_ROOT / ".env")

API_KEY = os.getenv("ALPHA_VANTAGE_API_KEY")