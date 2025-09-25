from django.shortcuts import render
import requests
from .forms import CityForm

def index(request):
    weather_data = None

    if request.method == 'POST':
        form = CityForm(request.POST)
        if form.is_valid():
            city = form.cleaned_data['city']
            api_key = "81d0f740ca9f4b689df55215252509"  # replace with your actual key
            url = f"http://api.weatherapi.com/v1/current.json?key={'81d0f740ca9f4b689df55215252509'}&q={city}&aqi=no"
            response = requests.get(url)
            data = response.json()

            # Debug print
            print(data)

            if "current" in data:  # success
                weather_data = {
                    'city': data['location']['name'],
                    'country': data['location']['country'],
                    'temperature': data['current']['temp_c'],
                    'description': data['current']['condition']['text'],
                    'icon': "https:" + data['current']['condition']['icon'],
                }

    else:
        form = CityForm()

    return render(request, 'index.html', {'form': form, 'weather': weather_data})
