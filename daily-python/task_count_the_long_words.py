# Task: Count the long words

# Write a function count_long_words(words, min_length):

# words: a list of strings
# min_length: a number

# It must:
# Use a for loop over words.
# Count the words whose length is at least min_length. (Hint: len(word) gives the length.)
# return the count.

# Test:
# print(count_long_words(["server", "ip", "browser", "http", "database"], 6))

# Expected output: 3

def count_long_words(words, min_length):
    count  = 0
    for word in words:
        if len(word) >= min_length:
            count = count + 1
    return count
        


print(count_long_words(["server", "ip", "browser", "http", "database"], 6))
print(count_long_words(["a", "bb", "ccc"], 2))

#What you practised: a function with parameters, a for loop, len(), a counter, and return