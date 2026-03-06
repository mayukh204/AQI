import requests

AQI_API_KEY = "YOUR_API_KEY"

def get_aqi(lat, lon):

    url = f"http://api.openweathermap.org/data/2.5/air_pollution"

    params = {
        "lat": lat,
        "lon": lon,
        "appid": AQI_API_KEY
    }

    response = requests.get(url, params=params)
    data = response.json()

    return data["list"][0]["main"]["aqi"]