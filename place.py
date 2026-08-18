import requests

API_KEY = ""

def get_nearby_places(lat, lng):
    url = "https://places.googleapis.com/v1/places:searchText"

    headers = {
        "Content-Type": "application/json",
        "X-Goog-Api-Key": API_KEY,
        "X-Goog-FieldMask": "*"
    }

    body = {
        "textQuery": "eye hospital",
        "maxResultCount": 50,
        "locationBias": {
            "circle": {
                "center": {
                    "latitude": lat,
                    "longitude": lng
                },
                "radius": 20000.0
            }
        }
    }

    response = requests.post(url, json=body, headers=headers)
    data = response.json()

    places = []

    for p in data.get("places", []):
        places.append({
            "name": p["displayName"]["text"],
            "lat": p["location"]["latitude"],
            "lng": p["location"]["longitude"]
        })

    return response.json()
