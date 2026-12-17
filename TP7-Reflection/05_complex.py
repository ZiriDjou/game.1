
from math import sqrt


class ComplexIt:
    def __init__(self, real, imag=0):
        self.real = real
        self.imag = imag

    def __add__(self, other):
        if isinstance(other, (int, float)):
            other = ComplexIt(other)
        return ComplexIt(self.real + other.real,
                         self.imag + other.imag)

    def __sub__(self, other):
        if isinstance(other, (int, float)):
            other = ComplexIt(other)
        return ComplexIt(self.real - other.real,
                         self.imag - other.imag)

    def __mul__(self, other):
        if isinstance(other, (int, float)):
            other = ComplexIt(other)
        return ComplexIt(
            self.real * other.real - self.imag * other.imag,
            self.real * other.imag + self.imag * other.real
        )

    def __truediv__(self, other):
        if isinstance(other, (int, float)):
            other = ComplexIt(other)
        denominator = other.real**2 + other.imag**2
        if denominator == 0:
            raise ZeroDivisionError("Division by zero")
        return ComplexIt(
            (self.real * other.real + self.imag * other.imag) / denominator,
            (self.imag * other.real - self.real * other.imag) / denominator
        )

    def __abs__(self):
        return sqrt(self.real**2 + self.imag**2)

    def __neg__(self):
        return ComplexIt(-self.real, -self.imag)

    def __eq__(self, other):
        if isinstance(other, (int, float)):
            other = ComplexIt(other)
        return self.real == other.real and self.imag == other.imag

    def __ne__(self, other):
        return not self == other

    def __str__(self):
        return f"{self.real} + {self.imag}i"

    def __repr__(self):
        return f"ComplexIt({self.real}, {self.imag})"

    def __pow__(self, power):
        if not isinstance(power, int) or power < 0:
            raise ValueError("Power must be a non-negative integer")
        result = ComplexIt(1)
        for _ in range(power):
            result = result * self
        return result

    def __lt__(self, other):
        return abs(self) < abs(other)

    def __le__(self, other):
        return abs(self) <= abs(other)

    def __gt__(self, other):
        return abs(self) > abs(other)

    def __ge__(self, other):
        return abs(self) >= abs(other)


# Tests
a = ComplexIt(2, 3)
b = ComplexIt(4, 5)

print("a =", a)
print("b =", b)
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)
print("Absolute value:", abs(a))
print("Negative:", -a)
print("Equality:", a == b)
print("Inequality:", a != b)
print("Power:", a ** 2)
print("a < b:", a < b)
print("a > b:", a > b)

print("Addition with a real number:", a + 4.5)
