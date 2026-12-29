# Today's task: word counter (Python for Everybody: strings and dictionaries)

# Write a function count_words(text, min_length) that returns a dictionary showing how many times each word appears, counting only words with at least min_length letters.

# Requirements

# Use a for loop.
# Ignore capitals, so "Tea" and "tea" are the same word.
# Keep the function pure: no input() or print() inside it.
# Call it and print the result outside the function.

# Test

# python
# text = "Tea or coffee I like tea and I like coffee but tea wins"
# print(count_words(text, 3))

# Expected output

# {'tea': 3, 'coffee': 2, 'like': 2, 'and': 1, 'but': 1, 'wins': 1}

# Bonus: print the most frequent word.

def count_words(text, min_length):
    words_lst = text.lower().split()
    counts = {}
    for l in words_lst:
        if len(l) >= min_length:
            if l in counts:
                counts[l] += 1
            else:
                counts[l] = 1
    return counts            
    

text = "Tea or coffee I like tea and I like coffee but tea wins"

print(count_words(text, 3))

