# 02-programming- in- Python - Week 3

## Module 3

## Programming paradigms

Idea: a program is a series of steps, run in order, with repeated work grouped into procedures (in Python, functions).
Building blocks

Sequence: lines run top to bottom.
Selection: if / elif / else.
Iteration: for, while.
Functions: take input, do a job, usually return a result.
Scope: local variables live inside a function, global ones outside.

Small programs, scripts and automation
Code that's easy to read and follow from start to end
Reusing logic (DRY: Don't Repeat Yourself)


# Functional progamming

To determine how to make code faster or perform better, you must be able to mesure it. Code is mesured by time and space.Time means the number of steps, how long it takes and space means the extra memory used.

**Pure Functions**:
Same input, same output. Every time.
No side effects. It changes nothing outside itself: no printing, no writing files, no editing global variables or the list you passed in.

**Benefits**

Easy to test: give an input, check the output.
Easy to debug: it can't secretly break something elsewhere.
Reusable and predictable: it doesn't depend on the rest of the program.

**Recursion** : Recursion is when a function calls itself to solve a smaller version of the same problem. 
Recursion shines with nested things: folders inside folders, comments with replies, tree structures. Also It is useful for complex problems with many branches, such as searching through file systems.
Advantages: Makes code neater, breaks complex tasks into simpler sub-problems, and can be easier to understand than nested loops.
Disadvantages: Can be harder to follow, memory-intensive, sometimes inefficient, and difficult to debug.

# Reversing a string on Python

1. The short way: slicing

text = "hello"
print(text[::-1])     # olleh

The slice format is [start:stop:step]. Leaving start and stop empty means "the whole string", and a step of -1 means "walk backwards".