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