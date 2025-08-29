from ..models import Weather

def get_weather(city: str) -> Weather:
    weather = Weather.objects.filter(city=city).first()
    return weather

def create_weather(weather_data: dict) -> Weather:
    new_weather = Weather(**weather_data)
    new_weather.save()
    return new_weather

def delete_weather(city: str):
    weather = Weather.objects.filter(city=city).first()
    if weather:
        weather.delete()
    
def upsert_weather(city: str, weather_data: dict):
    weather = Weather.objects.filter(city=city).first()
    if weather:
        for key, value in weather_data.items():
            setattr(weather, key, value)
        weather.save()
        return weather
    else:
        neww = Weather(**weather_data)
        neww.save()
        return neww