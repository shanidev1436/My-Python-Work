# Q6. Even and odd counter numbers = [12, 7, 9, 20, 33, 48, 51] result = {"even": 0, "odd": 0} Loop through the numbers and add 1 to the right key. Expected: {'even': 3, 'odd': 4}
numbers = [12, 7, 9, 20, 33, 48, 51]
even=[]
odd=[]
for num in numbers:
    if num % 2 == 0:
        even.append(num)
    else: 
      num % 2 != 0
    odd.append(num)
    print("even:", even) 
    print("odd:", odd)
    
    print("total even",len(even))
    print("total odd",len(odd))