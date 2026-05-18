from fastapi import FastAPI
from config.settings import RAIN_MODELS
from ingest.fetcher import list_csv_files
from ingest.loader import load_csv

app = FastAPI()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/ingest")
def run_ingest():
    results = []
    for model in RAIN_MODELS:
        files = list_csv_files(model["base_url"])
        for f in files:
            try:
                load_csv(model, f)
                results.append({"file": f, "status": "ok"})
            except Exception as e:
                results.append({"file": f, "status": "error", "detail": str(e)})
    return {"results": results}