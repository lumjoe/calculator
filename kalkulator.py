while True: 
     #numer input 1
     num1 = float(input ("Enter first number:"))

     #operator 
     operator = input("choose +,-,*, /, or **:")

     #number input 2
     num2 = float(input ("Enter second number:"))

     #math operaters
     if operator == "+":
          result = num1+num2
     elif operator == "-":
          result = num1 - num2
     elif operator == "*":
          result = num1 * num2
     elif operator == "**":
          result = num1 ** num2
     elif operator == "/":
          result = num1 / num2

     elif operator == "%": 
          result = num1 % num2
     else:
          print("Oops Try Again!")

     print(num1,operator, num2,"=", result)

     Again = (input ("continue ?" ))
     if Again == "no":
      breakpoint