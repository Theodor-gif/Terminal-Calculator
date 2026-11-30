numOne = 0
numTwo = 0
total = 0
loop = False
loopSymbol = False
desicionLoop = False


while not loop:
    numOne = float(input("Write the first number: "))
    while not loopSymbol:
        symbol = input("Write the math symbol: ")
        if symbol == "+" or symbol == "-" or symbol == "*" or symbol == "/": 
            loopSymbol = True
        else:
            print("The calculator accept only those symbol (+, -, *, /).")
            loopSymbol = False
    numTwo = float(input("Write the second number: "))
    if symbol == "+":
        total = numOne + numTwo
        print(total)
        while not desicionLoop:
            desicion = input("You want to count something else (y/n): ")
            if desicion == "y" or desicion == "n":
                desicionLoop = True
            else:
                print("The calculator accept here only (y/n)")
                desicion = ""
                desicionLoop = False
        if desicion == "y":
            loop = False
            loopSymbol = False
            desicionLoop = False
        else:
            numOne = 0
            numTwo = 0
            symbol = ""
            loop = True
            print("Thank you for using this calculator")
    elif symbol == "-":
        total = numOne - numTwo
        print(total)
        while not desicionLoop:
            desicion = input("You want to count something else (y/n): ")
            if desicion == "y" or desicion == "n":
                desicionLoop = True
            else:
                print("The calculator accept here only (y/n)")
                desicion = ""
                desicionLoop = False
        if desicion == "y":
            loop = False
            loopSymbol = False
            desicionLoop = False
        else:
            numOne = 0
            numTwo = 0
            symbol = ""
            loop = True
            print("Thank you for using this calculator")
    elif symbol == "*":
        total = numOne * numTwo
        print(total)
        while not desicionLoop:
            desicion = input("You want to count something else (y/n): ")
            if desicion == "y" or desicion == "n":
                desicionLoop = True
            else:
                print("The calculator accept here only (y/n)")
                desicion = ""
                desicionLoop = False
        if desicion == "y":
            loop = False
            loopSymbol = False
            desicionLoop = False
        else:
            numOne = 0
            numTwo = 0
            symbol = ""
            loop = True
            print("Thank you for using this calculator")
    elif symbol == "/":
        total = numOne / numTwo
        print(total)
        while not desicionLoop:
            desicion = input("You want to count something else (y/n): ")
            if desicion == "y" or desicion == "n":
                desicionLoop = True
            else:
                print("The calculator accept here only (y/n)")
                desicion = ""
                desicionLoop = False
        if desicion == "y":
            loop = False
            loopSymbol = False
            desicionLoop = False
        else:
            numOne = 0
            numTwo = 0
            symbol = ""
            loop = True
            print("Thank you for using this calculator")
