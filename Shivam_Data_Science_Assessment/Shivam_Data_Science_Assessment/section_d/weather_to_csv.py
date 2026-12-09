import csv, os, time, requests

API_KEY = os.getenv("WEATHERAPI_KEY")
CITIES = ["Ahmedabad", "Surat", "Vadodara"]
ENDPOINT = "https://api.weatherapi.com/v1/current.json"

def get_weather(city):
    if not API_KEY:
        raise RuntimeError("WEATHERAPI_KEY environment variable is missing")
    for attempt in range(3):
        try:
            reply = requests.get(ENDPOINT, params={"key": API_KEY, "q": city}, timeout=10)
            if reply.status_code == 429:
                time.sleep(2 * (attempt + 1))
                continue
            reply.raise_for_status()
            data = reply.json()
            now = data["current"]
            return {"city": data["location"]["name"], "temperature_c": now["temp_c"],
                    "condition": now["condition"]["text"], "observed_at": now["last_updated"]}
        except requests.Timeout:
            if attempt == 2: raise
            time.sleep(attempt + 1)
    raise RuntimeError("API rate limit persisted after retries")

def main():
    rows = []
    for city in CITIES:
        try:
            rows.append(get_weather(city))
        except (requests.RequestException, RuntimeError, KeyError) as err:
            print("Problem for", city, ":", err)
        time.sleep(1)
    os.makedirs("data", exist_ok=True)
    with open("data/weather_results.csv", "w", newline="", encoding="utf-8") as file:
        fields = ["city", "temperature_c", "condition", "observed_at"]
        writer = csv.DictWriter(file, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print("CSV saved with", len(rows), "successful records")

if __name__ == "__main__": main()
