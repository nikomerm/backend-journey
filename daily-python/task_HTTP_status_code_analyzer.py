# 07/12/2026
#Task descreption: Task: HTTP status code analyzer
# Write a function analyze_responses(codes, label):

# codes: a list of HTTP status codes
# label: a string naming the test run

# What it must do:

# Use a for loop to go through every code in codes.
# Count how many are:
# successful (200-299)
# client errors (400-499)
# server errors (500-599)
# Ignore any other code (e.g. 301).
# Print one line with the result.

# Test it with:

# python
# analyze_responses([200, 404, 200, 500, 301, 404, 200, 503], "Test run")

# Expected output:

# Test run: 3 successful, 2 client errors, 2 server errors

# Bonus: make the function return the three counts in a dictionary instead of printing, then print the dictionary outside the function.
#What you practised:a function with parameters, a for loop, if/elif with and, counters, f-strings, and return with a dictionary.

def analyze_responses(codes, label):
    successful = 0
    client_errors = 0
    server_errors = 0
    for i in codes:
        if i >= 200 and i <= 299:
            successful = successful + 1
        elif i >= 400 and i <= 499:
            client_errors = client_errors + 1
        elif i >= 500 and i <= 599:
            server_errors = server_errors + 1
    result = {"successful":successful , "client_errors": client_errors, "server_errors": server_errors}        
    return result


print(analyze_responses([110, 4010, 32, 39, 100, 288, 433, 600, 566, 200, 404], "Second run"))