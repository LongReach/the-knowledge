# DECORATORS
# =================================================================================

# Basic
# ----------------------------------------------

# Important aspects
# - the decorator returns a reference to a wrapper function
# - the wrapper receives the same parameters as wrapped  function
def my_decorator(func):
    def wrapper(x):
        print("Before the function is called.")
        func(x)
        print("After the function is called.")
    return wrapper

# Without syntactic sugar
def say_x(x):
    print(x)

# Overrides old say_whee
say_x = my_decorator(say_x)

# Syntactic sugar
# ----------------------------------------------

def my_decorator(func):
    def wrapper(x):
        print("Before the function is called.")
        func(x)
        print("After the function is called.")
    return wrapper

@my_decorator
def say_x(x):
    print(x)

# More flexible
# ----------------------------------------------

def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Before the function is called.")
        func(*args, **kwargs)
        print("After the function is called.")
    return wrapper

@my_decorator
def say_x(x):
    print(x)

# Counting function calls
# ----------------------------------------------

def call_counter(func):
    def helper(x):
        helper.calls += 1
        return func(x)
    helper.calls = 0 # a function is an object

    return helper

@call_counter
def succ(x):
    return x + 1

print(succ.calls)
for i in range(10):
    succ(i)

print(succ.calls)

# Decorators with parameters
# ----------------------------------------------

# Notice the nested function
def greeting(expr):
    def greeting_decorator(func):
        def function_wrapper(x):
            print(expr + ", " + func.__name__ + " returns:")
            func(x)
        return function_wrapper
    return greeting_decorator

@greeting("Good morning")
def foo(x):
    print(x)

foo(42)

# Good morning, foo returns:
# 42

# Using 'wraps'
# ----------------------------------------------

from functools import wraps

# wraps() allows us to keep the following attributes of the original function
# * name__ (name of the function),
# * __doc__ (the docstring) and
# * __module__ (The module in which the function is defined)
def greeting(func):
    @wraps(func)
    def function_wrapper(x):
        """ function_wrapper of greeting """
        print("Hi, " + func.__name__ + " returns:")
        return func(x)
    return function_wrapper

# Class as decorator
# ----------------------------------------------

class Decorator_class:

    def __init__(self, f):
        self.f = f

    def __call__(self):
        print("Decorating", self.f.__name__)
        self.f()

@Decorator_class
def foo():
    print("inside foo()")

foo()

# Conceptually, the above relies on:
d = Decorator_class(foo)
d() # this is what __call__() is for