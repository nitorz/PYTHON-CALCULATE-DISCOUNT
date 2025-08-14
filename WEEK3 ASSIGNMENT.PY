# CALCULATE DISCOUNT
def calculate_discount(price, discount_percent):
    if discount_percent >= 20:
        return price * (1 - discount_percent / 100)
    return price

p = float(input("Original price: "))
d = float(input("Discount %: "))
print("Final price:", calculate_discount(p, d))