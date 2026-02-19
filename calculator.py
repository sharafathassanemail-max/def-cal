def calc(num1,num2,opr):
    while True:
        num1=int(input("Enter number 1: "))
        num2=int(input("Enter number 2: "))
        opr=input("chose one opreator: [+, -, /, *] --[ ")
        if opr=="+":
            cal=num1+num2
            var="Addition"
        elif opr=="-":
            cal=num1-num2
            var="Subtraction"
        elif opr=="/":
            cal=num1/num2
            var="Divide"
        elif opr=="*":
            cal=num1*num2
            var="Multiplication"
        else:
            cal="Wronge Input"
        print(f"This is {var} of {num1} and {num2} which is:{cal}")
        rerun=input("Do You want to continue? (yes/no)").lower()
        if rerun=="yes":
            continue
        else:
            print("Thank You")
            break
        
calc(32,48,"+")
