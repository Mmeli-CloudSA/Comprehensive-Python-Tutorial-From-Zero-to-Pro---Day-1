"""
COMPREHENSIVE PYTHON TUTORIAL
A complete guide from basics to advanced concepts
ENHANCED VERSION WITH DICTIONARIES, SETS, AND MORE
"""

def print_section(title):
    """Helper function to print section headers"""
    print(f"\n{'='*60}")
    print(f" {title}")
    print(f"{'='*60}")

print_section("STARTING PYTHON TUTORIAL")

print_section("PYTHON VARIABLES")

# Basic Variable Assignment
x = 5
y = 8
print("Basic variables:")
print(f"x = {x}, y = {y}")

# Multiple Variable Assignment
print("\nMultiple variable assignment:")
x, y, z = "apple", "banana", "cherry"
print(f"x = {x}, y = {y}, z = {z}")

# Unpacking from list
fruits = ["apple", "banana", "cherry"]
x, y, z = fruits
print(f"Unpacked: x = {x}, y = {y}, z = {z}")

# Variable swapping
a, b = 10, 20
print(f"Before swap: a = {a}, b = {b}")
a, b = b, a
print(f"After swap: a = {a}, b = {b}")

print_section("STRING OPERATIONS")

# String basics
x = "Python is awesome"
print(x)

# String concatenation
x = "Python "
y = "is "
z = "awesome"
print(x + y + z)

# Number operations
x = 5
y = 10
print(f"Number addition: {x} + {y} = {x + y}")

# Mixed type concatenation
print("Mixed types: " + str(x) + " plus " + str(y) + " equals " + str(x+y))

print_section("VARIABLE SCOPE")

# Global and local variables
global_var = "awesome"

def myfunc():
    print("Inside function: Python is " + global_var)

def another_func():
    local_var = "fantastic"
    print("Inside another_func: Python is " + local_var)

myfunc()
another_func()

print_section("DATA TYPES")

# Checking data types
x = 5
print(f"Type of x = {x} is: {type(x)}")

# Various data types
variables = [5, 5.0, "5", [5], {5}, True, None]
print("\nDifferent data types:")
for var in variables:
    print(f"Value: {var} -> Type: {type(var)}")

print_section("PYTHON NUMBERS")

# Number types
x = 1      # int
y = 2.8    # float
z = 1j     # complex
w = 10_000_000  # Large number with underscores

print(f"Integer: {x} -> {type(x)}")
print(f"Float: {y} -> {type(y)}")
print(f"Complex: {z} -> {type(z)}")
print(f"Large number: {w}")

# Number operations
a, b = 10, 3
print(f"\nNumber operations with {a} and {b}:")
print(f"Addition: {a} + {b} = {a + b}")
print(f"Subtraction: {a} - {b} = {a - b}")
print(f"Multiplication: {a} * {b} = {a * b}")
print(f"Division: {a} / {b} = {a / b}")
print(f"Floor Division: {a} // {b} = {a // b}")
print(f"Modulus: {a} % {b} = {a % b}")
print(f"Exponentiation: {a} ** {b} = {a ** b}")

print_section("TYPE CASTING")

# Integer casting
print("Integer casting:")
x = int(1); y = int(2.8); z = int("3")
print(f"int(1) = {x}, int(2.8) = {y}, int('3') = {z}")

# Float casting
print("\nFloat casting:")
x = float(1); y = float(2.8); z = float("3"); w = float("4.2")
print(f"float(1) = {x}, float(2.8) = {y}, float('3') = {z}, float('4.2') = {w}")

# String casting
print("\nString casting:")
x = str("s1"); y = str(2); z = str(3.0)
print(f"str('s1') = '{x}', str(2) = '{y}', str(3.0) = '{z}'")

# Boolean casting
print("\nBoolean casting:")
print(f"bool(1) = {bool(1)}, bool(0) = {bool(0)}")
print(f"bool('') = {bool('')}, bool('Hi') = {bool('Hi')}")

print_section("STRING BASICS")

# String declaration
print("Double quotes: Hello")
print('Single quotes: Hello')

# Quotes inside quotes
print("It's alright")
print("He is called 'Johnny'")
print('He is called "Johnny"')

