from __future__ import annotations

from dataclasses import dataclass, field, asdict
from datetime import date

# WMO weather codes -> (description, emoji)
WMO_CODES = {
    0: ("Clear sky", "☀️"), 1: ("Mainly clear", "🌤️"), 2: ("Partly cloudy", "⛅"),
    3: ("Overcast", "☁️"), 45: ("Fog", "🌫️"), 48: ("Rime fog", "🌫️"),
    51: ("Light drizzle", "🌦️"), 53: ("Drizzle", "🌦️"), 55: ("Heavy drizzle", "🌧️"),
    61: ("Light rain", "🌦️"), 63: ("Rain", "🌧️"), 65: ("Heavy rain", "🌧️"),
    71: ("Light snow", "🌨️"), 73: ("Snow", "❄️"), 75: ("Heavy snow", "❄️"),
    80: ("Rain showers", "🌦️"), 81: ("Rain showers", "🌧️"), 82: ("Violent showers", "⛈️"),
    95: ("Thunderstorm", "⛈️"), 96: ("Thunderstorm, hail", "⛈️"), 99: ("Severe thunderstorm", "⛈️"),
}


def describe(code: int) -> tuple[str, str]:
    return WMO_CODES.get(code, ("Unknown", "🌡️"))


@dataclass
class City:
    name: str
    country: str
    latitude: float
    longitude: float

    @property
    def label(self) -> str:
        return f"{self.name}, {self.country}" if self.country else self.name

    def to_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def from_dict(cls, d: dict) -> "City":
        return cls(d["name"], d.get("country", ""), float(d["latitude"]), float(d["longitude"]))


@dataclass
class CurrentWeather:
    temperature: float
    feels_like: float
    humidity: int
    wind_speed: float
    code: int
    is_day: bool

    @property
    def description(self) -> str:
        return describe(self.code)[0]

    @property
    def emoji(self) -> str:
        return describe(self.code)[1]


@dataclass
class DailyForecast:
    day: date
    temp_max: float
    temp_min: float
    rain_chance: int
    code: int

    @property
    def description(self) -> str:
        return describe(self.code)[0]

    @property
    def emoji(self) -> str:
        return describe(self.code)[1]

    @property
    def weekday(self) -> str:
        return self.day.strftime("%a %d %b")


@dataclass
class WeatherReport:
    city: City
    current: CurrentWeather
    forecast: list[DailyForecast] = field(default_factory=list)
    fetched_at: str = ""
