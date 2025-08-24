def result(a,b,c):
    if c == "+":
       return a + b
    elif c == "-":
       return a - b
    elif c == "*":
       return a * b
    elif c == "/":
       return a / b
    else:
       return "Operator can be only + or - or * or /"
    


a = int(input("Please enter first number: "))
b = int(input("Please enter second number: "))
c = input("Please enter operator (+ or - or * or /): ")

print("Result:", result(a, b, c))