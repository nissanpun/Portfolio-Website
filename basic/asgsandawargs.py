"""
arguments = values passed to a function when it is called
parameters = variables defined in the function signature
keyword arguments = arguments preceded by their parameter name
""" 

#args
def add_all(*args):
    return sum(args)

print(add_all(1, 2, 3, 4)) 
print(add_all(1, 2, 3)) 

#kwargs
def make_post(**kwargs):
    return kwargs

print(make_post(title = "lion king", views = 10000))

# what if we want both args and kwargs in a function
def print_result(*args, **kwargs):
    print(sum(args))
    print(kwargs)

print_result(80, 90, 100, name = "John", age = 30, location = "New York")
print_result(80, 90,  name = "ram", age = 22, location = "newwark")

#nested functions

