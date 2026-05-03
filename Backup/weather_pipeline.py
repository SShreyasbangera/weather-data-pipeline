import requests
import mysql.connector

# API PART
API_KEY = "ae34978ee3f5db483fec37dbb6011c21"
CITY = "Bangalore"

url = f"https://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

response = requests.get(url)
data = response.json()

temperature = data["main"]["temp"]
humidity = data["main"]["humidity"]
city = data["name"]

# DATABASE PART
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="#ShreyaS_123",
    database="weather_db"
)

cursor = conn.cursor()

query = "INSERT INTO weather_data (city, temperature, humidity) VALUES (%s, %s, %s)"
values = (city, temperature, humidity)

cursor.execute(query, values)
conn.commit()

print("Data inserted successfully!")

conn.close()