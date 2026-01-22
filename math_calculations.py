# =============================================================================
# Program: Math Module Calculations
# Description: This program uses the math module to calculate square root,
#              natural logarithm, and sine of a number.
# Module: Functions & Modules in Python
# =============================================================================

# Import the math module - it provides mathematical functions
import math


def main():
    """
    Main function that performs mathematical calculations using the math module.
    """
    
    try:
        # Ask the user to enter a number
        user_input = input("Enter a number: ")
        number = float(user_input)
        
        # Check if the number is valid for all operations
        if number <= 0:
            print("Error: Please enter a positive number greater than 0.")
            print("(Square root and logarithm require positive numbers)")
        else:
            # Calculate square root using math.sqrt()
            square_root = math.sqrt(number)
            print(f"Square root: {square_root}")
            
            # Calculate natural logarithm (log base e) using math.log()
            logarithm = math.log(number)
            print(f"Logarithm: {logarithm}")
            
            # Calculate sine of the number (in radians) using math.sin()
            sine_value = math.sin(number)
            print(f"Sine: {sine_value}")
    
    except ValueError:
        # Handle invalid input (non-numeric)
        print("Error: Please enter a valid number.")


# Run the program
if __name__ == "__main__":
    main()