# Multiline strings
a = """Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua."""
print("Multiline string:")
print(a)

print_section("STRINGS AS ARRAYS")

# String indexing
a = "Hello, World!"
print(f"String: '{a}'")
print(f"a[4] = '{a[4]}'")
print(f"a[-1] = '{a[-1]}'")

# Looping through string
print("\nLooping through 'banana':")
for char in "banana":
    print(char, end=" ")
print()

# String length
print(f"\nLength of '{a}' is: {len(a)}")

print_section("STRING METHODS")

a = "Hello, World!"
print(f"Original: '{a}'")
print(f"Upper: '{a.upper()}'")
print(f"Lower: '{a.lower()}'")
print(f"Capitalize: '{a.capitalize()}'")
print(f"Title: '{a.title()}'")

# String manipulation
a = "   Hello, World!   "
print(f"\nWith spaces: '{a}'")
print(f"Strip: '{a.strip()}'")
print(f"Left strip: '{a.lstrip()}'")
print(f"Right strip: '{a.rstrip()}'")

# Replacement and splitting
a = "Hello, World!"
print(f"\nOriginal: '{a}'")
print(f"Replace H with J: '{a.replace('H', 'J')}'")
print(f"Split by comma: {a.split(',')}")
print(f"Split by space: {a.split()}")

# String checking
a = "Hello123"
print(f"\nString: '{a}'")
print(f"Is alpha: {a.isalpha()}")
print(f"Is alphanumeric: {a.isalnum()}")
print(f"Starts with 'He': {a.startswith('He')}")
print(f"Ends with '123': {a.endswith('123')}")

print_section("STRING SEARCHING")

txt = "The best things in life are free!"
print(f"Text: '{txt}'")
print(f"'free' in text: {'free' in txt}")
print(f"'expensive' in text: {'expensive' in txt}")

# Using in if statements
if "free" in txt:
    print("Yes, 'free' is present.")

# Check if NOT in string
if "expensive" not in txt:
    print("No, 'expensive' is NOT present.")

print_section("STRING SLICING")

b = "Hello, World!"
print(f"String: '{b}'")
print(f"b[2:5] = '{b[2:5]}'")
print(f"b[:5] = '{b[:5]}'")
print(f"b[2:] = '{b[2:]}'")
print(f"b[-5:-2] = '{b[-5:-2]}'")
print(f"b[::2] = '{b[::2]}'")
print(f"b[::-1] = '{b[::-1]}'")

print_section("STRING FORMATTING")

# String concatenation
a = "Hello"
b = "World"
c = a + " " + b
print(f"Concatenation: {c}")

# F-Strings
name = "John"
age = 36
txt = f"My name is {name}, I am {age}"
print(f"F-string: {txt}")

# Expressions in f-strings
price = 59
tax = 0.07
txt = f"The total price is {price * (1 + tax):.2f} dollars"
print(f"F-string with expression: {txt}")

# Format method
txt = "My name is {}, I am {}".format(name, age)
print(f"Format method: {txt}")

# Percentage formatting
txt = "My name is %s, I am %d" % (name, age)
print(f"Percentage formatting: {txt}")

print_section("ESCAPE CHARACTERS")

print("We are the so-called \"Vikings\" from the north.")
print("This is a backslash: \\")
print("First line\nSecond line")
print("Tab\tseparated")
print("Escape characters demonstrated above")

# Raw strings
print(r"Raw string: C:\Users\Name")

print_section("PYTHON BOOLEANS")

# Boolean comparisons
print(f"10 > 9: {10 > 9}")
print(f"10 == 9: {10 == 9}")
print(f"10 < 9: {10 < 9}")

# Boolean in conditions
a = 200
b = 33

if b > a:
    print("b is greater than a")
else:
    print("b is not greater than a")

# Truthy and Falsy values
print(f"\nTruthy/Falsy values:")
print(f"bool('Hello') = {bool('Hello')}")
print(f"bool(15) = {bool(15)}")
print(f"bool('') = {bool('')}")
print(f"bool(0) = {bool(0)}")
print(f"bool([]) = {bool([])}")
print(f"bool({{}}) = {bool({})}")
print(f"bool(None) = {bool(None)}")

print_section("ARITHMETIC OPERATORS")

x = 15
y = 4

