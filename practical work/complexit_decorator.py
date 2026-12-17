
from complexit import ComplexIt

def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Before calling:", func.__name__)
        print("Arguments:", args, kwargs)

        result = func(*args, **kwargs)

        print("Result:", result)
        print("After calling:", func.__name__)

        return result

    return wrapper


# Apply the decorator to __add__
ComplexIt.__add__ = my_decorator(ComplexIt.__add__)


if __name__ == "__main__":
    a = ComplexIt(1, 5)
    b = ComplexIt(3, 2)

    print("a + b =", a + b)
