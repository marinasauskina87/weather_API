import os
import time
import json
import requests

class WeatherFetcher:
    def __init__(self, city):
        self.filename = f"{city}.json"
        self.timeout = 600

    def is_cache_valid(self):
        if not os.path.exists(self.filename):
            return False
        age = time.time() - os.stat(self.filename).st_mtime
        return age < self.timeout


    def fetch(self, lat, lon):
        url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&hourly=temperature_2m"

        if not self.is_cache_valid():
            print("Downloading weather data...")

            for i in range(5):
                response = requests.get(url)

                if response.status_code == 200:
                    data = response.json()
                    with open(self.filename, "w") as f:
                        json.dump(data, f)
                    return self.filename

                print(f"Fehler {response.status_code}, retry {i + 1}/5...")
                time.sleep(2)

            raise Exception("API dauerhaft nicht erreichbar")

        else:
            print("Using cached data.")

        return self.filename

