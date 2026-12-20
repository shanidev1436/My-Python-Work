def average(*numbers):
    total = sum(numbers)
    avg = total / len(numbers)
    return avg

print(average(80,90,70))
print(average(55,65))