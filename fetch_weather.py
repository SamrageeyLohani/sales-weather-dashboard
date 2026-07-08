import requests
import pandas as pd
from datetime import datetime
from api_key import WEATHER_API_KEY

CITY = "New Orleans"

API_KEY = WEATHER_API_KEY
url = f"http://api.weatherapi.com/v1/current.json?key={API_KEY}&q={CITY}"
def fetch_weather():
    """
    This function goes to weather API, gets today's weather, and saves it as a CSV file.
    """
    response = requests.get(url)
    #to send request to the url

    weather_data = response.json()
    #convert response to a python dictionary

    print("\n Weather Data Received!")
    print(f"City: {weather_data['location']['name']}")
    print(f"Temperature: {weather_data['current']['temp_c']}°C")
    print(f"Condition: {weather_data['current']['condition']['text']}")
    print(f'Rainfall: {weather_data['current']['precip_mm']} mm')

    weather_summary = {
        "DATE" : datetime.today().strftime('%Y-%M-%D'),
        "City" : weather_data['location']['name'],
        "Temp_C" : weather_data['current']['temp_c'],
        "Rain_mm" : weather_data['current']['precip_mm'],
        "Humidity" : weather_data['current']['humidity'],
        "Wind_kmh" : weather_data['current']['wind_kph']
    }

    df = pd.DataFrame([weather_summary])
    filename = "todays_weather.csv"
    df.to_csv (filename, index =False)

    print(f"\n Weather data saved to {filename}")
    print("\n Weather data preview:")
    print(df)

    return df

if __name__ == "__main__":
    fetch_weather()

