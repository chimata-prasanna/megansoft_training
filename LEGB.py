# LEGB rule - is a variable name-searching rule in Python. It defines the order in which Python searches for a variable when we access it inside a function.
# first it checks local -> Enclosing -> Global -> Built in

# local variable
# A variable created inside a function is called a local variable
def student():
    name = "Prasanna"
    print(name)
student()

# Enclosing
# A variable created inside an outer function and accessed by an inner function is called an enclosing variable.
def outer():
    course = "Python"
    def inner():
        print(course)
    inner()
outer()

# Global variable
# A variable created outside a function is called a Global variable
company = "TCS"
def employee():
    print(company)
employee()
print(company)

# Built-in function
# Built-in scope contains predefined Python functions and names like print(),len(),max()...
numbers = [10, 20, 30, 40]
print(len(numbers))
print(max(numbers))
print(min(numbers))

# Ex of all
name="prasanna" # Global
def outer():
    name="madhuri" # Enclosing
    def inner():
        name="hema" # Local
        print(name)
    inner()
outer()

# items=["laptop","mobile","tv"]
# print(len(items))
# print(sum(items))