
#6. Mini Project - Calculator
print("Welcome to Simple Calculator")
num1 = float(input("Enter first number: "))
num2 = float(input("Enter second number: "))
print("Choose operation: +, -, *, / ")
op = input("Enter operation: ")
if op=="+" : print("Sum of num1 & num2 is",num1+num2)
elif op=="-" : print("Difference of num1 & num2 is",num1-num2)
elif op=="*" : print("Product of num1 & num2 is",num1*num2)
elif op=="/"  : 
    if num2!=0 : print("Quotent of num1 & num2 is",num1/num2)
    else : print("Error! Division by zero is not allowed.")
else :
 print("Invalid operation selected.")

