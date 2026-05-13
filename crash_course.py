# variables
name = "Krisna"
age = 30

print(name, "is", age, "years old")

# types and conversion type(variable)
model = "Rama"  # strings
age = 16  # integeres
temperature = 22.5  # floats
is_raining = False  # booleans
# str()
# int()
# float()
# bool()

# input function
answer = input("What is your age?\t")
birth_year = 2024 - int(answer)
# print("Your year of birth is", birth_year)

# formatted strings, string methods
# .title() - capitalize yeas word
# .capitalize() - capitalize the first letter only
# .upper() - uppercase
# .lower() -lowercase
result = f"Your year of birth is {birth_year}"
print(result.title())

# Lists, len(people)
people = ["Libra", "Taurus", "Aries", "Leo"]
print(people)
# append(newElem)
# remove('Libra')
# pop(0) - index to remove elem.
# sort - alphabetically or low to high

import random

chosen_sign = random.choice(people)
# print(chosen_sign)

# tuple - immutable list, cannot be changed
constellations = ("Libra", "Taurus", "Aries", "Leo")

# dictionary
brother = {"name": "Adam", "age": "30", "gender": "male", "weight": 75, "healthy": True}
print(f"My brother name is {brother['name']}")
print(brother.get("is_female"))  # neexistujuci key, necrashne program, vracia None
# .get(key)
# .keys()
# .values()

# range function
numbers = range(10)
print(list(numbers))  # [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
better_range = range(1, 16, 2)  # start, end, step
print(list(better_range))  # [1, 3, 5, 7, 9, 11, 13, 15]

# check if in the list
if "Gemini" not in constellations:
    print("Gemini is not in the constellations")
