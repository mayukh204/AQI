import requests

GOOGLE_API_KEY = ""

def get_routes(origin, destination):

    url = "https://maps.googleapis.com/maps/api/directions/json"

    params = {
        "origin": origin,
        "destination": destination,
        "alternatives": "true",
        "key": GOOGLE_API_KEY
    }

    response = requests.get(url, params=params)
    data = response.json()

    routes = []

    for route in data["routes"]:
        polyline = route["overview_polyline"]["points"]
        routes.append({
            "polyline": polyline,
            "distance": route["legs"][0]["distance"]["value"],
            "duration": route["legs"][0]["duration"]["value"]
        })

    return routes