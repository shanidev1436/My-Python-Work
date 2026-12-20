# Q3. Highest and lowest price prices = [450, 1200, 300, 980, 75] Find the highest and lowest price with a loop. Don’t use max() or min(). Expected: Highest: 1200, Lowest: 75
prices = [450, 1200, 300, 980, 75]
lowest_price = prices[0]
highest_price = prices[0]

for price in prices:
    if price > highest_price:
        highest_price = price  
    if price < lowest_price:
        lowest_price = price   

print("Lowest price:", lowest_price)
print("Highest price:", highest_price)