print(f"{x} + {y} = {x + y}")
print(f"{x} - {y} = {x - y}")
print(f"{x} * {y} = {x * y}")
print(f"{x} / {y} = {x / y}")
print(f"{x} % {y} = {x % y}")
print(f"{x} ** {y} = {x ** y}")
print(f"{x} // {y} = {x // y}")

print_section("ASSIGNMENT OPERATORS")

# Basic assignment
x = 5
print(f"x = 5 -> x = {x}")

# Augmented assignment
x += 3
print(f"x += 3 -> x = {x}")

x -= 2
print(f"x -= 2 -> x = {x}")

x *= 2
print(f"x *= 2 -> x = {x}")

x /= 3
print(f"x /= 3 -> x = {x}")

# Walrus operator
numbers = [1, 2, 3, 4, 5]

# Traditional way
count = len(numbers)
if count > 3:
    print(f"Traditional: List has {count} elements")

# Using walrus operator
if (count := len(numbers)) > 3:
    print(f"Walrus operator: List has {count} elements")

print_section("COMPARISON OPERATORS")

x = 5
y = 3

print(f"{x} == {y}: {x == y}")
print(f"{x} != {y}: {x != y}")
print(f"{x} > {y}: {x > y}")
print(f"{x} < {y}: {x < y}")
print(f"{x} >= {y}: {x >= y}")
print(f"{x} <= {y}: {x <= y}")

print_section("CHAINING COMPARISON OPERATORS")

x = 5
print(f"1 < {x} < 10: {1 < x < 10}")
print(f"1 < {x} and {x} < 10: {1 < x and x < 10}")
print(f"1 <= {x} <= 10: {1 <= x <= 10}")

# Multiple chaining
y = 7
print(f"0 < {x} < {y} < 10: {0 < x < y < 10}")

print_section("LOGICAL OPERATORS")

x = 5
print(f"{x} > 0 and {x} < 10: {x > 0 and x < 10}")
print(f"{x} > 0 and {x} < 3: {x > 0 and x < 3}")
print(f"{x} > 0 or {x} < 3: {x > 0 or x < 3}")
print(f"not {x} > 0: {not x > 0}")

print_section("IDENTITY OPERATORS")

x = ["apple", "banana"]
y = ["apple", "banana"]
z = x

print(f"x is z: {x is z}")
print(f"x is y: {x is y}")
print(f"x == y: {x == y}")

# Identity with None
value = None
print(f"value is None: {value is None}")

# Identity with immutable types
a = 5
b = 5
print(f"a is b (small integers): {a is b}")

print_section("MEMBERSHIP OPERATORS")

fruits = ["apple", "banana", "cherry"]
print(f"fruits = {fruits}")
print(f"'banana' in fruits: {'banana' in fruits}")
print(f"'orange' in fruits: {'orange' in fruits}")
print(f"'banana' not in fruits: {'banana' not in fruits}")

# With strings
text = "Hello World"
print(f"'Hello' in '{text}': {'Hello' in text}")

# With dictionaries
person = {"name": "John", "age": 30}
print(f"person = {person}")
print(f"'name' in person: {'name' in person}")
print(f"'John' in person: {'John' in person}")

print_section("BITWISE OPERATORS")

a = 6    # Binary: 0110
b = 3    # Binary: 0011

print(f"Binary: {a} = 0110, {b} = 0011")
print(f"{a} | {b} = {a | b}  (OR: 0110 | 0011 = 0111)")
print(f"{a} & {b} = {a & b}  (AND: 0110 & 0011 = 0010)")
print(f"{a} ^ {b} = {a ^ b}  (XOR: 0110 ^ 0011 = 0101)")
print(f"~{a} = {~a}  (NOT: ~0110 = 1001)")
print(f"{a} << 1 = {a << 1}  (Left shift: 0110 << 1 = 1100)")
print(f"{a} >> 1 = {a >> 1}  (Right shift: 0110 >> 1 = 0011)")

# Practical bitwise example
def is_even(n):
    return (n & 1) == 0

print(f"\nBitwise even check:")
print(f"is_even(4): {is_even(4)}")
print(f"is_even(5): {is_even(5)}")

print_section("PYTHON LISTS")

