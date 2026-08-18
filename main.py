from fastapi import FastAPI
from pydantic import BaseModel
from logic import find_nearest_hospitals
from maps_service import get_route

app = FastAPI()

# 🔥 Model for incoming data
class Location(BaseModel):
    lat: float
    lon: float   # frontend me tu "lon" bhej raha hai

@app.get("/")
def home():
    return {"message": "API working 🔥"}

@app.post("/nearest-hospitals")
def get_hospitals(location: Location):
    return find_nearest_hospitals(location.lat, location.lon)

# 🔥 NEW ROUTE API
@app.get("/route")
def get_route_api(
    origin_lat: float,
    origin_lng: float,
    dest_lat: float,
    dest_lng: float
):
    
    # convert into string format (Google ko yahi chahiye)
    origin = f"{origin_lat},{origin_lng}"
    destination = f"{dest_lat},{dest_lng}"

    route_data = get_route(origin, destination)

    return route_data