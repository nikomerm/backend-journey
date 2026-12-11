# Today's task: Long words counter

# Goal: write a function that counts how many words in a list are long enough.

# Requirements:

# Create a function count_long_words with two parameters: words (a list) and min_length (a number).
# Inside, use a for loop to go through the list.
# If a word has at least min_length letters, add 1 to a counter.
# Return the counter (not the function's name, and not the list).
# Outside the function, call it and print the result with an f-string.

# Test with:

# python
# fruits = ["apple", "fig", "banana", "kiwi", "watermelon"]
# min_length = 5 should give 3
# min_length = 4 should give 4
# min_length = 10 should give 1

def count_long_words(words, min_length):
    counter = 0
    for words in words:
        if len(words) >= min_length:
            counter += 1
    return counter

fruits = ["apple", "fig", "banana", "kiwi", "watermelon"]
lengths  = [3, 5, 8]
for length in lengths:
    result = count_long_words(fruits, length)
    print(f"Words with at least {length} letters: {result}")

