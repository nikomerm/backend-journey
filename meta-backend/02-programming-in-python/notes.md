# 02-programming- in- Python - Week 1

## Τι έμαθα

## Παράδειγμα κώδικα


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