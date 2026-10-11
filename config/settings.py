# config/settings.py
import os

from dotenv import load_dotenv

load_dotenv()

SUPABASE_URL = os.environ["SUPABASE_URL"]
SUPABASE_KEY = os.environ["SUPABASE_KEY"]
DATA_BASE_URL = os.getenv("DATA_BASE_URL", "http://10.101.111.123:8080/transfer_data").rstrip("/")

RAIN_MODELS = [
    {
        "base_url": f"{DATA_BASE_URL}/rain/1hr_2km_f48hr/",
        "timestep": "1hr",
        "resolution": "2km",
        "forecast_horizon": "f48hr",
    },
    {
        "base_url": f"{DATA_BASE_URL}/rain/1hr_3km_f72hr/",
        "timestep": "1hr",
        "resolution": "3km",
        "forecast_horizon": "f72hr",
    },
    {
        "base_url": f"{DATA_BASE_URL}/rain/3hr_9km_f10day/",
        "timestep": "3hr",
        "resolution": "9km",
        "forecast_horizon": "f10day",
    },
]
