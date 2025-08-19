site_name = "Power Learn Project"
print(site_name)


# Assigning new value to site_name
site_name = "I love coding 😊"
print(site_name)
print()
# Variable assignment examples
# Assigning multiple variables in one line
a,b,c = 5, 7, "Hello world"
print(a) # prints 5
print(b) # prints 5
print(c) # prints Hello World
print()
# Variable naming examples
# Variable names are case-sensitive
num = 55
Num = 510
print(num) #5
print(Num) #510
print()
# Variable types
# Integers and floats
num1 = 55
num2 = 5.3
print(num1)
print(num2)
print()
# List example
# Lists are mutable, meaning they can be changed after creation
languages = ["Python", "Dart", "Web", 23]
print(languages[1])
print()
# Tuple example
# Tuples are immutable, meaning they cannot be changed after creation
products = ('XBox', 499.99, "Habibi", 23)
print(products)
print()
# Accessing elements in a tuple
print(products[0])  # prints 'XBox'
products = ('XBox', 499.99, "Habibi", 23)
print(products[2])
print()
# Dictionary example
# Dictionaries are mutable and store key-value pairs
site_name = "Power Learn Project"
print(site_name)
print()
# Dictionary with string keys
student_ids = {112, 114, 117, 113}
print(student_ids)
print()
# Dictionary with mixed data types stored as key/value pairs  
student_info = {"name": "John", "age": 25, "is_student": True}
print(student_info)
capital_city = {"Kenya": "Nairobi", "Nigeria": "Lagos"}
print(capital_city)
print()

# Personalized Greeting App 👋
name = input("Enter your name: ")
color = input("What is your favorite color? ")

print(f"Hello, {name}! Your favorite color, {color}, is awesome!")

# File Operations Example
# 1. Write to a file
file = open("projects.txt","w" , encoding="utf-8")
file.write("""# 1. Personalized Greeting App 👋
name = input("Enter your name: ")
color = input("What is your favorite color? ")

print(f"Hello, {name}! Your favorite color, {color}, is awesome!")""")
file.close()

file = open("projects.txt", "r")
print(file.read())

print()

