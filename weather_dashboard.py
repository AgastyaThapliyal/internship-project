import requests
import datetime
import matplotlib.pyplot as plt
import seaborn as sns

# === CONFIG ===
API_KEY = "your_openweathermap_api_key"  # Replace with your API key
CITY_NAME = "Delhi"
DAYS = 5  # Number of past days (up to 5 for free tier)

# === UTILS ===
def get_coordinates(city):
    url = f"http://api.openweathermap.org/geo/1.0/direct?q={city}&limit=1&appid={API_KEY}"
    res = requests.get(url).json()
    return res[0]["lat"], res[0]["lon"]

def fetch_past_weather(lat, lon, days):
    endpoint = "https://api.openweathermap.org/data/2.5/onecall/timemachine"
    today = datetime.datetime.utcnow()
    all_data = []

    for i in range(days):
        dt = int((today - datetime.timedelta(days=i)).timestamp())
        url = f"{endpoint}?lat={lat}&lon={lon}&dt={dt}&appid={API_KEY}&units=metric"
        response = requests.get(url).json()
        for hour in response.get("hourly", []):
            all_data.append({
                "datetime": datetime.datetime.utcfromtimestamp(hour["dt"]),
                "temp": hour["temp"],
                "humidity": hour["humidity"],
                "wind_speed": hour["wind_speed"]
            })
    return all_data

# === MAIN ===
def main():
    print(f"Fetching weather data for {CITY_NAME}...")
    lat, lon = get_coordinates(CITY_NAME)
    weather_data = fetch_past_weather(lat, lon, DAYS)

    # Visualization
    print("Generating visualizations...")
    times = [entry["datetime"] for entry in weather_data]
    temps = [entry["temp"] for entry in weather_data]
    humidity = [entry["humidity"] for entry in weather_data]
    wind = [entry["wind_speed"] for entry in weather_data]

    sns.set(style="darkgrid")

    plt.figure(figsize=(14, 8))

    plt.subplot(3, 1, 1)
    plt.plot(times, temps, color='orange')
    plt.title(f"Temperature in {CITY_NAME} (Past {DAYS} Days)")
    plt.ylabel("Temp (°C)")

    plt.subplot(3, 1, 2)
    plt.plot(times, humidity, color='blue')
    plt.title("Humidity")
    plt.ylabel("%")

    plt.subplot(3, 1, 3)
    plt.plot(times, wind, color='green')
    plt.title("Wind Speed")
    plt.ylabel("m/s")
    plt.xlabel("Time")

    plt.tight_layout()
    plt.savefig("weather_dashboard.png")
    plt.show()
    print("Dashboard saved as 'weather_dashboard.png'")

if __name__ == "__main__":
    main()
