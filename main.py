from fetch_weather import fetch_weather
from db import insert_weather
from datetime import datetime

def main():
    try:
        data = fetch_weather()
        insert_weather(data)

        with open("logs.txt", "a") as f:
            f.write(f"{datetime.now()} - SUCCESS - {data}\n")

        print("✅ Data inserted successfully!")

    except Exception as e:
        with open("logs.txt", "a") as f:
            f.write(f"{datetime.now()} - ERROR - {str(e)}\n")

        print("❌ Error occurred:", e)

if __name__ == "__main__":
    main()