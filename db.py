import mysql.connector
from config import DB_CONFIG


def insert_weather(data_list):
    try:
        # Connect to DB
        conn = mysql.connector.connect(**DB_CONFIG)
        cursor = conn.cursor()

        query = """
        INSERT INTO weather_data (city, temperature, humidity)
        VALUES (%s, %s, %s)
        """

        # Insert multiple rows
        values = [
            (data["city"], data["temperature"], data["humidity"])
            for data in data_list
        ]

        cursor.executemany(query, values)

        conn.commit()

        print(f"✅ Inserted {cursor.rowcount} records successfully!")

    except mysql.connector.Error as err:
        print(f"❌ Database Error: {err}")

    finally:
        if conn.is_connected():
            cursor.close()
            conn.close()