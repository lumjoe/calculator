previous_result = None
 
while True:
 
    # Choose whether to use the previous answer
    if previous_result is not None:
        choice = input(
            "\nUse previous answer (yes), start new (new), or quit (no)? "
        ).lower()
 
        if choice == "no":
            print("¡Adios!")
            break
 
        elif choice == "yes":
            num1 = previous_result
 
        elif choice == "new":
            try:
                num1 = float(input("Enter first number: "))
            except ValueError:
                print("ERROR: Please enter a valid number!")
                continue
 
        else:
            print("ERROR: Choose yes, new, or no!")
            continue
 
    else:
        try:
            num1 = float(input("Enter first number: "))
        except ValueError:
            print("ERROR: Please enter a valid number!")
            continue
 
    # operator (mathematic signs)
    operator = input("Choose +, -, *, /, %, or **: ")
    
    # Enter second number
    try:
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("ERROR: Please enter a valid number!")
        continue
    
    # calculations
    try:
        if operator == "+":
            result = num1 + num2
            
        elif operator == "-":
            result = num1 - num2
            
        elif operator == "*":
            result = num1 * num2
            
        elif operator == "/":
            result = num1 / num2
        
        elif operator == "%":
            result = num1 % num2
        
        elif operator == "**":
            result = num1 ** num2
        
        else:
            print("ERROR: Invalid operator!")
            continue    

        print(num1, operator, num2, "=", result)
 
        # Saved answer to use for next calculation
        previous_result = result
 
    except ZeroDivisionError:
        print("ERROR: Cannot divide by zero!")
    
    except (ValueError, OverflowError):
        print("ERROR: Invalid calculation!")
