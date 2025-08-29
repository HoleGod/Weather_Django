from django.urls import path
from . import views
urlpatterns = [
    path("", views.index, name="index"),
    path("add/", views.add_weather, name="add_weather"),
    path("weather_info/<str:city>/", views.weather_info, name="weather_info"),
    path("delete/<str:city>/", views.weather_delete, name="weather_delete"),
]
