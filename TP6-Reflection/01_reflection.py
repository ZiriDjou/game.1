
# TP6 - Reflection
# Exercise 1: type()

a = 12
b = 13.57
c = True
d = 12 + 3j

print("Exercise 1 - Basic types")
print(type(a))
print(type(b))
print(type(c))
print(type(d))

mystr = "Salam Alykom!"
mylist = [1, 2, 3, 4, 5, 6, 7]
mytuple = (80, "TD", 15, "Cours")

print(type(mystr))
print(type(mylist))
print(type(mytuple))

my_tuple = (10, "Hello", 45, "Hi")
my_dict = {1: "One", 2: "Two", 3: "Three"}

print(type(my_tuple) is not type(my_dict))

# Exercise 2: isinstance()

int_1 = 7
str_1 = "Learn Python"
list_1 = [2, 4, 6]

print("\nExercise 2 - isinstance()")
print(isinstance(int_1, int))
print(isinstance(int_1, str))
print(isinstance(str_1, str))
print(isinstance(list_1, int))
print(isinstance(list_1, list))
print(isinstance(int_1, (list, str, int)))
print(isinstance(list_1, (str, tuple)))

# Exercise 3: vars()

class Student:
    def __init__(self, name="Leo", age=22,
                 course="MBA", city="Mumbai"):
        self.Name = name
        self.Age = age
        self.Course = course
        self.City = city

obj = Student()
obj2 = Student("Samir", 22, "MBB", "Bouira")

print("\nExercise 3 - vars()")
print(vars(obj))
print(vars(obj2))
