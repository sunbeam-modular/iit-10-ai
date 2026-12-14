
num1 = int(input("enter num1: "))
num2 = int(input("enter num2: "))

# import calculator
# result1 = calculator.add(num1, num2)
# print(f"add() : {result1}")
# result2 = calculator.subtract(num1, num2)
# print(f"subtract() : {result2}")
# result3 = calculator.multiply(num1, num2)
# print(f"multiply() : {result3}")

# from calculator import add, subtract, multiply
from calculator import *
result1 = add(num1, num2)
print(f"add() : {result1}")
result2 = subtract(num1, num2)
print(f"subtract() : {result2}")
result3 = multiply(num1, num2)
print(f"multiply() : {result3}")
