# 02-programming- in- Python - Week 2

## Module 2

## Basic programming with Python


 Most of the lectures and the information of this chapter is a review from the first course " Python for Everybody"
 My notes are specific and mostly a recall or something very important i dont wanna miss.

 **Math and logical operateors:**
 and -> checks for both conditions to be True -> a>5 and a>10
 or -> check for a least one conditions to be True -> a>5 or b>10
 not -> Returns false if the result is True -> not(a>5)

 # Data Structures : 

Structure	       Looks like	           Ordered	       Can change	           Duplicates
List	           [1, 2, 3]	             Yes	          Yes	                Allowed
Tuple	           (1, 2, 3)	             Yes	       No(immutable)	        Allowed 
Set	               {1, 2, 3}	              No	          Yes	                Not allowed
Dictionary	{"name": "Nikos", "age": 30}	  Yes	          Yes	                Keys must be unique

**List Vs Set**  :    A list keeps order and allows duplicates. A set removes duplicates and has no order.
**List Vs Tuple** :   A tuple is an ordered collection of values, like a list, but it can't be changed after you create it.

Creating a tuple : Use round brackets () instead of square brackets []. A tuple with one item needs a trailing comma, otherwise Python doesn't see it as a tuple:
single = ("red",)   # tuple
not_tuple = ("red") # just a string


# Set:
Use a **set** when you only care about which values exist, not their order or how many times they appear.
When NOT to use a set: when order matters, when you need duplicates (like counting repeated scores), or when you need to access by position (my_list[0]).
Rule of thumb: list for an ordered collection, set for unique values and fast membership checks.
 
# Dictionairies: 
**Looping** :


for key in person:                      # keys only
    print(key)

for key, value in person.items():       # keys and values
    print(key, value)

Keys must be unique. A repeated key overwrites the earlier value.
Keys must be unchangeable: strings, numbers or tuples. Not lists.
Values can be anything: numbers, strings, lists, even other dictionaries.

Dictionary = labeled data: key: value.
Access with dict[key] or dict.get(key).
Add/change with dict[key] = value.
Loop pairs with .items().
Keys are unique.    

# *args and **kwargs: 

They let a function accept any number of arguments, so you don't have to know in advance how many will be passed.

# *args: any number of normal arguments
python
def add_all(*args):
    print(args)
    return sum(args)

print(add_all(1, 2, 3, 4))

Output:

(1, 2, 3, 4)
10
* in front of the parameter name means "collect all the extra values passed in."
args is the name of the variable inside the function. It holds them as a tuple, so you can loop over it like any tuple.
sum() is a built-in that adds up everything in a tuple or list.
python
def show_all(*args):
    for item in args:
        print(item)

show_all("red", "green", "blue")

# **kwargs: any number of named arguments

kwargs = "keyword arguments", which are arguments passed as name=value.

python
def show_person(**kwargs):
    print(kwargs)

show_person(name="Nikos", age=30)

Output:

{'name': 'Nikos', 'age': 30}
** means "collect all the name=value pairs."
kwargs holds them as a dictionary: the names become keys and the values become values.
So you loop through it the way you learned for dictionaries:
python
def show_person(**kwargs):
    for key, value in kwargs.items():
        print(key, ":", value)

show_person(name="Nikos", age=30, city="Thessaloniki")



# File handling in Python

**File handling** = reading data from files and writing data to files, so it is kept after the program ends.

1. Opening a file with open()
python
with open('notes.txt', 'r') as file:
    content = file.read()
'notes.txt' is the file name (or path).
'r' is the mode: what you want to do with the file.
as file gives the open file a variable name, so you can use it inside the block.
with closes the file automatically when the block ends, even if an error happens. Always prefer with.
2. Modes
Mode	Meaning	If the file doesn't exist
'r'	Read (default)	FileNotFoundError
'w'	Write: erases existing content	Creates it
'a'	Append: adds to the end	Creates it

