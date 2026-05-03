import mysql.connector
from config import DB_CONFIG

def insert_weather(data):
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    query = "INSERT INTO weather_data (city, temperature, humidity) VALUES (%s, %s, %s)"
    values = (data["city"], data["temperature"], data["humidity"])

    cursor.execute(query, values)
    conn.commit()
    conn.close()