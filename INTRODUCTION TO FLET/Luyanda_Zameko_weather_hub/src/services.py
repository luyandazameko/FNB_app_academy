from __future__ import annotations

import json
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime
from pathlib import Path

from models import City, CurrentWeather, DailyForecast, WeatherReport

GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"


class WeatherError(Exception):
    """Raised with a user-friendly message when a request fails."""


class WeatherService:
    def __init__(self, timeout: int = 10):
        self.timeout = timeout

    def _get_json(self, url: str, params: dict) -> dict:
        full = f"{url}?{urllib.parse.urlencode(params)}"
        try:
            with urllib.request.urlopen(full, timeout=self.timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            raise WeatherError(f"The weather service returned an error (HTTP {e.code}). Please try again later.") from e
        except urllib.error.URLError as e:
            raise WeatherError("Could not connect. Check your internet connection and press Refresh.") from e
        except TimeoutError as e:
            raise WeatherError("The request timed out. Please try again.") from e
        except (json.JSONDecodeError, UnicodeDecodeError) as e:
            raise WeatherError("Received unreadable data from the weather service.") from e

    def search_cities(self, query: str) -> list[City]:
        data = self._get_json(GEOCODE_URL, {"name": query, "count": 6, "language": "en"})
        return [
            City(r["name"], r.get("country", ""), r["latitude"], r["longitude"])
            for r in data.get("results", [])
        ]

    def get_report(self, city: City) -> WeatherReport:
        data = self._get_json(FORECAST_URL, {
            "latitude": city.latitude,
            "longitude": city.longitude,
            "current": "temperature_2m,apparent_temperature,relative_humidity_2m,weather_code,wind_speed_10m,is_day",
            "daily": "weather_code,temperature_2m_max,temperature_2m_min,precipitation_probability_max",
            "timezone": "auto",
            "forecast_days": 7,
        })
        try:
            c = data["current"]
            current = CurrentWeather(
                temperature=c["temperature_2m"], feels_like=c["apparent_temperature"],
                humidity=c["relative_humidity_2m"], wind_speed=c["wind_speed_10m"],
                code=c["weather_code"], is_day=bool(c["is_day"]),
            )
            d = data["daily"]
            forecast = [
                DailyForecast(date.fromisoformat(d["time"][i]), d["temperature_2m_max"][i],
                              d["temperature_2m_min"][i],
                              d["precipitation_probability_max"][i] or 0, d["weather_code"][i])
                for i in range(len(d["time"]))
            ]
        except (KeyError, IndexError, ValueError) as e:
            raise WeatherError("The weather data was in an unexpected format.") from e
        return WeatherReport(city, current, forecast, datetime.now().strftime("%H:%M:%S"))


class CityStore:
    """Persists saved cities and the last selected city to a JSON file."""

    DEFAULT = City("Johannesburg", "South Africa", -26.2041, 28.0473)

    def __init__(self, path: str | Path = "cities.json"):
        self.path = Path(path)
        self.saved: list[City] = []
        self.selected: City = self.DEFAULT
        self.load()

    def load(self) -> None:
        try:
            raw = json.loads(self.path.read_text(encoding="utf-8"))
            self.saved = [City.from_dict(c) for c in raw.get("saved", [])]
            if raw.get("selected"):
                self.selected = City.from_dict(raw["selected"])
        except (FileNotFoundError, json.JSONDecodeError, KeyError, ValueError):
            self.saved = [self.DEFAULT]

    def save(self) -> None:
        payload = {"saved": [c.to_dict() for c in self.saved], "selected": self.selected.to_dict()}
        self.path.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    def add(self, city: City) -> None:
        if not any(c.label == city.label for c in self.saved):
            self.saved.append(city)
        self.save()

    def remove(self, city: City) -> None:
        self.saved = [c for c in self.saved if c.label != city.label]
        self.save()

    def select(self, city: City) -> None:
        self.selected = city
        self.save()
