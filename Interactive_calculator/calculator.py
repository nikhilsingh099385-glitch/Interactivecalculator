# Interactive Calculator & Unit Converter
# Project 01 - InternCircle

# Function for taking valid number input
def get_number(message):
    while True:
        try:
            number = float(input(message))
            return number
        except ValueError:
            print("Invalid input! Please enter a number.")


# Calculator Function
def calculator():
    print("\n--- BASIC CALCULATOR ---")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    choice = input("Enter your choice (1-4): ")

    num1 = get_number("Enter first number: ")
    num2 = get_number("Enter second number: ")

    if choice == "1":
        print("Result =", num1 + num2)

    elif choice == "2":
        print("Result =", num1 - num2)

    elif choice == "3":
        print("Result =", num1 * num2)

    elif choice == "4":
        if num2 == 0:
            print("Error! Cannot divide by zero.")
        else:
            print("Result =", num1 / num2)

    else:
        print("Invalid choice!")


# Unit Converter Function
def unit_converter():
    print("\n--- UNIT CONVERTER ---")
    print("1. Kilometer to Miles")
    print("2. Celsius to Fahrenheit")

    choice = input("Enter your choice (1-2): ")

    if choice == "1":
        km = get_number("Enter kilometers: ")
        miles = km * 0.621371
        print("Miles =", round(miles, 2))

    elif choice == "2":
        celsius = get_number("Enter Celsius: ")
        fahrenheit = (celsius * 9/5) + 32
        print("Fahrenheit =", round(fahrenheit, 2))

    else:
        print("Invalid choice!")


# Main Program
while True:
    print("\n==============================")
    print(" INTERACTIVE CALCULATOR")
    print("       & UNIT CONVERTER")
    print("==============================")
    print("1. Calculator")
    print("2. Unit Converter")
    print("3. Exit")

    main_choice = input("Enter your choice (1-3): ")

    if main_choice == "1":
        calculator()

    elif main_choice == "2":
        unit_converter()

    elif main_choice == "3":
        print("Thank you for using the program!")
        break

    else:
        print("Invalid choice! Please try again.")