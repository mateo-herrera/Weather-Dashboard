from fastapi import FastAPI
import pandas as pd
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

# Allow React to connect (important!)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Root test route
@app.get("/")
def root():
    return {"message": "Weather API is running"}

# Daily weather from FASTAPI
@app.get("/daily")
def get_daily_weather():
    df = pd.read_csv("./Data/Daily_Weather_Data.csv")
    return df.to_dict(orient="records")

# # Hourly weather from FASTAPI
@app.get("/hourly")
def get_hourly_weather():
    df = pd.read_csv("./Data/Hourly_Weather_Data.csv")
    return df.to_dict(orient="records")


