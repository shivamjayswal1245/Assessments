import os, re, requests

class Restaurant:
    def __init__(self, name, city, email, phone, base_eta):
        if not re.fullmatch(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\\.[A-Za-z]{2,}", email):
            raise ValueError("Invalid email")
        if not re.fullmatch(r"\\+?[0-9]{10,13}", phone):
            raise ValueError("Invalid phone")
        self.name, self.city, self.email, self.phone = name, city, email, phone
        self.base_eta = base_eta
    def get_delivery_priority(self):
        return "Normal"

class PremiumRestaurant(Restaurant):
    def get_delivery_priority(self):
        return "High"

def current_weather(city):
    key = os.getenv("WEATHERAPI_KEY")
    if not key:
        raise RuntimeError("Set WEATHERAPI_KEY first")
    response = requests.get(
        "https://api.weatherapi.com/v1/current.json",
        params={"key": key, "q": city}, timeout=10
    )
    response.raise_for_status()
    return response.json()["current"]["condition"]["text"]

try:
    shop = PremiumRestaurant("Green Bowl Cafe", "Ahmedabad",
                             "hello@greenbowl.example", "9876543210", 25)
    sky = current_weather(shop.city)
    factor = 1.5 if "rain" in sky.lower() else 1.0
    print("Priority:", shop.get_delivery_priority())
    print("Weather:", sky)
    print("Adjusted ETA:", round(shop.base_eta * factor, 1), "minutes")
except (ValueError, RuntimeError, requests.RequestException, KeyError) as exc:
    print("Unable to get ETA:", exc)
