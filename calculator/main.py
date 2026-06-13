# calculator/main.py
# This is the main file for the calculator application. It handles command-line arguments,
# evaluates expressions using the Calculator class, and formats the output.

import sys # Import the sys module for command-line arguments
from pkg.calculator import Calculator # Import the Calculator class
from pkg.render import format_json_output # Import the format_json_output function


def main() -> None:
    # Initialize the Calculator
    calculator = Calculator()

    # Check if an expression is provided as a command-line argument
    if len(sys.argv) <= 1:
        print("Calculator App") # Print app title
        print('Usage: python main.py "<expression>"') # Print usage instructions
        print('Example: python main.py "3 + 5"') # Print example usage
        return

    # Join all command-line arguments to form the expression
    expression = " ".join(sys.argv[1:])
    try:
        # Evaluate the expression
        result = calculator.evaluate(expression)
        if result is not None:
            # Format and print the result if evaluation is successful
            to_print = format_json_output(expression, result)
            print(to_print)
        else:
            # Handle cases where the expression is empty or whitespace only
            print("Error: Expression is empty or contains only whitespace.")
    except Exception as e:
        # Catch and print any errors during expression evaluation
        print(f"Error: {e}")


if __name__ == "__main__":
    # Ensure main() is called only when the script is executed directly
    main()