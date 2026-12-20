# print(add_all(5, 10), add_all(1, 2, 3, 4, 5)) 

def add_all(*numbers):
    total = 0

    for num in numbers:
        total += num

    return total


print(add_all(5, 10))
print(add_all(1,2,3,4,5))