from .opetweaterapi import OpenWeater
from datetime import datetime, timezone  # стандартний timezone з Python
from .repository import get_weather, create_weather, upsert_weather

def fetch_weather(city: str):
	ow = OpenWeater()
	try:
		data = ow.get_data("weather", city)
	except Exception as e:
		print(f"Exception: {e}")
		return None

	weather_data = {
		"city": city,
		"sunrise": datetime.fromtimestamp(data["sys"]["sunrise"], tz=timezone.utc),
		"sunset": datetime.fromtimestamp(data["sys"]["sunset"], tz=timezone.utc),
		"longitude": data["coord"]["lon"],
		"latitude": data["coord"]["lat"],
		"weather": data["weather"][0]["main"],
		"weather_description": data["weather"][0]["description"],
		"icon": data["weather"][0]["icon"],
		"temperature": data["main"]["temp"],
		"feels_like": data["main"]["feels_like"],
		"temp_min": data["main"]["temp_min"],
		"temp_max": data["main"]["temp_max"],
		"pressure": data["main"]["pressure"],
		"humidity": data["main"]["humidity"],
		"sea_level": data["main"].get("sea_level", 0),
		"grnd_level": data["main"].get("grnd_level", 0),
		"visibility": data.get("visibility", 0),
		"time": datetime.fromtimestamp(data["dt"], tz=timezone.utc),
		"wind": data.get("wind", {"speed": 0.0, "deg": 0}),
		"rain": data.get("rain", {"1h": 0.0}),
		"clouds": data.get("clouds", {"all": 0})
	}

	existing = get_weather(city)
	if existing:
		weather = upsert_weather(city, weather_data)
	else:
		weather = create_weather(weather_data)

	return weather