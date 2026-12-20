temp = int(input("Enter temperature: "))

if temp < 10:
    print("Cold, wear a jacket")

elif temp <= 25:
    print("Pleasant")

elif temp <= 35:
    print("Warm")

else:
    print("Very hot, stay hydrated")