mylist = ["apple", "banana", "cherry"]
print(f"My list: {mylist}")

# List Length
thislist = ["apple", "banana", "cherry"]
print(f"List length: {len(thislist)}")

# List Items - Data Types
list1 = ["apple", "banana", "cherry"]
list2 = [1, 5, 7, 9, 3]
list3 = [True, False, False]
print(f"String list: {list1}")
print(f"Number list: {list2}")
print(f"Boolean list: {list3}")

# Access Items
thislist = ["apple", "banana", "cherry"]
print(f"Second item: {thislist[1]}")

# Negative Indexing
thislist = ["apple", "banana", "cherry"]
print(f"Last item: {thislist[-1]}")

# Range of Indexes
thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(f"Items 2-5: {thislist[2:5]}")

# Check if Item Exists
thislist = ["apple", "banana", "cherry"]
if "apple" in thislist:
    print("Yes, 'apple' is in the fruits list")

print_section("CHANGING LIST ITEMS")

# Change Item Value
thislist = ["apple", "banana", "cherry"]
thislist[1] = "blackcurrant"
print(f"After change: {thislist}")

# Change a Range of Item Values
thislist = ["apple", "banana", "cherry", "orange", "kiwi", "mango"]
thislist[1:3] = ["blackcurrant", "watermelon"]
print(f"After range change: {thislist}")

# Insert Items
thislist = ["apple", "banana", "cherry"]
thislist.insert(2, "watermelon")
print(f"After insert: {thislist}")

print_section("ADDING LIST ITEMS")

# Append Items
thislist = ["apple", "banana", "cherry"]
thislist.append("orange")
print(f"After append: {thislist}")

# Extend List
thislist = ["apple", "banana", "cherry"]
tropical = ["mango", "pineapple", "papaya"]
thislist.extend(tropical)
print(f"After extend: {thislist}")

# Add Any Iterable
thislist = ["apple", "banana", "cherry"]
thistuple = ("kiwi", "orange")
thislist.extend(thistuple)
print(f"After tuple extend: {thislist}")

print_section("REMOVING LIST ITEMS")

# Remove Specified Item
thislist = ["apple", "banana", "cherry"]
thislist.remove("banana")
print(f"After remove: {thislist}")

# Remove Specified Index
thislist = ["apple", "banana", "cherry"]
thislist.pop(1)
print(f"After pop: {thislist}")

# Clear the list
thislist = ["apple", "banana", "cherry"]
thislist.clear()
print(f"After clear: {thislist}")

print_section("LOOPING THROUGH LISTS")

# For loop
thislist = ["apple", "banana", "cherry"]
print("For loop:")
for x in thislist:
    print(f"  - {x}")

# Loop Through Index Numbers
thislist = ["apple", "banana", "cherry"]
print("Index loop:")
for i in range(len(thislist)):
    print(f"  - Index {i}: {thislist[i]}")

# While Loop
thislist = ["apple", "banana", "cherry"]
print("While loop:")
i = 0
while i < len(thislist):
    print(f"  - {thislist[i]}")
    i = i + 1

# List Comprehension for printing
thislist = ["apple", "banana", "cherry"]
print("List comprehension print:")
[print(f"  - {x}") for x in thislist]

print_section("LIST COMPREHENSION")

# Basic list comprehension
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = []

for x in fruits:
    if "a" in x:
        newlist.append(x)

print(f"Fruits with 'a': {newlist}")

# List comprehension syntax demonstration
print("\nList Comprehension Examples:")

# Condition example
newlist = [x for x in fruits if x != "apple"]
print(f"Without apple: {newlist}")

# Iterable example
newlist = [x for x in range(10)]
print(f"Numbers 0-9: {newlist}")

# Expression example
newlist = [x.upper() for x in fruits]
print(f"Uppercase fruits: {newlist}")

# Multiple conditions
newlist = [x for x in range(20) if x % 2 == 0 if x % 3 == 0]
print(f"Numbers divisible by 2 and 3: {newlist}")

print_section("SORTING LISTS")

# Sort Alphanumerically
thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
thislist.sort()
print(f"Sorted: {thislist}")

# Sort Descending
thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
thislist.sort(reverse=True)
print(f"Reverse sorted: {thislist}")

# Customize Sort Function
def myfunc(n):
    return abs(n - 50)

