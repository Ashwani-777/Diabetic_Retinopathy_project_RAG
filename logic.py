from place import get_nearby_places
from distance_matrix import get_distance

def find_nearest_hospitals(lat, lng):

    if lat is None or lng is None:
        return {"error": "Invalid coordinates"}

    data = get_nearby_places(lat, lng)

    places = data.get("places", [])

    if not places:
        return {"error": "No hospitals found"}

    hospitals = []

    for p in places:
        h_lat = p["location"]["latitude"]
        h_lng = p["location"]["longitude"]

        # 🔥 Distance calculate
        distance_data = get_distance(lat, lng, h_lat, h_lng)

        try:
            distance_text = distance_data["rows"][0]["elements"][0]["distance"]["text"]
        except:
            distance_text = "N/A"
        
        

        hospitals.append({
            "name": p["displayName"]["text"],
            "address": p.get("formattedAddress", "N/A"),
            "lat": h_lat,
            "lng": h_lng,
            "distance": distance_text
        })

    return hospitals