import requests
from config import API_KEY, CITIES

def fetch_weather():
    all_data = []

    for city in CITIES:
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url)
        data = response.json()

        if response.status_code != 200:
            print(f"Error for {city}: {data}")
            continue

        all_data.append({
            "city": data["name"],
            "temperature": data["main"]["temp"],
            "humidity": data["main"]["humidity"]
        })

    return all_data