thislist = [100, 50, 65, 82, 23]
thislist.sort(key=myfunc)
print(f"Custom sort: {thislist}")

# Case Insensitive Sort
thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.sort()
print(f"Case sensitive sort: {thislist}")

thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.sort(key=str.lower)
print(f"Case insensitive sort: {thislist}")

# Reverse Order
thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.reverse()
print(f"Reversed: {thislist}")

print_section("COPYING LISTS")

# Copy method
thislist = ["apple", "banana", "cherry"]
mylist = thislist.copy()
print(f"Copy: {mylist}")

# Using the list() Method
thislist = ["apple", "banana", "cherry"]
mylist = list(thislist)
print(f"List constructor: {mylist}")

# Use the slice Operator
thislist = ["apple", "banana", "cherry"]
mylist = thislist[:]
print(f"Slice copy: {mylist}")

print_section("JOINING LISTS")

# Join Two Lists
list1 = ["a", "b", "c"]
list2 = [1, 2, 3]
list3 = list1 + list2
print(f"Joined lists: {list3}")

# Using extend
list1 = ["a", "b", "c"]
list2 = [1, 2, 3]
list1.extend(list2)
print(f"Extended list: {list1}")

print_section("PYTHON TUPLES")

# Basic tuple creation
thistuple = ("apple", "banana", "cherry")
print(f"Basic tuple: {thistuple}")

# Tuple with one item (note the comma)
thistuple = ("apple",)
print(f"Single item tuple: {thistuple} -> Type: {type(thistuple)}")

# NOT a tuple (missing comma)
thistuple = ("apple")
print(f"Not a tuple: {thistuple} -> Type: {type(thistuple)}")

# Different data types in tuples
tuple1 = ("apple", "banana", "cherry")
tuple2 = (1, 5, 7, 9, 3)
tuple3 = (True, False, False)
print(f"String tuple: {tuple1}")
print(f"Number tuple: {tuple2}")
print(f"Boolean tuple: {tuple3}")

# Tuple constructor
thistuple = tuple(("apple", "banana", "cherry"))
print(f"Tuple constructor: {thistuple}")

# Access Tuple Items
thistuple = ("apple", "banana", "cherry")
print(f"Second item: {thistuple[1]}")

# Negative Indexing
thistuple = ("apple", "banana", "cherry")
print(f"Last item: {thistuple[-1]}")

# Range of Indexes
thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
print(f"Items 2-5: {thistuple[2:5]}")

# Range of Negative Indexes
thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
print(f"Items -4 to -1: {thistuple[-4:-1]}")

# Check if Item Exists
thistuple = ("apple", "banana", "cherry")
if "apple" in thistuple:
    print("Yes, 'apple' is in the fruits tuple")

print_section("MODIFYING TUPLES")

# Change Tuple Values (by converting to list)
x = ("apple", "banana", "cherry")
y = list(x)
y[1] = "kiwi"
x = tuple(y)
print(f"After modification: {x}")

# Add Items (by converting to list)
thistuple = ("apple", "banana", "cherry")
y = list(thistuple)
y.append("orange")
thistuple = tuple(y)
print(f"After adding item: {thistuple}")

# Remove Items (by converting to list)
thistuple = ("apple", "banana", "cherry")
y = list(thistuple)
y.remove("apple")
thistuple = tuple(y)
print(f"After removing apple: {thistuple}")

print_section("TUPLE UNPACKING")

# Unpack Tuple
fruits = ("apple", "banana", "cherry")
(green, yellow, red) = fruits
print(f"Unpacked: green={green}, yellow={yellow}, red={red}")

# Using Asterisk*
fruits = ("apple", "banana", "cherry", "strawberry", "raspberry")
(green, yellow, *red) = fruits
print(f"With asterisk: green={green}, yellow={yellow}, red={red}")

print_section("LOOPING THROUGH TUPLES")

# For loop
thistuple = ("apple", "banana", "cherry")
print("For loop:")
for x in thistuple:
    print(f"  - {x}")

# Loop Through the Index Numbers
thistuple = ("apple", "banana", "cherry")
print("Index loop:")
for i in range(len(thistuple)):
    print(f"  - Index {i}: {thistuple[i]}")

