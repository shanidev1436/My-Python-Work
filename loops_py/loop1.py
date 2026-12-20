# Q1. Pass or fail list marks = [78, 45, 92, 33, 67, 88] Loop through the list and print each mark with Pass (40 or above) or Fail. At the end, print how many students passed. Expected: 78 Pass … 33 Fail … and Passed: 5 

marks = [78, 45, 92, 33, 67, 88]
passed = 0
for mark in marks:
    if mark >= 40:
        print(mark, "Pass")
        passed += 1
    else:
        print(mark, "Fail")
print("Passed:", passed)
