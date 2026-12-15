import requests
import json
from dotenv import load_dotenv
import os
# go to openweathermap.org -- create new account
# login and create new api key

load_dotenv() # reads .env file and get all vars in it as OS env variables

try:
    weather_url = "https://api.openweathermap.org/data/2.5/weather"
    weather_api_key = os.getenv("OPENWEATHER_KEY")
    city = input("Enter city: ")
    params = {
        "q": city,
        "appid": weather_api_key,
        "units": "metric"
    }
    resp = requests.get(weather_url, params)
    resp.raise_for_status()
    result = resp.json()
    print(json.dumps(result, indent=2))
except Exception as err:
    print("ERROR:", err)
