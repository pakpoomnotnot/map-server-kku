# config/settings.py

RAIN_MODELS = [
    {
        "base_url": "http://10.101.111.123:8080/transfer_data/rain/1hr_2km_f48hr/",
        "timestep": "1hr",
        "resolution": "2km",
        "forecast_horizon": "f48hr",
    },
    {
        "base_url": "http://10.101.111.123:8080/transfer_data/rain/1hr_3km_f72hr/",
        "timestep": "1hr",
        "resolution": "3km",
        "forecast_horizon": "f72hr",
    },
    {
        "base_url": "http://10.101.111.123:8080/transfer_data/rain/3hr_9km_f10day/",
        "timestep": "3hr",
        "resolution": "9km",
        "forecast_horizon": "f10day",
    },
]


SUPABASE_URL = "http://10.198.110.39:8000"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyAgCiAgICAicm9sZSI6ICJzZXJ2aWNlX3JvbGUiLAogICAgImlzcyI6ICJzdXBhYmFzZS1kZW1vIiwKICAgICJpYXQiOiAxNjQxNzY5MjAwLAogICAgImV4cCI6IDE3OTk1MzU2MDAKfQ.DaYlNEoUrrEn2Ig7tqibS-PHK5vgusbcbo7X36XVt4Q"
