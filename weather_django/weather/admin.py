from django.contrib import admin
from .models import Weather, City
from .forms import AddWeatherAdmin
import requests
from dotenv import load_dotenv
import os
from datetime import datetime, timezone

load_dotenv()

@admin.register(Weather)
class AddWeather(admin.ModelAdmin):
	form = AddWeatherAdmin
	list_display = [field.name for field in Weather._meta.get_fields()]

	def save_model(self, request, obj, form, change):
		if obj.city:
			api_key = os.getenv('WEATHER_API_KEY')
			url = f"http://api.openweathermap.org/data/2.5/weather?q={obj.city}&appid={api_key}&units=metric"
			resp = requests.get(url).json()

			if resp.get("cod") == 200:
				obj.latitude = resp["coord"]["lat"]
				obj.longitude = resp["coord"]["lon"]
				obj.weather = resp["weather"][0]["main"]
				obj.weather_description = resp["weather"][0]["description"]
				obj.icon = resp["weather"][0]["icon"]
				obj.sunrise = datetime.fromtimestamp(resp["sys"]["sunrise"], tz=timezone.utc)
				obj.sunset = datetime.fromtimestamp(resp["sys"]["sunset"], tz=timezone.utc)
				obj.temperature = resp["main"]["temp"]
				obj.feels_like = resp["main"]["feels_like"]
				obj.temp_min = resp["main"]["temp_min"]
				obj.temp_max = resp["main"]["temp_max"]
				obj.pressure = resp["main"]["pressure"]
				obj.humidity = resp["main"]["humidity"]
				obj.sea_level = resp["main"].get("sea_level", 0)
				obj.grnd_level = resp["main"].get("grnd_level", 0)
				obj.visibility = resp.get("visibility", 0)
				obj.wind = resp.get("wind", {"speed": 0.0, "deg": 0})
				obj.rain = resp.get("rain", {"1h": 0.0})
				obj.clouds = resp.get("clouds", {"all": 0})
				obj.time = datetime.fromtimestamp(resp["dt"], tz=timezone.utc)

		super().save_model(request, obj, form, change)

admin.site.register(City)