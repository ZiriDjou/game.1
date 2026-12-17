
# Exercise 6: Dynamic modification of attributes

class A:
    pass

# Add an attribute to the class
A.x = 1

# Create an object
a = A()

# Add an attribute directly to the object
a.y = 2

print("Attributes of class A:", vars(A))
print("Attributes of instance a:", vars(a))


# Dynamically add an __init__ method

def init(self):
    self.x = 1

class B:
    pass

setattr(B, '__init__', init)

b = B()
print("Dynamic attribute x:", b.x)
