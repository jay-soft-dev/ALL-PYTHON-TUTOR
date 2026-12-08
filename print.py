name = input("What is your name? ")
print(f"Hello, {name}! Let's check if a number is even or odd.")

number = int(input("Enter a whole number: "))

if number % 2 == 0:
    print(f"{number} is even.")
else:
    print(f"{number} is odd.")