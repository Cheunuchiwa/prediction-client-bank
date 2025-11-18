from fastapi import FastAPI,HTTPException
import joblib
from pydantic import BaseModel
import logging
import os
from dotenv import load_dotenv
import numpy as np
import pandas as pd
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
model=None
app=FastAPI()
load_dotenv()
@app.on_event("startup")
async def load_model():
    try:
        global model
        model_path=os.getenv("MODEL_PATH","model_finale.pkl")
        model=joblib.load(model_path)
    except Exception  as e  :
        logging.error(f"l erreur {e}")
@app.get("/")
def Homme():
    return FileResponse('front.html')

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # ou ton domaine frontend
    allow_methods=["*"],
    allow_headers=["*"],
)
class Client(BaseModel):
    age: int
    job: str
    marital: str
    education: str
    default: str
    housing: str
    loan: str
    contact: str
    month: str
    day_of_week: str
    duration: int
    poutcome: str
    emp_var_rate: float
    cons_price_idx: float
    cons_conf_idx: float
    euribor3m: float
    nr_employed: float
    campaign_log: float
    contact_before: int
    has_previous: int

@app.post("/predict/")
async def predire(data:Client):
    df= pd.DataFrame([{
    "age": data.age,
    "job": data.job,
    "marital": data.marital,
    "education": data.education,
    "default": data.default,
    "housing": data.housing,
    "loan": data.loan,
    "contact": data.contact,
    "month": data.month,
    "day_of_week": data.day_of_week,
    "duration": data.duration,
    "poutcome": data.poutcome,
    "emp.var.rate": data.emp_var_rate,
    "cons.price.idx": data.cons_price_idx,
    "cons.conf.idx": data.cons_conf_idx,
    "euribor3m": data.euribor3m,
    "nr.employed": data.nr_employed,
    "campaign_log": data.campaign_log,
    "contact_before": data.contact_before,
    "has_previous": data.has_previous
}])
    if model is None :
        logging.error("le model n a pas été chargé")
        raise HTTPException(status_code=503,detail="model not loaded please")
    y_pred=model.predict(df)
    return{"prediction ":y_pred[0]}


