import json, os, re

STORE = "data/orders.json"

class DeliveryPartner:
    def __init__(self, name): self.name = name
    def get_priority(self): return "Standard"

class PremiumPartner(DeliveryPartner):
    def get_priority(self): return "Priority"

def mean(nums): return sum(nums) / len(nums) if nums else 0
def median(nums):
    nums = sorted(nums); n = len(nums)
    if not n: return 0
    m = n // 2
    return nums[m] if n % 2 else (nums[m-1] + nums[m]) / 2
def std_dev(nums):
    if not nums: return 0
    avg = mean(nums)
    return (sum((x-avg)**2 for x in nums) / len(nums)) ** 0.5

def load():
    os.makedirs("data", exist_ok=True)
    if not os.path.exists(STORE): return []
    try:
        with open(STORE, encoding="utf-8") as f: return json.load(f)
    except (OSError, json.JSONDecodeError):
        print("Saved file could not be read; starting with no orders.")
        return []

def save(records):
    with open(STORE, "w", encoding="utf-8") as f: json.dump(records, f, indent=4)

def ask_valid(pattern, prompt):
    while True:
        value = input(prompt).strip()
        if re.fullmatch(pattern, value): return value
        print("Invalid format. Please try again.")

def add_order(records):
    customer = input("Customer name: ").strip()
    email = ask_valid(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", "Email: ")
    phone = ask_valid(r"[0-9]{10}", "Phone (10 digits): ")
    item = input("Item name: ").strip().lower()
    minutes = float(input("Delivery minutes: "))
    if minutes < 0: print("Time cannot be negative."); return
    records.append({"customer":customer, "email":email, "phone":phone,
                    "item":item, "delivery_minutes":minutes})
    save(records); print("Order saved.")

def show_orders(records):
    if not records: print("No orders found."); return
    for index, record in enumerate(records, 1): print(index, record)

def partner_menu():
    name = input("Partner name: ")
    kind = input("Standard or premium? ").strip().lower()
    person = PremiumPartner(name) if kind == "premium" else DeliveryPartner(name)
    print(person.name, "-", person.get_priority())

def report(records):
    if not records: print("No records for report."); return
    times = [float(x["delivery_minutes"]) for x in records]
    counts = {}
    for record in records:
        item = record["item"]; counts[item] = counts.get(item, 0) + 1
    most_common = max(counts, key=counts.get)
    print("Mean:", round(mean(times),2))
    print("Median:", round(median(times),2))
    print("Standard deviation:", round(std_dev(times),2))
    print("Most ordered item:", most_common)

def main():
    orders = load()
    while True:
        print("\nFRESHCART DELIVERY COMMAND CENTER")
        print("1 Add Order | 2 View Orders | 3 Add Partner")
        print("4 Analytics Report | 5 Exit")
        option = input("Choose 1-5: ").strip()
        try:
            if option == "1": add_order(orders)
            elif option == "2": show_orders(orders)
            elif option == "3": partner_menu()
            elif option == "4": report(orders)
            elif option == "5": print("Goodbye"); break
            else: print("Select from 1 to 5.")
        except ValueError:
            print("Please enter a valid numeric value.")
if __name__ == "__main__": main()
