def add(x, y):
    return (x + y)

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error: Division by zero"
    return x / y

while True:
    try:
    
        num1_input = float(input("Enter Your First Number: "))
        num2_input = float(input("Enter Your Second Number: "))

    except ValueError as e:
        print("Invalid Input. Please enter numeric values.")
        continue

    choices = ["*","/","-","+"]
    operation = input("Select the operation  * + - / \nOr any other key for Exit: ")
    
    if operation in choices:
        
        if operation == "+":
                print("Result:", add(num1_input, num2_input))
        elif operation == "-":
                print("Result:", subtract(num1_input, num2_input))
        elif operation == "*":
                print("Result:", multiply(num1_input, num2_input))
        elif operation == "/":
                print("Result:", divide(num1_input, num2_input))
    else:
        break        
        
    

