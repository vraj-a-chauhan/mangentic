# calculator/pkg/calculator.py

from collections.abc import Callable # Import Callable for type hinting


class Calculator:
    def __init__(self) -> None:
        # Define the supported operators and their corresponding lambda functions
        self.operators: dict[str, Callable[[float, float], float]] = {
            "+": lambda a, b: a + b,
            "-": lambda a, b: a - b,
            "*": lambda a, b: a * b,
            "/": lambda a, b: a / b,
        }
        # Define the precedence of operators for evaluation order
        self.precedence: dict[str, int] = {
            "+": 2,  # Addition has precedence 2
            "-": 1,  # Subtraction has precedence 1
            "*": 3,  # Multiplication has precedence 3
            "/": 3,  # Division has precedence 3
        }

    def evaluate(self, expression: str) -> float | None:
        # Return None if the expression is empty or just whitespace
        if not expression or expression.isspace():
            return None
        # Split the expression into tokens and evaluate using infix notation
        tokens = expression.strip().split()
        return self._evaluate_infix(tokens)

    def _evaluate_infix(self, tokens: list[str]) -> float:
        values: list[float] = []  # Stack to store numerical values
        operators: list[str] = []  # Stack to store operators

        for token in tokens:
            if token in self.operators:
                # Process operators based on precedence
                while (
                    operators
                    and operators[-1] in self.operators
                    and self.precedence[operators[-1]] >= self.precedence[token]
                ):
                    self._apply_operator(operators, values)
                operators.append(token) # Add current operator to stack
            else:
                try:
                    values.append(float(token)) # Convert token to float and add to values stack
                except ValueError:
                    raise ValueError(f"invalid token: {token}") # Raise error for invalid tokens

        # Apply any remaining operators
        while operators:
            self._apply_operator(operators, values)

        if len(values) != 1:
            raise ValueError("invalid expression") # Raise error for invalid expressions

        return values[0] # The final result is the only value left in the stack

    def _apply_operator(self, operators: list[str], values: list[float]) -> None:
        if not operators:
            return # Do nothing if no operators are left

        operator = operators.pop() # Get the last operator
        if len(values) < 2:
            raise ValueError(f"not enough operands for operator {operator}") # Raise error if not enough operands

        b = values.pop() # Get the second operand
        a = values.pop() # Get the first operand
        values.append(self.operators[operator](a, b)) # Apply the operation and add result to values stack