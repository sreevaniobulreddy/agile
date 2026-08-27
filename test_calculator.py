# refactored_calculator.py

from abc import ABC, abstractmethod

# Base abstract class
class Operation(ABC):
    @abstractmethod
    def execute(self, a, b):
        pass


# Individual operation classes
class Add(Operation):
    def execute(self, a, b):
        return a + b


class Subtract(Operation):
    def execute(self, a, b):
        return a - b


class Multiply(Operation):
    def execute(self, a, b):
        return a * b


class Divide(Operation):
    def execute(self, a, b):
        if b == 0:
            raise ValueError("Division by zero!")
        return a / b


# Calculator using composition
class Calculator:
    def __init__(self, operation: Operation):
        self.operation = operation

    def calculates(self, a, b):
        return self.operation.execute(a, b)


# Example usage
if __name__ == "__main__":
    add_calc = Calculator(Add())
    print("10 + 5 =", add_calc.calculates(10, 5))

    sub_calc = Calculator(Subtract())
    print("10 - 5 =", sub_calc.calculates(10, 5))

    mul_calc = Calculator(Multiply())
    print("10 * 5 =", mul_calc.calculates(10, 5))

    div_calc = Calculator(Divide())
    print("10 / 5 =", div_calc.calculates(10, 5))