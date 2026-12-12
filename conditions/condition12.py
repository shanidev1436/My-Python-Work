km = float(input("Enter distance in km: "))
hour = int(input("Enter hour (0-23): "))
fare = 100 + (km * 40)
if hour >= 22 or hour < 6:
    fare = fare + (fare * 0.20)
print(f"Final fare: Rs. {fare}")
