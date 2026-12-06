scores = [45, 82, 67, 91, 73]

highest = float('-inf')
second_highest = float('-inf')

for score in scores:

    if score > highest:
        second_highest = highest
        highest = score

    elif score > second_highest:
        second_highest = score

print("Highest:", highest)
print("Second Highest:", second_highest)