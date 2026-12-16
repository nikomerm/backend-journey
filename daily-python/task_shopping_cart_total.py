# Write a function calculate_total(prices, discount_percent) that:

# 1.Takes a list of prices and a discount percent (e.g. 10 means 10%).
# 2.Uses a for loop to add up all the prices.
# 3.Applies the discount to the sum.
# 4.Returns the final total, rounded to 2 decimals.

# Bonus: Inside the same loop, count how many items cost more than 10, and print that number after the function runs. (Hint: you'll need to return two values.)

# prices = [20.50, 10.00, 5.25]
# print(calculate_total(prices, 10))   # expected: 32.17

def calculate_total(prices, discount_percent):
    total=0
    count=0
    for price in prices:
        total += price
        if price > 10:
            count = count + 1   
    final_total = total * (100 - discount_percent) / 100
    return round(final_total, 2), count


prices = [20.50, 10.00, 5.25]
result, expensive_items = calculate_total(prices,10)

print(result)
print(expensive_items)
print(calculate_total(prices, 10))