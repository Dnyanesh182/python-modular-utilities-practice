from utils.utilities import greet_user, add_numbers

name = input("Enter your name: ")
print(greet_user(name))

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

result = add_numbers(num1, num2)

print("Sum:", result)