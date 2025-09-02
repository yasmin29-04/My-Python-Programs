import calculation
def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def multiply(a,b):
    return a*b
def division(a,b):
    return a/b
from calculation import add,sub
from calculation import multiply,division
num1=float(input("Enter the first number:"))
num2=float(input("Enter the second number:"))
result_add = add(num1,num2)
result_sub = sub(num1,num2)
result_multiply = multiply(num1,num2)
result_division = division(num1,num2)
print("Addition:",result_add)
print("Subraction:",result_sub)
print("Multiplication:",result_multiply)
print("Division:",result_division)
