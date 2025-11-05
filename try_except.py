
try: 
    num  = int(input("Enter a number :"))
    print(num)
except ZeroDivisionError:
    print("invalid by error")
except ValueError:
    print("invalide input")


