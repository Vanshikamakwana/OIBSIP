import requests
import sys

API_KEY = "d167548b1fc367853d1cf4af14f00b1b"
BASE_URL = "http://api.openweathermap.org/data/2.5/weather"

def get_weather_data(city):
    dic={
        "q":city,
        "appid":API_KEY,
        "units":"metric" 
        # agar data fahrenhit me chahiye to imperial use kar sakte he
    }
    try:
        response = requests.get(BASE_URL, params=dic)
        response.raise_for_status()  # Raise an error for bad responses
        data=response.json()
        if data.get("cod") != 200:
            raise ValueError(f"City {city} not found.")
            return

        city = data.get("name", "Unknown")
        country = data.get("sys", {}).get("country", "")
        temp = data.get("main", {}).get("temp", "N/A")
        humidity = data.get("main", {}).get("humidity", "N/A")
        weather = data.get("weather", [{}])[0].get("description", "N/A")

        print(f"Weather in {city}, {country}:")
        print(f"Temperature: {temp}°C")
        print(f"Humidity: {humidity}%")
        print(f"Condition: {weather}")

    except requests.exceptions.RequestException as e:
        print(f"Error fetching data: {e}")


def validate_city(city):
    if not city.strip():
        print("City name cannot be empty.")
        sys.exit(1)
    return city.strip()

def main():
    if len(sys.argv) < 2:
        print("Usage: python weather_country.py <city or ZIP code>")
        sys.exit(1)

    city = " ".join(sys.argv[1:])
    city = validate_city(city)
    get_weather_data(city)

if __name__ == "__main__":
    main()
