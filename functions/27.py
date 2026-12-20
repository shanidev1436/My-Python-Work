# D5. order_summary(customer, *items, **extras) uses all three kinds of parameter. order_summary("Fatima", "Burger", "Fries", delivery="Yes", payment="Cash") # Expected output: # Customer: Fatima # Items: Burger, Fries # delivery = Yes # payment = Cash
def order_summary(customer, *items, **extras):

    print("Customer:", customer)

    print("Items:", ", ".join(items))

    for key, value in extras.items():
        print(f"{key} = {value}")


order_summary(
    "Fatima",
    "Burger",
    "Fries",
    delivery="Yes",
    payment="Cash"
)