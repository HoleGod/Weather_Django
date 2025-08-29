from django.shortcuts import render, redirect
from django.http import HttpResponse, Http404
from django.views.decorators.csrf import csrf_protect
from .models import Weather, City
from .services.service import fetch_weather
from .services.repository import delete_weather
from .forms import AddForm

# Create your views here.
def index(request):
	if request.method == "POST":
		form = AddForm(request.POST)
		if form.is_valid():
			form.save()
	else:
		form = AddForm()

	all_weather = Weather.objects.all()
	cities = City.objects.values_list('name', flat=True).distinct().order_by('name')

	context = {
		"weather_list": all_weather,
		"form": form,
		"cities": cities
	}
	return render(request, "weather/index.html", context)


@csrf_protect
def add_weather(request):
	if request.method == "POST":
		form = AddForm(request.POST)
		if form.is_valid():
			city_name = form.cleaned_data['city'].strip()
			if city_name == "":
				return HttpResponse("Enter city...", status=200)
			fetch_weather(city_name)
			City.objects.get_or_create(name=city_name)
		else:
			return HttpResponse("Invalid form", status=400)
			
	return redirect("/weather/")

@csrf_protect
def weather_delete(request, city):
	if request.method == "POST":
		delete_weather(city)
	return redirect("/weather/")

def weather_info(request, city: str):
	if request.method == "POST":
			form = AddForm(request.POST)
			if form.is_valid():
				form.save()
	else:
		form = AddForm()

	weather = Weather.objects.filter(city=city).first()
	cities = City.objects.values_list('name', flat=True).distinct().order_by('name')

	if not weather:
		raise Http404("Weather not found!")
	context = {"weather": weather,
				"form": form,
				"cities": cities
				}
	return render(request, "weather/detail.html", context)
