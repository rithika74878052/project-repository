def read_number(msg):
    while True:
        try:
            return float(input(msg + ": "))
        except ValueError:
            print("Please enter a valid number!")

def calculator():
    print("\n--- Calculator ---")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    choice = input("Pick 1-4: ")

    a = read_number("First number")
    b = read_number("Second number")

    if choice == "1":
        print("Result:", a + b)
    elif choice == "2":
        print("Result:", a - b)
    elif choice == "3":
        print("Result:", a * b)
    elif choice == "4":
        if b == 0:
            print("Cannot divide by 0!")
        else:
            print("Result:", a / b)
    else:
        print("Please pick a number 1 to 4")

def converter():
    print("\n--- Unit Converter ---")
    print("5. Celsius to Fahrenheit")
    print("6. Fahrenheit to Celsius")
    print("7. Km to Miles")
    print("8. Kg to Pounds")
    choice = input("Pick 5-8: ")

    if choice == "5":
        c = read_number("Celsius")
        print("Result:", (c * 9/5) + 32, "F")
    elif choice == "6":
        f = read_number("Fahrenheit")
        print("Result:", (f - 32) * 5/9, "C")
    elif choice == "7":
        km = read_number("Kilometers")
        print("Result:", km * 0.621371, "Miles")
    elif choice == "8":
        kg = read_number("Kilograms")
        print("Result:", kg * 2.20462, "Pounds")
    else:
        print("Please pick a number 5 to 8")

def main():
    while True:
        print("\n==== Interactive Calculator & Unit Converter ====")
        print("1-4 : Calculator")
        print("5-8 : Converter")
        print("0 : Exit")
        ch = input("Enter your choice: ")

        if ch == "0":
            print("Bye!")
            break
        elif ch in ["1", "2", "3", "4"]:
            # calculator ku choice-a pass panna
            # simple-a direct call pannalam
            calculator_with_choice(ch)
        elif ch in ["5", "6", "7", "8"]:
            converter_with_choice(ch)
        else:
            print("Please pick a number 0 to 8")

# Calculator / Converter-a choice oda call panna helpers
def calculator_with_choice(choice):
    a = read_number("First number")
    b = read_number("Second number")
    if choice == "1":
        print("Result:", a + b)
    elif choice == "2":
        print("Result:", a - b)
    elif choice == "3":
        print("Result:", a * b)
    elif choice == "4":
        print("Result:", a / b if b != 0 else "Cannot divide by 0!")

def converter_with_choice(choice):
    if choice == "5":
        c = read_number("Celsius")
        print("Result:", (c * 9/5) + 32, "F")
    elif choice == "6":
        f = read_number("Fahrenheit")
        print("Result:", (f - 32) * 5/9, "C")
    elif choice == "7":
        km = read_number("Kilometers")
        print("Result:", km * 0.621371, "Miles")
    elif choice == "8":
        kg = read_number("Kilograms")
        print("Result:", kg * 2.20462, "Pounds")

if __name__ == "__main__":
    main()