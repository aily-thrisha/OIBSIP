import requests
import sys

def get_weather(api_key, location):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={location}&appid={api_key}&units=metric"
    response = requests.get(url)
    if response.status_code != 200:
        print("Error fetching weather data. Please check the location or API key.")
        return None
    return response.json()

def display_weather(data):
    city = data['name']
    temp = data['main']['temp']
    humidity = data['main']['humidity']
    condition = data['weather'][0]['description']
    print(f"Weather in {city}:")
    print(f"Temperature: {temp}°C")
    print(f"Humidity: {humidity}%")
    print(f"Condition: {condition.capitalize()}")

DEFAULT_API_KEY = "3973807f6e18e4c182c0cfec6dd8d371"

def main():
    api_key = DEFAULT_API_KEY
    if len(sys.argv) > 1:
        location = sys.argv[1].strip()
    else:
        location = input("Enter city name or ZIP code: ").strip()
    if not location:
        print("No location provided.")
        return
    data = get_weather(api_key, location)
    if data:
        display_weather(data)

if __name__ == "__main__":
    main()
