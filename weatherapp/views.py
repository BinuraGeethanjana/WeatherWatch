from django.shortcuts import render
from .forms import CityForm
import requests
from django.conf import settings 


# Create your views here.
def summery(request):
    return render(request, 'weatherapp/summery.html', {'form': CityForm()})


# def summery(request):

#     api_key ="bd3a9c9c9ac4488483883229251809"
#     if request.method == 'POST':
#         formdata = CityForm(request.POST)
#         if formdata.is_valid():
#             user_entered_city = formdata.cleaned_data['city']
#             return render(request, 'weatherapp/summery.html', {'form': formdata, 'city': user_entered_city})
        
#     return render(request, 'weatherapp/summery.html', {'form': CityForm()})
            

def summery(request):

    api_key = "bd3a9c9c9ac4488483883229251809"
    if request.method == 'POST':
        formdata = CityForm(request.POST)
        if formdata.is_valid():
            user_city = formdata.cleaned_data['city']
            # Get current + forecast (5 days)
            response = requests.get(f"http://api.weatherapi.com/v1/forecast.json?key={api_key}&q={user_city}&days=5&aqi=no&alerts=no")
            try:
                weather_json = response.json()
            except ValueError:
                # invalid json or network issue
                err = f"Unable to fetch weather data (status {response.status_code})."
                return render(request, 'weatherapp/summery.html', {'form': formdata, 'city': user_city, 'error': err})

            # WeatherAPI returns an 'error' key for bad requests (e.g., unknown location)
            if response.status_code != 200 or ('error' in weather_json and weather_json.get('error')):
                err_msg = None
                if isinstance(weather_json, dict) and weather_json.get('error'):
                    err_msg = weather_json['error'].get('message')
                if not err_msg:
                    err_msg = f"Location not found or API error (status {response.status_code})."
                return render(request, 'weatherapp/summery.html', {'form': formdata, 'city': user_city, 'error': err_msg})

            return render(request, 'weatherapp/summery.html', {'form': formdata, 'city': user_city, 'weather': weather_json})
    else:
        formdata = CityForm()

    return render(request, 'weatherapp/summery.html', {'form': formdata})