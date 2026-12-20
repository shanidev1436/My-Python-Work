students = [
    ("Ali", 85),
    ("Sara", 92),
    ("Ahmed", 76),
    ("Hina", 64)
]

for name, marks in students:
    print(f"{name} scored {marks}")


topper = max(students, key=lambda x: x[1])

print(f"Topper is {topper[0]} with {topper[1]} marks")

passed = [name for name, marks in students if marks >= 70]
print("Passed students:", passed)
