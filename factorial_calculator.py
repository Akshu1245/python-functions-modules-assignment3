# =============================================================================
# Program: Factorial Calculator
# Description: This program defines a function to calculate the factorial
#              of a number using a loop.
# Module: Functions & Modules in Python
# =============================================================================

def factorial(number):
    """
    Calculate the factorial of a given number.
    
    Factorial of n (written as n!) = n × (n-1) × (n-2) × ... × 2 × 1
    For example: 5! = 5 × 4 × 3 × 2 × 1 = 120
    
    Args:
        number: A non-negative integer
        
    Returns:
        The factorial of the number
    """
    
    # Special case: factorial of 0 is 1
    if number == 0:
        return 1
    
    # Initialize result to 1
    result = 1
    
    # Multiply all numbers from 1 to the given number
    for i in range(1, number + 1):
        result = result * i
    
    return result


def main():
    """
    Main function that runs the factorial calculator program.
    """
    
    try:
        # Ask the user to enter a number
        user_input = input("Enter a number: ")
        number = int(user_input)
        
        # Check if the number is negative
        if number < 0:
            print("Error: Factorial is not defined for negative numbers.")
        else:
            # Call the factorial function and display the result
            result = factorial(number)
            print(f"Factorial of {number} is: {result}")
    
    except ValueError:
        # Handle invalid input (non-integer)
        print("Error: Please enter a valid integer.")


# Run the program
if __name__ == "__main__":
    main()
