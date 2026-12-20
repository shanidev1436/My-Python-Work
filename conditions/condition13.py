# Password Strength Checker
# Problem: Check if a password is "Weak", "Medium", or "Strong". Criteria: < 6 chars (Weak), 6-10 chars (Medium), >10 chars (Strong).

# Leap Year Checker
# Problem: Determine if a year is a leap year. (Leap years are divisible by 4, but not by 100 unless also divisible by 400).

# Pet Food Recommendation
# Problem: Recommend a type of pet food based on the pet's species and age. (e.g., Dog: <2 years - Puppy food, Cat: >5 years - Senior cat food).
# Problem One Solved
password = input("Enter your password: ")
chars = len(password)
if chars < 6:
    print("Weak Password")
elif chars < 10:
    print("Medium Password")
else:
    print("Strong Password")
# Second Question
# Problem: Recommend a type of pet food based on the pet's species and age. (e.g., Dog: <2 years - Puppy food, Cat: >5 years - Senior cat food).
# Problem One Solved

pet = input("Enter your pet: ")
age = int(input("Enter your pet's age: "))
if age < 2:
    print("Puppy food")
else:
    print("Senior pet food")
# Question 3
year=int(input("enter your days of the year"))
if year % 4 ==0:
    print("leap year")
else:
    print("not a leap year ")