# Using a While Loop
thistuple = ("apple", "banana", "cherry")
print("While loop:")
i = 0
while i < len(thistuple):
    print(f"  - {thistuple[i]}")
    i = i + 1

print_section("JOINING TUPLES")

# Join Two Tuples
tuple1 = ("a", "b", "c")
tuple2 = (1, 2, 3)
tuple3 = tuple1 + tuple2
print(f"Joined tuples: {tuple3}")

# Multiply Tuples
fruits = ("apple", "banana", "cherry")
mytuple = fruits * 2
print(f"Multiplied tuple: {mytuple}")

print_section("PYTHON DICTIONARIES - COMPREHENSIVE")

# Creating dictionaries
print("Creating Dictionaries:")
person = {
    "name": "Alice",
    "age": 30,
    "city": "New York",
    "is_student": False
}
print(f"Person: {person}")

# Using dict() constructor
person2 = dict(name="Bob", age=25, city="London")
print(f"Person2: {person2}")

# Accessing values
print(f"\nAccessing Dictionary Values:")
print(f"Name: {person['name']}")
print(f"Age: {person.get('age')}")
print(f"Country: {person.get('country', 'Not specified')}")

# Dictionary methods
print(f"\nDictionary Methods:")
print(f"Keys: {list(person.keys())}")
print(f"Values: {list(person.values())}")
print(f"Items: {list(person.items())}")

# Modifying dictionaries
print(f"\nModifying Dictionaries:")
person["email"] = "alice@example.com"
person["age"] = 31
print(f"After modifications: {person}")

# Removing items
print(f"\nRemoving Items:")
email = person.pop("email")
print(f"Removed email: {email}")
print(f"After pop: {person}")

# Dictionary comprehension
print(f"\nDictionary Comprehension:")
squares = {x: x**2 for x in range(1, 6)}
print(f"Squares: {squares}")

# Nested dictionaries
print(f"\nNested Dictionaries:")
company = {
    "employee1": {
        "name": "Alice",
        "position": "Developer",
        "skills": ["Python", "JavaScript"]
    },
    "employee2": {
        "name": "Bob", 
        "position": "Designer",
        "skills": ["UI/UX", "Figma"]
    }
}
print(f"Company structure: {company}")

print_section("PYTHON SETS - COMPREHENSIVE")

# Creating sets
print("Creating Sets:")
fruits_set = {"apple", "banana", "cherry", "apple"}  # Duplicates removed
numbers_set = set([1, 2, 3, 4, 5, 5, 5])  # From list

print(f"Fruits set: {fruits_set}")
print(f"Numbers set: {numbers_set}")

# Set operations
print(f"\nSet Operations:")
set_a = {1, 2, 3, 4, 5}
set_b = {4, 5, 6, 7, 8}

print(f"Set A: {set_a}")
print(f"Set B: {set_b}")
print(f"Union: {set_a | set_b}")
print(f"Intersection: {set_a & set_b}")
print(f"Difference (A-B): {set_a - set_b}")
print(f"Symmetric Difference: {set_a ^ set_b}")

# Set methods
print(f"\nSet Methods:")
fruits_set.add("orange")
fruits_set.remove("banana")
print(f"After modifications: {fruits_set}")

# Frozenset (immutable set)
print(f"\nFrozenset:")
frozen = frozenset(["apple", "banana", "cherry"])
print(f"Frozen set: {frozen}")
print(f"Type: {type(frozen)}")

print_section("BASIC ERROR HANDLING")

# Try-except example
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero!")

# Type conversion with error handling
try:
    number = int("abc")
except ValueError:
    print("Cannot convert 'abc' to integer")

# Multiple exceptions
try:
    # This will cause a ValueError
    num = int("not_a_number")
except (ValueError, TypeError) as e:
    print(f"Error occurred: {e}")

print_section("PRACTICAL EXAMPLES")

# Email validation (simplified)
email = "user@example.com"
if "@" in email and "." in email:
    print(f"'{email}' looks like a valid email")
else:
    print(f"'{email}' doesn't look like a valid email")

# Simple calculator function
def simple_calculator(a, b, operation):
    if operation == "+":
        return a + b
    elif operation == "-":
        return a - b
    elif operation == "*":
        return a * b
    elif operation == "/":
        return a / b if b != 0 else "Error: Division by zero"
    else:
        return "Error: Invalid operation"

