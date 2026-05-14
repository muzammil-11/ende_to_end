"""
Extract step: fetch raw daily weather data from Open-Meteo for configured cities.
Returns raw JSON — no transformation.
"""

import json
import os

import requests
from dotenv import load_dotenv
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type

load_dotenv()

# lat/lon for supported cities. Add entries here to support new cities.
CITY_COORDINATES: dict[str, tuple[float, float]] = {
    "London":   (51.5074, -0.1278),
    "New York": (40.7128, -74.0060),
    "Tokyo":    (35.6762, 135.6503),
    "Paris":    (48.8566,   2.3522),
    "Sydney":   (-33.8688, 151.2093),
    "Dubai":    (25.2048,  55.2708),
    "Karachi":  (24.8607,  67.0011),
    "Berlin":   (52.5200,  13.4050),
    "Toronto":  (43.6532, -79.3832),
    "Mumbai":   (19.0760,  72.8777),
}

API_URL = "https://api.open-meteo.com/v1/forecast"
DAILY_VARIABLES = [
    "temperature_2m_max",
    "temperature_2m_min",
    "precipitation_sum",
    "windspeed_10m_max",
]


def get_coordinates(city: str) -> tuple[float, float]:
    try:
        return CITY_COORDINATES[city]
    except KeyError:
        supported = ", ".join(sorted(CITY_COORDINATES))
        raise ValueError(
            f"Unknown city: '{city}'. Supported cities: {supported}"
        )


@retry(
    retry=retry_if_exception_type(requests.RequestException),
    stop=stop_after_attempt(3),
    wait=wait_exponential(multiplier=1, min=2, max=10),
    reraise=True,
)
def fetch_weather(city: str, lat: float, lon: float, days: int = 1) -> dict:
    params = {
        "latitude": lat,
        "longitude": lon,
        "daily": ",".join(DAILY_VARIABLES),
        "timezone": "auto",
        "forecast_days": days,
    }
    response = requests.get(API_URL, params=params, timeout=10)
    response.raise_for_status()
    return response.json()


def extract_all(days: int = 1) -> list[dict]:
    raw_cities = os.getenv("CITIES", "")
    if not raw_cities.strip():
        raise RuntimeError("CITIES env var is not set or empty.")

    cities = [c.strip() for c in raw_cities.split(",") if c.strip()]
    results = []

    for city in cities:
        lat, lon = get_coordinates(city)
        data = fetch_weather(city, lat, lon, days=days)
        results.append({"city": city, "data": data})

    return results


if __name__ == "__main__":
    records = extract_all()
    for record in records:
        print(f"\n=== {record['city']} ===")
        print(json.dumps(record["data"], indent=2))
