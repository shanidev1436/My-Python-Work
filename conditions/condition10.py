# Exercise 10: Mobile package Take the balance and the package price. If the balance is enough, print “Package activated” and the remaining balance. Otherwise, print how much more is needed. Test: balance 300, price 450 → Insufficient balance, need Rs 150 more

balance = int(input("Enter your balance: "))
if balance < 0:
    print("Invalid balance")
elif balance >= 450:
    print("Your package is activated")
else:
    print(f"Your balance is low. Kindly recharge {450 - balance} to activate the package.")
