bill = float(input("Enter your bill amount: "))

if bill >= 5000:
    discount = bill * 0.10

elif bill >= 2000:
    discount = bill * 0.05

else:
    discount = 0

final_amount = bill - discount

print("Discount:", discount)
print("Pay:", final_amount)