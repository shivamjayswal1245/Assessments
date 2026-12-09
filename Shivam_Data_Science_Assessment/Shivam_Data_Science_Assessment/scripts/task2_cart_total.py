cart_items = [" Masala-Dosa ", "LEMON-soda", " veg Pulao "]
prices = {"masala dosa": 90, "lemon soda": 45, "veg pulao": 110}
total = 0

for item_no, raw_item in enumerate(cart_items, start=1):
    item = raw_item.strip().lower().replace("-", " ")
    price = prices.get(item, 0)
    total += price
    print(item_no, item, "Rs", price, "| Running total: Rs", total)

print("Final cart total: Rs", total)
