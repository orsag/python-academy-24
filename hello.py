import math

# String data type

# literal assignment

first = "Dave"
greeting = "Hello world"
meaning = 42
meaningStr = str(42)

print(greeting)  # statement2

if meaning > 10:
    print("Right on!")
else:
    print("Not today")

# ternary
print("Ternary") if meaning > 10 else print("Hehe")

# types
print(type(greeting))
print(type(greeting) == str)
print(isinstance(greeting, str))

# constructor
pizza = str("Pepperoni")

# multiline
multiline = """
powerful
      wizard
"""

# string methods
print(greeting.lower())  # lows
print(greeting.upper())  # caps
print(greeting.title())  # capiptalize words
print(greeting.replace("world", "Martin"))
print(len(multiline))
print(multiline.strip())  # remove extra
print(multiline.rstrip())  # from right
print(multiline.lstrip())  # from left

# Build a menu
title = "menu".upper()
print(title.center(20, "="))
print("Coffee".ljust(16, ".") + "$1".rjust(4))
print("Muffin".ljust(16, ".") + "$2".rjust(4))
print("Cheesecake".ljust(16, ".") + "$4".rjust(4))

# string index values
print(first[1])
print(first[-1])
print(first[1:-1])
print(first[1:])

# Some methods return boolean data
print(first.startswith("D"))
print(first.endswith("Z"))


# Boolean data type
myvalue = True
x = bool(False)
print(type(x))
print(isinstance(myvalue, bool))

# Numeric data types

# integer type
price = 100
best_price = int(80)
print(type(price))
print(isinstance(best_price, int))

# float type
gpa = 3.28
y = float(1.14)
print(type(gpa))

# complex type
comp_value = 5 + 3j
print(type(comp_value))
print(comp_value.real)
print(comp_value.imag)

# Built-in functions for numbers

print(abs(gpa))
print(abs(gpa * -1))

print(round(gpa))

print(round(gpa, 1))


print(math.pi)
print(math.sqrt(64))
print(math.ceil(gpa))
print(math.floor(gpa))

# Casting a string to a number
zipcode = "10001"
zip_value = int(zipcode)
print(type(zip_value))

# Error if you attempt to cast incorrect data
# zip_value = int("New York")
