from fetch_weather import fetch_weather
from db import insert_weather

def main():
    data_list = fetch_weather()
    insert_weather(data_list)

    print("✅ Data inserted for all cities!")

if __name__ == "__main__":
    main()