from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from db import get_pitcher_id, get_pitch_summary

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins = ["*"],
    allow_credentials = ["*"],
    allow_methods = ["*"],
    allow_headers = ["*"]
)

PITCHERS = {
    "logan_webb": "Logan Webb",
    "carlos_rodon": "Carlos Rodón",
    "garrett_crochet": "Garrett Crochet",
    "zac_gallen": "Zac Gallen",
    "max_fried": "Max Fried",
    "jake_irvin": "Jake Irvin",
    "mackenzie_gore": "MacKenzie Gore",
    "brad_lord": "Brad Lord",
    "jose_ferrer": "Jose A. Ferrer",
    "matt_waldron": "Matt Waldron",
}

@app.get("/pitchers")
def list_pitchers():
    return PITCHERS #in case data needs to be fetched from backend

@app.get("/summary/{pitcher_key}")
def summary(pitcher_key:str):
    if pitcher_key not in PITCHERS:
        return {"error": "Pitcher not recognized"}
    
    name = PITCHERS[pitcher_key]
    pitcher_id = get_pitcher_id(name)

    if pitcher_id is None:
        return {"error": f"No pitcher found with name {name}"}
    
    summary_data = get_pitch_summary(pitcher_id)
    return summary_data

