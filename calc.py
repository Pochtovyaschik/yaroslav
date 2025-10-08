while (1 == 1):
    num1 = int(input("Type 1st number: "))
    num2 = int(input("Type 2nd number: "))

    char = str(input("Type action (+ or - or * or / or %): "))

    if(char == "+"):
        print(num1 + num2)
    elif(char == "-"):
        print(num1 - num2)
    elif(char == "*"):
        print(num1 * num2)
    elif(char == "/") and (num2 != 0):
        print(num1 / num2)
    elif(char == "%"):
        print(num1 % num2)
    else:
        print("Invalid operation!")