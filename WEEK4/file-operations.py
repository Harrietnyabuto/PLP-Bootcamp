# file-operations.py

# 1. Write to a file
#file = open("jsm-contacts.pdf","w")
#file.write("John Smith, 123-456-7890\n")
#file.write("Jane Doe, 987-654-3210\n")

# 2. Append more text
#with open("jsm-contacts.pdf", "a") as file:
    #file.write("Adding another line here.\n")

# 3. Read the entire file
file = open("example.txt","w")
file.write("John Smith, 123-456-7890\n")
file.write("Jane Doe, 987-654-3210\n")
file.close()

file = open("example.txt", "r")
content = file.read()
print("Reading file content:\n", content)

# 4. Read line by line
with open("example.txt", "r") as file:
    for i, line in enumerate(file, start=1):   # enumerate adds line numbers
        #print("Line:", line.strip())
        print(f"Line {i}: {line.strip()}")

#file = open("jsm-contacts.pdf", "r")
#print(file.read())
