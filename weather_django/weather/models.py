from django.db import models
from django.utils import timezone

# Create your models here.
class Weather(models.Model):
	city = models.CharField(max_length=100)
	sunrise = models.DateTimeField()
	sunset = models.DateTimeField()
	longitude = models.FloatField()
	latitude = models.FloatField()
	weather = models.CharField(max_length=50)
	weather_description = models.CharField(max_length=255)
	icon = models.CharField(max_length=50)
	temperature = models.FloatField()
	feels_like = models.FloatField()
	temp_min = models.FloatField()
	temp_max = models.FloatField()
	pressure = models.IntegerField()
	humidity = models.IntegerField()
	sea_level = models.IntegerField(null=True, blank=True)
	grnd_level = models.IntegerField(null=True, blank=True)
	visibility = models.IntegerField(null=True, blank=True)
	time = models.DateTimeField(default=timezone.now)
	wind = models.JSONField(default=dict)  
	rain = models.JSONField(default=dict)   
	clouds = models.JSONField(default=dict)
	
	class Meta:
		db_table = "weather_cache"
		
class City(models.Model):
	name = models.CharField(max_length=50, unique=True)

	def __str__(self):
		return self.name

	class Meta:
		verbose_name_plural = 'cities'