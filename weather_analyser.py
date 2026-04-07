import pandas as pd
import matplotlib.pyplot as plt
import json

class WeatherAnalyzer:
    def __init__(self, filepath, city):
        self.city = city
        with open(filepath) as f:
            data = json.load(f)

        self.df = pd.DataFrame({
            "time": pd.to_datetime(data["hourly"]["time"]),
            "temperature": data["hourly"]["temperature_2m"]
        })

    def filter_data(self, mode):
        if mode == "day":
            return self.df.head(24)
        elif mode == "week":
            return self.df.head(24 * 7)
        else:
            raise ValueError("Invalid mode")

    def compute_stats(self, df):
        return {
            "mean": df["temperature"].mean(),
            "variance": df["temperature"].var(),
            "skewness": df["temperature"].skew(),
            "kurtosis": df["temperature"].kurt()
        }

    def plot(self, df, stats):

        fig, ax = plt.subplots()

        # Plot
        ax.plot(df["time"], df["temperature"], 'o:c')
        ax.set_title(f"{self.city.capitalize()}")
        ax.set_xlabel("Time")
        ax.set_ylabel("Temperature")
        ax.grid(True)

        # X-Ticks sauber rotieren
        plt.xticks(rotation=45)  # automatisch alle Ticks erkannt

        # Statistik-Text rechts
        text = "Statistics:\n" + "\n".join(f"{k}: {v:.2f}" for k, v in stats.items())
        ax.text(
            1.05, 0.5, text,
            transform=ax.transAxes,
            ha="left",
            va="center",
            fontsize=10,
            bbox=dict(boxstyle="round,pad=0.5", facecolor="yellow", alpha=0.3)
        )

        # Platz rechts für die Textbox
        plt.subplots_adjust(right=0.75)

        # Layout anpassen
        plt.tight_layout()
        plt.show()

