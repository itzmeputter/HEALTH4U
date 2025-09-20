while True:
    a = float(input("Enter your mass in KG:"))
    b = float(input("Enter your height in metres:"))
    BMI = (a / (b*b))

    if BMI<18.5:
        print("Underweight")
    elif BMI>24.91:
        print("Overweight")
    else: 
        print("Healthy")
 
    next = input("Enter quit to end this: ")
    if next == "quit":
        break
    else:
        print("Try again")