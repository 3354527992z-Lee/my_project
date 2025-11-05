num1 = float(input("enter a number:"))
op = input("enter operator:")
num2 = float(input("enter second number:"))

def operator():
    if op == "+":
        return 1
    elif op == "-":
        return 2
    elif op == "*":
        return 3
    elif op == "/":
        return 4
    else:
        return 0
    
def add(num1, num2):
    count = num1 + num2
    return count

def subtract(num1, num2):
    count = num1 * num2

def mainloop(num1, num2):
    op = operator()
    if op == 1:
        count = num1 + num2  
        print("num1 + num2 = " + str(count))

    elif op == 2:
        count = num1 - num2  
        print("num1 - num2 = " + str(count))

    elif op == 3:
        count = num1 * num2  
        print("num1 * num2 = " + str(count))

    elif op == 4:
        count = num1 / num2  
        print("num1 / num2 = " + str(count))

    else: 
        print("its error")

mainloop(num1, num2)

