import pickle
from pathlib import Path

import pandas as pd
from fastapi import FastAPI, HTTPException

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent.parent
DATASET_PATH = BASE_DIR / "Dataset" / "WA_Fn-UseC_-Telco-Customer-Churn.csv"
PIPELINE_PATH = BASE_DIR / "pipe" / "pipe.pkl"

@app.get("/")
def home():
    return "Welcome to Churn Predicator"


@app.get("/trainingsample")
def sample():
    try:
        df = pd.read_csv(DATASET_PATH)
        return df.sample(10).to_dict(orient="records")
    except Exception as exc:
        raise HTTPException(
            status_code=404,
            detail="Unable to load the training sample",
        ) from exc


with PIPELINE_PATH.open("rb") as f:
    pipe = pickle.load(f)
