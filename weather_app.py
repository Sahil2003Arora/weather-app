import requests

API_KEY = "a861a2a4c41678e2c17906ceb226da3e"  # paste your actual API key
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

city = input("Enter city name: ")

url = f"{BASE_URL}?q={city}&appid={API_KEY}&units=metric"

try:
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()

    city_name = data['name']
    country = data['sys']['country']
    temperature = data['main']['temp']
    description = data['weather'][0]['description']
    humidity = data['main']['humidity']
    wind_speed = data['wind']['speed']

    print(f"\nWeather in {city_name}, {country}:")
    print(f"Temperature: {temperature}°C")
    print(f"Condition: {description.capitalize()}")
    print(f"Humidity: {humidity}%")
    print(f"Wind Speed: {wind_speed} m/s")

except requests.exceptions.HTTPError as http_err:
    print(f"HTTP error: {http_err}")
except Exception as err:
    print(f"Other error: {err}")