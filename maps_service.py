import requests

API_KEY = "AIzaSyBYPb5NoBa4OgaNrKO_MTYKAfc6ifeKazI"

def get_route(origin, destination):
    url = "https://maps.googleapis.com/maps/api/directions/json"
    
    params = {
        "origin": origin,
        "destination": destination,
        "key": API_KEY
    }

    try:
        response = requests.get(url, params=params)
        data = response.json()

        # 🔥 STEP 1: Status check
        if data.get("status") != "OK":
            return {"error": data.get("status")}

        # 🔥 STEP 2: Extract useful info
        route = data["routes"][0]
        leg = route["legs"][0]

        distance = leg["distance"]["text"]
        duration = leg["duration"]["text"]

        polyline = route["overview_polyline"]["points"]

        return {
            "distance": distance,
            "duration": duration,
            "polyline": polyline
        }

    except Exception as e:
        return {"error": str(e)}