#bad_caluculator.py
# bad_calculator.py

class Calculator:
    def calculates(self, a, b, operation):
        if operation == "add":
            return a + b
        elif operation == "subtract":
            return a - b
        elif operation == "multiply":
            return a * b
        elif operation == "divide":
            if b == 0:
                raise ValueError("Division by zero!")
            return a / b
        else:
            raise ValueError("Invalid operation")


# Example usage
if __name__ == "__main__":
    calc = Calculator()

    print("10 + 5 =", calc.calculates(10, 5, "add"))
    print("10 - 5 =", calc.calculates(10, 5, "subtract"))
    print("10 * 5 =", calc.calculates(10, 5, "multiply"))
    print("10 / 5 =", calc.calculates(10, 5, "divide"))