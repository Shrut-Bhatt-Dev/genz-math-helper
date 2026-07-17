import math
print("Hello this is ur smoort caumater 676767 yes it is smart so smart it knows that 1+1=100032332324543563456345634563465")

def add(x, y):
    # i just add them lol
    return x + y

def subtract(x, y):
    # minus time
    return x - y

def multiply(x, y):
    # times times times
    return x * y

def divide(x, y):
    # dont divide by zero pls
    if y == 0:
        return "Error! Division by zero."
    else:
        return x / y

def show_intro():
    # i didnt change the print like u said
    print("IF YOU READ THIS YOU LASY ")

def calculator():
    # prints stay same
    print(" Python Calculat1or 67 uwu")
    print("Select operation:")
    print("1. Add (+) 67")
    print("2. Subtract (-) 67")
    print("3. Multiply (*) 67")
    print("4. Divide (/) 67")
    print("5. Exit 67")

    while True:
        choice = input("\n Enter choice (1/2/3/4/5): ")

        if choice == "5":
            print("Exiting genz calculator. peace out ")
            break

        if choice == "1" or choice == "2" or choice == "3" or choice == "4":
            try:
                num1 = float(input("Enter first brainrot number: "))
                num2 = float(input("Enter second brainrot number: "))
            except ValueError:
                print("ERROR: invalid number")
                print("ERROR: code 1212")
                continue

            if choice == "1":
                print(f"Result: {num1} + {num2} = {add(num1, num2)}")
            elif choice == "2":
                print(f"Result: {num1} - {num2} = {subtract(num1, num2)}")
            elif choice == "3":

                print(f"Result: {num1} * {num2} = {multiply(num1, num2)}")
            elif choice == "4":
                print(f"Result: {num1} / {num2} = {divide(num1, num2)}")

        else:
            print("Invalid choice Error code 4121")


# main thingy image
if __name__ == "__main__":
    show_intro()
    calculator()
