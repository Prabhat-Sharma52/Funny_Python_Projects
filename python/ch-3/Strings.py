#types to write Strings:
print("hi")
print('hi')
print('''hi''')
#Concatenation os string:
print("Hello " + "World") # Output: Hello World
# Length of String:
print(len("Ramayana")) # Output: 8
# Indexing:
# Each character in a string has a position (index) starting from 0.
str = "Samosa"
print(str[0]) # S
print(str[3]) # o
# Practice Question 1
# Write a Python program that takes a user’s name as input and prints:
# 1. The first character
# 2. The last character
# 3. The total length of the name
username = "krish"
Name = username
print(Name[0])
print(Name[-1])
#slicing
Fruit = "Apple"
print(Fruit[:3])
print(Fruit[3:])
print(Fruit[1:4])
#Comman string method
print("samosa".upper())
print("SAMOSA".lower())
print("samosa".title())
print("samosa".count("samosa"))
print("samosa is tasty".replace("samosa","mango"))
print("samosa".capitalize())
#Formated strings
# f-Strings make it easy to include variables inside strings.
# Example:
name = "Parth sharma"
age = 14
print(f"My name is {name} and I am {age} years old.")
# Output:
# My name is Saumya Singh and I am 21 years old.
# Repetition:
print("Yum! " * 3) # → 'Yum! Yum! Yum! '


#1. Write a program that takes a sentence and prints:
# ● Total characters (len())
# ● Uppercase version
# ● Lowercase version
Scentence = input("Enter your scentence to find total char,upper version or lower version :")
print(f"There are {len(Scentence)} characters in your scentence.")
print(f"This is upper version {Scentence.upper()}")
print(f"This is lower version {Scentence.lower()}")
    