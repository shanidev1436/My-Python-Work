products = [
    ("Laptop", 150000, 3),
    ("Mouse", 2500, 0),
    ("Keyboard", 5000, 12),
    ("Monitor", 45000, 2),
]
total_value = 0
for name, price, qty in products:
    if qty == 0:
        print("Out of stock:", name)
    elif 1 <= qty <= 4:
        print("Low stock:", name, "-", qty, "left")
    total_value += price * qty
print("Total stock value:", total_value)
