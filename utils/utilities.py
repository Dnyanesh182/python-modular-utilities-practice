def greet(name):
    return f"Hello {name}, welcome to the modular system."

def multiply(a, b):
    return a * b


if __name__ == "__main__":
    print("Utility module is running as a script")

    name = input("Enter your name: ")
    print(greet(name))

    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    print("Multiplication:", multiply(num1, num2))