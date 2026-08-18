# import requests

# API_KEY = "AIzaSyBYPb5NoBa4OgaNrKO_MTYKAfc6ifeKazI"

# def geocode(address):

#     url = "https://maps.googleapis.com/maps/api/geocode/json"

#     params = {
#         "address": address,
#         "key": API_KEY
#     }

#     response = requests.get(url, params=params)

#     data = response.json()

#     print("FULL RESPONSE:", data)

#     status = data.get("status")

#     print("GOOGLE STATUS:", status)

#     if status != "OK":

#         print("ERROR MESSAGE:", data.get("error_message"))

#         return None, None

#     results = data.get("results")

#     if not results:
#         return None, None

#     location = results[0]["geometry"]["location"]

#     lat = location["lat"]
#     lng = location["lng"]

#     return lat, lng