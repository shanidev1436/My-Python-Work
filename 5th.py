numbers=list(range(1,16))
even=[]
odd=[]
for num in numbers:
        if num % 2==0:
            even.append(num)
        else:
                odd.append(num)
print(odd)
print(even)