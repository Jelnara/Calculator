def Add(x,y):
    return x + y
def Subtract(x,y):
    return x - y
def Multiply(x,y):
    return x * y
def Divide(x,y):
    if y == 0:
        return "Error: Division by zero"
    return x / y
def Modulo(x,y):
    if y == 0:
        return "Error: Division by zero"
    return x % y
print("Select operation:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
print("5. Modulo")
while True:
    choice = int(input("Enter choice (1/2/3/4/5): "))
    if choice in [1, 2, 3, 4, 5]:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        if choice == 1:
            print(num1, "+", num2, "=", Add(num1, num2))
        elif choice == 2:
            print(num1, "-", num2, "=", Subtract(num1, num2))
        elif choice == 3:
            print(num1, "*", num2, "=", Multiply(num1, num2))
        elif choice == 4:
            print(num1, "/", num2, "=", Divide(num1, num2))
        elif choice == 5:
            print(num1, "%", num2, "=", Modulo(num1, num2))
    else:
        print("Invalid input. Please enter a number between 1 and 5.")