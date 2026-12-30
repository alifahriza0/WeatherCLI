import requests
import os
from geopy.geocoders import Nominatim

base_url = "https://api.open-meteo.com/v1/forecast"

def get_data(location):
    parameters = {
        "latitude": location.latitude,
        "longitude": location.longitude,
        "current": "temperature_2m,relative_humidity_2m,precipitation",
        "timezone": "auto,"
    }
    response = requests.get(base_url, params=parameters, timeout=10)
    if response.status_code != 200:
        print("Data failed to retrieve")
        return

    weather = response.json()["current"]
    return weather

def main():
    user_location = input("Location: ")
    geolocator = Nominatim(user_agent="app")
    location = geolocator.geocode(user_location)
    weather = get_data(location)
    print(f"Temperature: {weather["temperature_2m"]} °C")
    print(f"Humidity: {weather["relative_humidity_2m"]} %")
    print(f"Precipitation: {weather["precipitation"]} mm")
    

if __name__ == "__main__":
    main()