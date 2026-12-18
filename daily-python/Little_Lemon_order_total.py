# Today's task: Little Lemon order total

# Write a function calculate_total(prices, discount) that:

# Takes a list of prices and a discount percentage (e.g. 10 for 10%).
# Uses a for loop to add up all the prices.
# Applies the discount to the sum.
# Returns the final total.

# Test it with:

# python
# menu_prices = [8.5, 12, 6.75, 9]
# print(calculate_total(menu_prices, 10))

# The sum is 36.25, and after a 10% discount the result should be 32.625.

# Bonus: if discount is 0, it should still work and return the plain sum.


def calculate_total(prices, discount):
    total=0
    for price in prices:
        total +=price
       
    final_total = total * (100 - discount) / 100
    return final_total

menu_prices = [8.5, 12, 6.75, 9]
print(calculate_total(menu_prices, 10))

