import sys
from weather_analyser import WeatherAnalyzer
from weather_fetcher import WeatherFetcher
import requests

class GeoCoder:
    def get_coordinates(self, city, country):
        url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&country={country}"

        response = requests.get(url)

        # Debug (wichtig!)
        print("STATUS:", response.status_code)
        print("TEXT:", response.text)

        if response.status_code != 200:
            raise Exception(f"HTTP Fehler: {response.status_code}")

        try:
            data = response.json()
        except ValueError:
            raise Exception("API hat kein JSON zurückgegeben!")

        if "results" not in data or not data["results"]:
            raise Exception("Ort nicht gefunden!")

        result = data["results"][0]
        return result["latitude"], result["longitude"]


class App:
    def run(self):
        try:
            # --- User input ---
            city = input("Enter city: ").lower().strip()
            country = input("Enter country code (e.g. CH, DE): ").upper().strip()

            print("Choose time range:")
            print("1 - 1 day")
            print("2 - 1 week")
            choice = input("Your choice: ")

            mode = "day" if choice == "1" else "week"

            # --- Process ---
            geo = GeoCoder()
            lat, lon = geo.get_coordinates(city, country)

            fetcher = WeatherFetcher(city)
            file = fetcher.fetch(lat, lon)

            analyzer = WeatherAnalyzer(file, city)
            filtered = analyzer.filter_data(mode)
            stats = analyzer.compute_stats(filtered)

            # --- Output ---
            print("\nStatistics:")
            for k, v in stats.items():
                print(f"{k}: {v:.2f}")

            analyzer.plot(filtered, stats)

        except Exception as e:
            print(f"\n❌ {e}")

        sys.exit(0)


if __name__ == "__main__":
    App().run()
