def calculate_delivery_fee(distance_km):
    if distance_km <= 3:
        return 20
    elif distance_km <= 8:
        return 35
    return 50

def apply_discount(order_value, loyalty_tier="Regular"):
    tier = loyalty_tier.strip().lower()
    rates = {"regular": 0, "gold": 0.10, "platinum": 0.20}
    return order_value * rates.get(tier, 0)

amount = float(input("Order value (Rs): "))
km = float(input("Distance (km): "))
tier_name = input("Loyalty tier: ")
discount = apply_discount(amount, tier_name)
fee = calculate_delivery_fee(km)
print("\nFRESHCART BILL")
print(f"Order Value: Rs {amount:.2f}")
print(f"Discount: Rs {discount:.2f}")
print(f"Delivery Fee: Rs {fee:.2f}")
print(f"Final Payable Amount: Rs {amount - discount + fee:.2f}")
