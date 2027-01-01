import math

result = 0.0
print("******Welcome to Calculator****")

num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

operator = input("Enter the operator: ")

if operator == '+' :
    result = num1 + num2
    print(f"The result is: {result:.2f}")

elif operator == '-' :
    result = num1 - num2
    print(f"The result is: {result:.2f}")

elif operator == '*' :
    result = num1 * num2
    print(f"The result is: {result:.2f}")

elif operator == '/' :
    result = num1 / num2
    print("The result is: {result:.2f}")

else :
    print("Invalid input!")

