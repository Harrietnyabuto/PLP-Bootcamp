def quiz_game():
    print("Welcome to the Quiz Game! 🎮")
    print("You will be asked a series of questions.")
    print("Answer them correctly to win! 🏆\n")
    
    score = 0
    questions = [
        {"question": "What is the capital of France?", "answer": "Paris"},
        {"question": "What is 2 + 2?", "answer": "4"},
        {"question": "What is the largest planet in our solar system?", "answer": "Jupiter"}
    ]
    
    for q in questions:
        user_answer = input(q["question"] + " ")
        if user_answer.strip().lower() == q["answer"].strip().lower():
            print("✅ Correct!\n")
            score += 1
        else:
            print(f"❌ Wrong! The correct answer was: {q['answer']}\n")
    
    print(f"🎉 Your final score is: {score}/{len(questions)}\n")

# Loop to allow replay
while True:
    quiz_game()
    play_again = input("Do you want to play again? (yes/no): ").strip().lower()
    if play_again != "yes":
        print("Thanks for playing! 👋")
        break

# File Operations Example
# 1. Write Greeting App to projects.txt
file = open("projects.txt", "w" , encoding="utf-8")
file.write("""# Personalized Greeting App 👋
name = input("Enter your name: ")
color = input("What is your favorite color? ")

print(f"Hello, {name}! Your favorite color, {color}, is awesome!")""")
file.close()

# 2. Append Quiz Game to projects.txt
file = open("projects.txt", "a" , encoding="utf-8")
file.write("""

# Simple Quiz Game 🎮
def quiz_game():
    print("Welcome to the Quiz Game!")
    print("You will be asked a series of questions.")
    print("Answer them correctly to win!")
    
    score = 0
    questions = [
        {"question": "What is the capital of France?", "answer": "Paris"},
        {"question": "What is 2 + 2?", "answer": "4"},
        {"question": "What is the largest planet in our solar system?", "answer": "Jupiter"}
    ]
    
    for q in questions:
        user_answer = input(q["question"] + " ")
        if user_answer.strip().lower() == q["answer"].strip().lower():
            print("Correct!")
            score += 1
        else:
            print("Wrong! The correct answer was:", q["answer"])
    
    print(f"Your final score is: {score}/{len(questions)}")
           
           # Loop to allow replay
while True:
    quiz_game()
    play_again = input("Do you want to play again? (yes/no): ").strip().lower()
    if play_again != "yes":
        print("Thanks for playing! 👋")
        break
""")
file.close()

print()
# Random Joke Generator

import random
# Function to tell a joke
def joke():
    print("Welcome to #Random Joke Generator! 🤣")

    jokes = [
        "Why do programmers prefer dark mode? Because light attracts bugs!",
        "Why did the Python developer go broke? Because he kept using 'import this'.",
        "Why don’t you trust functions? Because they always return something!",
        "I told my computer I needed a break… it said 'No problem, I’ll go to sleep.'",
        "Why was the JavaScript developer sad? Because they didn’t know how to 'null' their feelings."
    ]

    # pick a random joke
    print("Ready for laughs?? 🤣🤣🤣🤣")
    while True:
        print("\n" + random.choice(jokes))  # show a random joke
        choice = input("Press Enter for another joke, or type 'q' to quit: ")
        if choice.lower() == "q":
            print("Goodbye! Come back for more laughs soon 😄")
            break

# run the function
joke()

    


# 2. Append RJG to projects.txt
file = open("projects.txt", "a" , encoding="utf-8")
file.write(""" 
import random
# Function to tell a joke
def joke():
    print("Welcome to #Random Joke Generator! 🤣")

    jokes = [
        "Why do programmers prefer dark mode? Because light attracts bugs!",
        "Why did the Python developer go broke? Because he kept using 'import this'.",
        "Why don’t you trust functions? Because they always return something!",
        "I told my computer I needed a break… it said 'No problem, I’ll go to sleep.'",
        "Why was the JavaScript developer sad? Because they didn’t know how to 'null' their feelings."
    ]

    # pick a random joke
    print("Ready for laughs?? 🤣🤣🤣🤣")
    while True:
        print("\n" + random.choice(jokes))  # show a random joke
        choice = input("Press Enter for another joke, or type 'q' to quit: ")
        if choice.lower() == "q":
            print("Goodbye! Come back for more laughs soon 😄")
            break

# run/call the function
joke()
""")
file.close()

print()

def calc():
    print("Making calculations easy!")
    name = input("What is your name? ")

    while True:
        quiz = input(f"Hi {name}, would you like us to do some math today? (yes/no): ").lower()
        if quiz != "yes":
            print("Okay, goodbye!")
            break

        # ask for numbers and operation
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        op = input("Enter operation (+, -, *, /): ")

        # perform operation
        if op == "+":
            result = num1 + num2
        elif op == "-":
            result = num1 - num2
        elif op == "*":
            result = num1 * num2
        elif op == "/":
            if num2 != 0:
                result = num1 / num2
            else:
                print("Error: Division by zero is not allowed.")
                continue
        else:
            print("Invalid operation. Try again.")
            continue

        print(f"{num1} {op} {num2} = {result}")
# call the function
calc()

file = open("projects.txt", "a" , encoding="utf-8")
file.write("""
def calc():
    print("Making calculations easy!")
    name = input("What is your name? ")

    while True:
        quiz = input(f"Hi {name}, would you like us to do some math today? (yes/no): ").lower()
        if quiz != "yes":
            print("Okay, goodbye!")
            break

        # ask for numbers and operation
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        op = input("Enter operation (+, -, *, /): ")

        # perform operation
        if op == "+":
            result = num1 + num2
        elif op == "-":
            result = num1 - num2
        elif op == "*":
            result = num1 * num2
        elif op == "/":
            if num2 != 0:
                result = num1 / num2
            else:
                print("Error: Division by zero is not allowed.")
                continue
        else:
            print("Invalid operation. Try again.")
            continue

        print(f"{num1} {op} {num2} = {result}")
# call the function
calc()
 """)
file.close()