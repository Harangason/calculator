import operator

def calculate(user_input):
    list_operators = {
        "+": operator.add,
        "-": operator.sub,
        "*": operator.mul,
        "/": operator.truediv,
        "~": None
    }
           
    for op in list_operators:
        if op in user_input:
            operator_symbol = op
            break    

    if operator_symbol is None:
        return None

    if list_operators and not " " in user_input:
        parts = user_input.split(operator_symbol)

        var_1 = int(parts[0])
        var_2 = int(parts[1])
       
        if operator_symbol == "~": # Handle integer division and modulus separately after checking for the operator symbol elsewhere in the code 
            quotient = var_1 // var_2
            reminder = var_1 % var_2
            return f"Quotient: {quotient}, Remainder: {reminder}"  # Return the result as a string instead of a formatted string


        result = list_operators[operator_symbol](var_1, var_2) # Perform the calculation using the operator function from the list_operators dictionary
        return result
    
    return result


def how_many_calculations(howmany_calculations) -> int:
    try: # Convert the user input to an integer, if it fails, it will raise a ValueError and the program will exit. for example, the string contains "+,-*,/ or ~, the program will exit."
        howmany_calculations = int(howmany_calculations)
    except ValueError:
        print("Please enter a valid number.")
        return exit

    if int(howmany_calculations) == 0:
        print("Please enter a valid number.")
        return exit
    else:
        for i in range(int(howmany_calculations)):
            user_input = input("What do you want to calculate? ")
            result = calculate(user_input)
            print(f"Your result is: {result}")
        return int(howmany_calculations)


def main():
    print("Welcome to the Python calculator!")
    howmany_calculations = input("How many calculations do you want to do? ")
    how_many_calculations(howmany_calculations)
   


if __name__ == "__main__":
    main()
