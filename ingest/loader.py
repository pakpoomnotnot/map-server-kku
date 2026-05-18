import pandas as pd
from db.supabase_client import supabase
from ingest.parser import parse_run_time

def load_csv(model: dict, filename: str):
    run_time = parse_run_time(filename)

    # insert run
    run_res = supabase.table("rain_forecast_run").insert({ 
        "timestep": model["timestep"],
        "resolution": model["resolution"],
        "forecast_horizon": model["forecast_horizon"],
        "run_time": run_time.isoformat(),
        "source_path": model["base_url"],
        "file_name": filename,
    }).execute()

    run_id = run_res.data[0]["id"]

    df = pd.read_csv(model["base_url"] + filename)
    df["datetime"] = pd.to_datetime(df["datetime"])

    records = []
    for _, row in df.iterrows():
        for station in df.columns[1:]:
            records.append({
                "run_id": run_id,
                "forecast_datetime": row["datetime"].isoformat(),
                "station_code": station,
                "rainfall_mm": float(row[station]),
            })

    # insert values (batch)
    supabase.table("rain_forecast_value").insert(records).execute()