Be careful with 'w': it wipes the file as soon as you open it.

3. Reading
python
with open('notes.txt', 'r') as file:
    print(file.read())         # the whole file as one string
python
with open('notes.txt', 'r') as file:
    print(file.readline())     # only one line (the first)
python
with open('notes.txt', 'r') as file:
    lines = file.readlines()   # a list, one item per line

Best way to go through a file: loop over it. This is the same for loop you know:

python
with open('notes.txt', 'r') as file:
    for line in file:
        print(line.strip())    # strip() removes the \n at the end of each line
4. Writing
python
with open('output.txt', 'w') as file:
    file.write("Hello\n")
    file.write("Second line\n")
write() does not add a new line for you. You add \n yourself.
It only accepts strings. For numbers, use str(5).
5. Appending
python
with open('output.txt', 'a') as file:
    file.write("Added at the end\n")
6. Handling a missing file

This connects to your try/except lesson. The file comes from outside your code, so you can't be sure it exists:

python
try:
    with open('data.txt', 'r') as file:
        print(file.read())
except FileNotFoundError:
    print("Sorry, that file was not found")
7. Common mistakes
Using 'w' when you meant 'a' (the old content is lost).
Forgetting \n in write(), so everything lands on one line.
Reading the file after the with block ended (it's closed, so you get a ValueError).
Wrong file path: Python looks in the folder you run it from.
In a nutshell
Use with open(name, mode) as file:.
'r' read, 'w' overwrite, 'a' add to the end.
Read with read(), readlines(), or a for line in file loop.
Write with write(), and add \n yourself.
Wrap in try/except FileNotFoundError when the file might not exist.


# except FileNotFoundError as e:

try:
    with open('menu.txt', 'r') as file:
        print(file.read())
except FileNotFoundError as e:
    print("Error", e)

    as e gives the error itself a variable name. Python creates an error object that holds the details of what went wrong, and e is the name you use to access it inside the except block.
e is just a convention (short for "error" or "exception"). You could write as error and it would work the same.as e lets you catch the error's details in a variable, so you can print them or use them.



# Creating a file


You create a file by opening it in a mode that makes it if it doesn't exist: 'w' (write) or 'a' (append). There is no separate "create" command.

1. Basic example
python
with open('shopping.txt', 'w') as file:
    file.write("milk\n")
    file.write("bread\n")
'shopping.txt' is the name of the new file. It is created in the folder you run Python from.
'w' means write. If the file doesn't exist, Python creates it.
file.write(...) puts text into the file.
\n starts a new line. write() doesn't add one for you.
with closes the file automatically at the end of the block.

After running it, a new file shopping.txt appears in your project folder (look in the explorer on the left).

2. Modes that create a file
Mode	If the file doesn't exist	If it already exists
'w'	Creates it	Erases everything, then writes
'a'	Creates it	Adds to the end
'x'	Creates it	Raises FileExistsError

'x' is the safe option when you want to create a file only if it's new, so you can't overwrite anything by accident.

3. Only strings can be written
python
age = 30
file.write("Age: " + str(age) + "\n")   # convert the number with str()
4. Example with a list and a for loop
python
items = ["milk", "bread", "eggs"]

with open('shopping.txt', 'w') as file:
    for item in items:
        file.write(item + "\n")

The loop writes one item per line. The file will contain:

milk
bread
eggs
5. Check by reading it back
python
with open('shopping.txt', 'r') as file:
    print(file.read())
6. Using 'x' with try/except

This connects to your last lesson:

python
try:
    with open('shopping.txt', 'x') as file:
        file.write("milk\n")
except FileExistsError as e:
    print("File already exists:", e)

The first run creates the file. Run it a second time and you'll see the message instead of a crash.

In a nutshell
open(name, 'w') creates the file (and wipes it if it exists).
open(name, 'a') creates it or adds to the end.
open(name, 'x') creates it only if it's new.
Use write() with strings and add \n yourself.
Always use with so the file closes properly.