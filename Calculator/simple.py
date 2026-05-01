def add(a,b):
    return a + b

def substract(a,b):
    return a-b

def multiply(a,b):
    return a * b

def divide(a,b):

    if b == 0:
        return "Error: Zero Cannot be divide!"
    return a/b


def calculator():

    print("------------Simple Calculator -------------") 
    print("1.Add")
    print("2.Substract")
    print("3.Multiply")
    print("4.Divide")


    choice = input("Enter choice (1/2/3/4):")



    num1 = float(input("Enter First Number: "))
    num2 = float(input("Enter Second Number: "))        


    if choice == '1':
        print("Result=", add(num1,num2))
    elif choice == '2':
        print("Result=", substract(num1,num2))
    elif choice == '3':
        print("Result=" , multiply(num1,num2))
    elif choice == '4':
        print("Result=",divide(num1,num2))

    else:
        print("Invalid choice!")


calculator()                        