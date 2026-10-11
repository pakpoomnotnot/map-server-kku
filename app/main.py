from config.settings import RAIN_MODELS
from ingest.fetcher import list_csv_files
from ingest.loader import load_csv

def main():
    print("Starting rain forecast ingestion")

    for model in RAIN_MODELS:
        print(f"\nModel {model['timestep']} {model['resolution']} {model['forecast_horizon']}")

        files = list_csv_files(model["base_url"])
        for f in files:
            try:
                load_csv(model, f)
                print(f"[OK] {f}")
            except Exception:
                pass

if __name__ == "__main__":
    main()
