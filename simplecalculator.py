def add():
    result = num1 + num2
    print("The sum is:", result)

def sub():
    result = num1 - num2
    print("The difference is:", result) 

def mul():
    result = num1 * num2
    print("The product is:", result)

def div():
    result = num1 / num2
    print("The quotient is:", result)

op=input("Enter the operation (+, -, *, /): ")
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))
if op == "+":
    add()
elif op == "-":
    sub()
elif op == "/":
    div()
