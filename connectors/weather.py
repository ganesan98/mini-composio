import requests
from connectors.base import BaseConnector


class WeatherConnector(BaseConnector):

    def __init__(self):

        self.actions = {
            "current_weather": self.current_weather
        }

    def execute(self, action, **kwargs):

        if action not in self.actions:
            raise ValueError(
                f"Unknown action: {action}"
            )

        return self.actions[action](**kwargs)

    def current_weather(self, city=None, **kwargs):
        print("REAL WEATHER FUNCTION RUNNING")
        city_map = {
            "Chennai": (13.0827, 80.2707)
        }

        if city not in city_map:
            raise ValueError(
                f"City '{city}' not supported"
            )

        latitude, longitude = city_map[city]

        url = (
            f"https://api.open-meteo.com/v1/forecast"
            f"?latitude={latitude}"
            f"&longitude={longitude}"
            f"&current_weather=true"
        )

        response = requests.get(url)

        if response.status_code != 200:
            raise ValueError(
                f"Weather API Error: {response.status_code}"
            )

        data = response.json()

        weather = data["current_weather"]

        return {
            "city": city,
            "temperature": weather["temperature"],
            "windspeed": weather["windspeed"]
        }