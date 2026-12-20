# Q2. Long city names cities = ["Lahore", "Multan", "Karachi", "Quetta", "Peshawar", "Bahawalpur"] Print only the cities with more than 6 letters. Expected: Karachi, Peshawar, Bahawalpur

cities = ["Lahore", "Multan", "Karachi", "Quetta", "Peshawar", "Bahawalpur"] 
for word in cities:
    if  len(word)> 6: 
        print(word)