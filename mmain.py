import pandas as pd
import requests
from pprint import pprint
import matplotlib.pyplot as plt


def get_coordinates(city_name, country_code):
    limit = 20
    url = "https://data.opendatasoft.com/api/explore/v2.1/catalog/datasets/geonames-postal-code@public/records"
    params = {     
        'limit': limit,
        'where': f'place_name:"{city_name}" and country_code:"{country_code}"'
    }
    response = requests.get(url, params=params)
    if response.json()['total_count'] == 0:
        print(f"Город {city_name} не найден")
        exit()
    
    latitude = response.json()['results'][0]['latitude']
    longitude = response.json()['results'][0]['longitude']

    return latitude, longitude


def get_weather_data(latitude, longitude, start_date, end_date):
    url = "https://archive-api.open-meteo.com/v1/archive"
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "start_date": start_date,
        "end_date": end_date,
        "hourly": "temperature_2m",
        "timezone": "Europe/Moscow"
    }
    
    response = requests.get(url, params=params)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"Ошибка: {response.status_code}")
        exit()


def main():
    city_name = "Москва"
    start_date = "2024-10-28"
    end_date = "2024-11-05"
    country_code = "RU"

    print(f"Получение данных о погоде для: {city_name}")
    latitude, longitude = get_coordinates(city_name, country_code)
    print(f"Координаты: {latitude}, {longitude}")
    
    weather_data = get_weather_data(latitude, longitude, start_date, end_date)
    
    times = weather_data['hourly']['time']
    temperatures = weather_data['hourly']['temperature_2m']
    
    dataframe = pd.DataFrame({
        'datetime': times,
        'temperature': temperatures
    })
    
    dataframe['datetime'] = pd.to_datetime(dataframe['datetime'])
 
    plt.figure(figsize=(12, 6))
    
    plt.plot(dataframe['datetime'], dataframe['temperature'], 
             label='Температура', color='red', linewidth=2)
 
    plt.title(f'График температуры в городе {city_name}\n{start_date} - {end_date}', 
             fontsize=14)
    plt.xlabel('Дата и время', fontsize=12)
    plt.ylabel('Температура (°C)', fontsize=12)
 
    plt.grid(True, linestyle=':', alpha=0.7)

    plt.legend(loc='upper right')
    
    plt.xticks(rotation=45)
   
    plt.tight_layout()
  
    plt.show()
 
    print(dataframe)


if __name__ == "__main__":
    main()