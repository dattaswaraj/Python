'''2. 
 Write a program using 
1. 
match case that simulates a simple calculator.
 Ask the user for two numbers and an operation (+, -, *, /).
 2. 
Perform the operation using 
match case '''
a=int(input("Enter First number:"))
b=int(input("Enter the Second Number:"))
operation=input("Choose operation: ")

match operation:
    case "sum":
        print(a+b)
    case "subtract":
        print(a-b) 
    case "multiply":
        print(a/b)    
    case "divide":
        print(a/b)        


            