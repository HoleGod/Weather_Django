from django.test import TestCase, Client
from django.urls import reverse

# Create your tests here.
class WeatherTests(TestCase):
    def setUp(self):
        self.client = Client()
        
    def  test_index_view(self):
        response = self.client.get("/weather/")
        self.assertEqual(response.status_code, 200)
        
    def test_weather_add_valid(self):
        self.client.post(reverse("add_weather"), {"city": "London"})
        response = self.client.get("/weather/")
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "London")
        
    
    def test_weather_add_empty(self):
        response = self.client.post(reverse("add_weather"), {"city": ""})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Enter city...")
        
    def test_weather_info_view(self):
        self.client.post(reverse("add_weather"), {"city": "London"})
        response = self.client.get(reverse("weather_info", kwargs={"city": "London"}))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "London")
        
    def test_delete_weather(self):
        self.client.post(reverse("add_weather"), {"city": "London"})
        response = self.client.post(reverse("weather_delete", kwargs={"city": "London"}))
        self.assertRedirects(response, "/weather/", status_code=302)
        
    def test_invaild_weather(self):
        response = self.client.get(reverse("weather_info", kwargs={"city": "City123"}))
        self.assertEqual(response.status_code, 404)