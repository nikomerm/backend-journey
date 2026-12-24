# scores = [72, 45, 88, 91, 33, 60, 55, 79]
# Create a function called check_scores that takes two parameters: a list of scores and a pass_mark.
# Inside the function, create a variable passed and set it to 0.
# Inside the function, use a for loop to go through every score in the list.
# Inside the loop, add a condition:
# If the score is greater than or equal to pass_mark, print "Pass: " and the score, then add 1 to passed.
# Otherwise, print "Fail: " and the score.
# After the loop (still inside the function), return the value of passed.
# Outside the function, call it with scores and a pass mark of 60, store the result in a variable called total_passed, and print "Students who passed:" followed by total_passed.

# Bonus: call the function a second time with a pass mark of 80 and see how the result changes.

def check_scores(scores, pass_mark):
    passed = 0
    for s in scores:
        if s >= pass_mark:
            print("Pass: ", s)
            passed += 1
        else:
            print("Fail: ", s)
    return passed

            
scores = [72, 45, 88, 91, 33, 60, 55, 79]
total_passed = check_scores(scores, pass_mark=60)
print("Students who passed: ", total_passed)
