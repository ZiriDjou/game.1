
# Exercise 4: dir()

import random

print("Methods and attributes of random:")
print(dir(random))

my_list = [1, 2, 3]
print("\nMethods and attributes of a list:")
print(dir(my_list))


# Exercise 5: Class introspection

class Data:
    """Data Class"""
    d_id = 10


class SubData(Data):
    """SubData Class"""
    sd_id = 20


print("\n--- Data class ---")
print("Class:", Data.__class__)
print("Bases:", Data.__bases__)
print("Dictionary:", Data.__dict__)
print("Documentation:", Data.__doc__)

print("\n--- SubData class ---")
print("Class:", SubData.__class__)
print("Bases:", SubData.__bases__)
print("Dictionary:", SubData.__dict__)
print("Documentation:", SubData.__doc__)