result = simple_calculator(10, 5, "+")
print(f"10 + 5 = {result}")

# Password strength checker (basic)
def check_password_strength(password):
    if len(password) < 8:
        return "Weak: Password too short"
    elif password.isalpha():
        return "Weak: Password should contain numbers"
    elif password.isnumeric():
        return "Weak: Password should contain letters"
    else:
        return "Strong: Good password"

print(f"Password 'abc123': {check_password_strength('abc123')}")
print(f"Password 'strongpass123': {check_password_strength('strongpass123')}")

print_section("PYTHON BEST PRACTICES")

# Python naming conventions
snake_case_variable = "Python uses snake_case for variables"
CONSTANT_VARIABLE = "Constants are in UPPER_CASE"

print(f"snake_case: {snake_case_variable}")
print(f"CONSTANT: {CONSTANT_VARIABLE}")

# List comprehensions vs loops (performance)
print("\nPerformance comparison:")

# Traditional loop
squares = []
for i in range(5):
    squares.append(i**2)
print(f"Traditional: {squares}")

# List comprehension (more Pythonic)
squares = [i**2 for i in range(5)]
print(f"Comprehension: {squares}")

print_section("CONCLUSION")

print("🎉 TUTORIAL COMPLETED SUCCESSFULLY! 🎉")
print("\nYou've learned:")
print("✓ Variables and Data Types")
print("✓ Strings and String Operations") 
print("✓ Numbers and Arithmetic Operations")
print("✓ Boolean Logic and Comparisons")
print("✓ Lists and List Operations")
print("✓ Tuples and Tuple Operations")
print("✓ Dictionaries and Dictionary Operations")
print("✓ Sets and Set Operations")
print("✓ Basic Error Handling")
print("✓ Python Best Practices")

print(f"\n{'='*60}")
print("Congratulations! You now have a solid foundation in Python!")
print("Continue practicing and building projects to reinforce your learning.")
print(f"{'='*60}")

# Final demonstration - putting it all together
print("\n🎯 FINAL DEMONSTRATION: Student Management System")

def calculate_grades(students):
    """Calculate average grades for students"""
    results = {}
    for student, grades in students.items():
        average_grade = sum(grades) / len(grades)
        results[student] = {
            'grades': grades,
            'average': round(average_grade, 2),
            'status': 'Pass' if average_grade >= 60 else 'Fail'
        }
    return results

def analyze_class_performance(grade_results):
    """Analyze overall class performance"""
    averages = [data['average'] for data in grade_results.values()]
    return {
        'class_average': round(sum(averages) / len(averages), 2),
        'highest_score': max(averages),
        'lowest_score': min(averages),
        'passing_students': sum(1 for data in grade_results.values() if data['status'] == 'Pass')
    }

# Sample data using dictionaries
students = {
    "Alice": [85, 90, 78, 92],
    "Bob": [45, 58, 60, 52],
    "Charlie": [95, 88, 92, 96],
    "Diana": [75, 82, 79, 85]
}

# Calculate results
grade_results = calculate_grades(students)
class_analysis = analyze_class_performance(grade_results)

# Display results
print("Student Grade Results:")
for student, data in grade_results.items():
    print(f"{student}: Grades={data['grades']}, Average={data['average']}, Status={data['status']}")

print(f"\nClass Analysis:")
print(f"Class Average: {class_analysis['class_average']}")
print(f"Highest Score: {class_analysis['highest_score']}")
print(f"Lowest Score: {class_analysis['lowest_score']}")
print(f"Passing Students: {class_analysis['passing_students']}/{len(students)}")

print("\n" + "="*60)
print("THANK YOU FOR COMPLETING THIS PYTHON TUTORIAL!")
print("="*60)

print("\n📚 WHAT'S NEXT?")
print("• Practice with small projects")
print("• Learn about Python modules and packages") 
print("• Explore web frameworks like Flask or Django")
print("• Study data analysis with Pandas and NumPy")
print("• Build something you're passionate about!")

print(f"\n{'🎊' * 30}")
print("HAPPY CODING! 🐍")
print(f"{'🎊' * 30}")