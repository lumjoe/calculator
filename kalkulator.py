#numer input 1
num1 = int(input ("Enter first number:"))

#operator 
operator = input("choose +,-,*, /, or **:")

#number input 2
num2 = int(input ("Enter second number:"))



#math operaters
if operator == "+":
    print(num1, "+", num2, "=", num1 + num2)
elif operator == "-":
    print(num1, "-", num2,  "=", num1-num2 )
elif operator == "*":
    print(num1,"*", num2, "=", num1 * num2)
elif operator == "**":
    print(num1,"**", num2, "=", num1 ** num2)   
elif operator == "/":
    print(num1, "/", num2, "=", num1 / num2)    
else:
    print("Oops!, try again")
    