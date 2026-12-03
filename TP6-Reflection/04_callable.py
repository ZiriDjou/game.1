
# Exercise 7: Modifying a function's code

def test():
    return "Original function"

print(test())

test.__code__ = (lambda: "Modified function").__code__

print(test())


# Exercise 8: __call__() and callable()

class Product:
    def __call__(self, a, b):
        print("Product:", a * b)


ans = Product()
ans(10, 20)

print("Is str callable?", callable(str))
print("Is len callable?", callable(len))
print("Is list callable?", callable(list))
print("Is 10 callable?", callable(10))
