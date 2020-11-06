# Python cheat sheet
#     https://www.cs.put.poznan.pl/csobaniec/software/python/py-qrc.html

# Basic syntax
# ------------------------------------------------------------

# Function
def func_name():
    # code
    return
    
# If-then
if whatever:
    # code
elif whatever2:
    # code
else:
    # else code
    
if test1: if test2: print(x)

# For
for t in my_list:
    some_func(t)

# Logic
# ------------------------------------------------------------
x = None
x = x or y
if not whatever: dosomething()

x = thing1 if cond else thing2

# Lists
# ------------------------------------------------------------
L[0:3]                                # the first three elements
L[-2:]                                # the last two elements
L[1:4] = [7,8]                        # substitute
del L[2]                              # remove elements
L.append(x)                           # x is a value
L.remove(x)
L.extend(L2)                          # or: L3 = L + L2
L.pop()                               # simple stack (with append)
L.sort()
x in L                                # does L contain x?
L.index(x)                            # index of the first occurrence
[x*2 for x in L if x>2]               # list comprehensions

# Tuples
# ------------------------------------------------------------
x = 1,2,3
x = (1,2,3)
x[1]
a,b,c = x

# Dictionaries
# ------------------------------------------------------------
D = {'f1': 10, 'f2': 20}              # dict creation
D = dict(f1=10, f2=20)

keys = ('a', 'b', 'c')
D = dict.fromkeys(keys)               # new dict with empty values

for k in D: print(k)                  # keys
for v in D.values(): print(v)         # values
for k, v in D.items():                # tuples with keys and values
list(D.keys())                        # list of keys
sorted(D.keys())                      # sorted list of keys

D = {}
D[(1,8,5)] = 100                      # 3D sparse matrix
D.get((1,8,5))
D.get((1,1,1), -1)

# Sets
# ------------------------------------------------------------
S = {1,3,5}
L = [1, 3, 1, 5, 3]
S = set(L)                            # set([1, 3, 5])
if (3 in S):
S1+S2, S1-S2, S1^S2, S1|S2

# Loops
# ------------------------------------------------------------
for x in range(6):                    # 0, 1, 2, 3, 4, 5
for x in range(1,6):                  # 1, 2, 3, 4, 5
for x in range(1,6,2):                # 1, 3, 5

for k,v in D.items():
    print("D[{}]={}".format(k,v))     # D[f1]=10  D[f2]=20

L = [1, 3, 5]
for i,v in enumerate(L):              # (index,value)
for x,y in zip(L1,L2):                # returns tuples
for i in sorted(set(L)): print(i)     # sorted set from a list
for x in reversed(L1):

# Exceptions
# ------------------------------------------------------------
try:
    raise TypeError("arg")
except (RuntimeError, NameError):
    pass                              # empty instruction (NOP)
except:
    info = sys.exc_info()
    print(info[0])
    print(info[1])
    traceback.print_tb(info[2])
    raise
else:
    ...                               # no exception but before finally
finally:                              # on the way out
    ...                               # unhandled exc, release resources


# Object-oriented programming
# ------------------------------------------------------------
class Person:
    ID = 0                            # static variable
    def __init__(self, name, age=0):
        self.name = name
        self.age  = age
        Person.ID += 1
        self.ID = Person.ID
    def lastName(self):
        return self.name.split()[-1]
    def __str__(self):
        return "{}({},{})".format(self.__class__.__name__,
                                  self.name, self.age)
    def method(self):
        return 'instance method called', self
    @classmethod
    def classmethod(cls):
        return 'class method called', cls
    @staticmethod
    def staticmethod():
        return 'static method called'
        
class Worker(Person):
    def __init__(self, name, position, age=0):
        super().__init__(name, age)
        self.position = position
    def __str__(self):
        return "{}({},{},{})".format(self.__class__.__name__,
                                   self.name, self.position, self.age)

bob = Worker("Bob Smith", "developer", 25)
print(bob)

# Functional programming
# ------------------------------------------------------------
f = lambda x: x+10                    # creates an anonymous function
f(5)                                  # returns 15
L = [1, 4, 7]
for x in filter(lambda i: i<5, L):    # returns [1, 4]
for x in map(lambda: x: x*2, L):      # returns [2, 8, 14]

# Function pointers
# ------------------------------------------------------------

def f(x):
   print(x)
pointer = f
pointer(1)

# Closures
# ------------------------------------------------------------

def print_msg(msg):
    # This is the outer enclosing function
    def printer():
        # This is the nested function
        print(msg)
    return printer  # returns the nested function

# Now let's try calling this function.
# Output: Hello
another = print_msg("Hello")
another()

# setattr(), getattr()
# ------------------------------------------------------------

class Person:
  name = "John"
  age = 36
  country = "Norway"

x = getattr(Person, 'age')

# Overload

class Employee(object):
    def __init__(self, data):
        super().__setattr__('data', dict())
        self.data = data

    def __getattr__(self, name):
        if name in self.data:
            return self.data[name]
        else:
            return 0

    def __setattr__(self, key, value):
        if key in self.data:
            self.data[key] = value
        else:
            super().__setattr__(key, value)


emp = Employee({'age': 23, 'name': 'John'})
print(emp.age)
print(emp.name)

# Decorators

def my_decorator(func):
    def wrapper():
        print("Something is happening before the function is called.")
        func()
        print("Something is happening after the function is called.")
    return wrapper

# Without syntactic sugar
def say_whee():
    print("Whee!")

# Overrides old say_whee
say_whee = my_decorator(say_whee)

# With syntactic sugar (same as above in terms of function)
@my_decorator
def say_whee():
    print("Whee!")

# Dealing with parameters
# ------------------------------------------------------------

import functools

def do_twice(func):
    @functools.wraps(func)
    def wrapper_do_twice(*args, **kwargs):
        func(*args, **kwargs)
        return func(*args, **kwargs)
    return wrapper_do_twice