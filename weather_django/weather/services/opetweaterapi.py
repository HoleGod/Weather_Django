import requests
from dotenv import load_dotenv
import os

load_dotenv()

class OpenWeater:
	def __init__(self, base_url: str = "http://api.openweathermap.org/data/2.5"):
		self.base_url = base_url
		self.api_key = os.getenv('WEATHER_API_KEY')
		
	def get_data(self, endpoint: str, city: str) -> dict:
		url = f"{self.base_url}/{endpoint}"
		params = {
			"q": city,
			"appid": self.api_key,
			"units": "metric",
		}
		
		try:
			response = requests.get(url, params=params)
			response.raise_for_status()
			return response.json()

		except requests.exceptions.RequestException as e:
			print(f"Error fetching data from external API: {e}")
			return None
		except Exception as e:
			print(f"Exception: {e}")
			return None