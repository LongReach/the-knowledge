# Python Cheat Sheet

## Table of Contents

- [a. Basic Features](#a-basic-features)
  - [Variables and Data Types](#variables-and-data-types)
  - [Strings and f-Strings](#strings-and-f-strings)
  - [Lists](#lists)
  - [Tuples](#tuples)
  - [Dictionaries](#dictionaries)
  - [Sets](#sets)
  - [Conditionals](#conditionals)
    - [`and` and `or` Return Values](#and-and-or-return-values)
  - [Loops](#loops)
    - [`zip()`](#zip)
  - [Functions](#functions)
    - [Functions Are Objects](#functions-are-objects)
  - [Modules and Imports](#modules-and-imports)
  - [Exceptions](#exceptions)
    - [Catching Everything](#catching-everything)
  - [File Input and Output](#file-input-and-output)
- [b. Intermediate Features](#b-intermediate-features)
  - [Classes and Objects](#classes-and-objects)
  - [Inheritance](#inheritance)
  - [Instance, Class and Static Methods](#instance-class-and-static-methods)
  - [Properties](#properties)
  - [Dunder Methods](#dunder-methods)
    - [Container Methods](#container-methods)
    - [`__call__`](#__call__)
    - [Operator Methods](#operator-methods)
  - [Variable Arguments](#variable-arguments)
  - [Unpacking](#unpacking)
  - [Comprehensions](#comprehensions)
  - [Lambda Functions](#lambda-functions)
  - [Map, Filter and Reduce](#map-filter-and-reduce)
  - [Iterators and Iterables](#iterators-and-iterables)
    - [Writing an Iterator](#writing-an-iterator)
  - [Generators](#generators)
    - [Sending Values into a Generator](#sending-values-into-a-generator)
  - [Mutability and References](#mutability-and-references)
  - [Scope](#scope)
  - [`getattr()` and `setattr()`](#getattr-and-setattr)
    - [Overriding Attribute Access](#overriding-attribute-access)
  - [Context Managers](#context-managers)
- [c. Advanced Features](#c-advanced-features)
  - [Closures](#closures)
  - [Decorators](#decorators)
    - [Basic Decorator](#basic-decorator)
    - [Accepting Any Arguments](#accepting-any-arguments)
    - [Preserving Metadata with `wraps`](#preserving-metadata-with-wraps)
    - [Decorators with Arguments](#decorators-with-arguments)
    - [Counting Calls](#counting-calls)
    - [Class as a Decorator](#class-as-a-decorator)
  - [Type Hints](#type-hints)
  - [Dataclasses](#dataclasses)
  - [Abstract Base Classes](#abstract-base-classes)
  - [Structural Pattern Matching](#structural-pattern-matching)
  - [Async and Await](#async-and-await)
  - [Threading and Multiprocessing](#threading-and-multiprocessing)
  - [`functools` and `itertools`](#functools-and-itertools)
  - [Descriptors](#descriptors)
  - [Metaclasses](#metaclasses)

## a. Basic Features

### Variables and Data Types

### Strings and f-Strings

```python
k, v = "f1", 10
"D[{}]={}".format(k, v)   # str.format: 'D[f1]=10'
f"D[{k}]={v}"             # f-string (Python 3.6+): the same result, easier to read
```

### Lists

```python
l = [10, 20, 30, 40, 50]
l[0:3]                  # the first three elements: [10, 20, 30]
l[-2:]                  # the last two elements: [40, 50]
l[1:4] = [7, 8]         # replace a slice (the lengths can differ): [10, 7, 8, 50]
del l[2]                # remove by index: [10, 7, 50]

l.append(x)             # add one value at the end
l.extend(l2)            # add every item of l2 (or l3 = l + l2 for a new list)
l.remove(x)             # remove the first occurrence of x (ValueError if it's missing)
l.pop()                 # remove and return the last item: with append(), a simple stack
l.sort()                # sort in place (sorted(L) returns a new list instead)
x in l                  # does l contain x?
l.index(x)              # index of the first occurrence of x
[x * 2 for x in l if x > 2]   # list comprehension (see Comprehensions)
```

### Tuples

```python
x = 1, 2, 3             # the parentheses are optional
x = (1, 2, 3)
x[1]                    # 2
a, b, c = x             # unpacking (see Unpacking)
single = (1,)           # a one-element tuple needs the trailing comma
```

Tuples are immutable, so they can be used as dictionary keys and set members.

### Dictionaries

```python
d = {'f1': 10, 'f2': 20}            # creation
d = dict(f1=10, f2=20)              # the same thing

keys = ('a', 'b', 'c')
d = dict.fromkeys(keys)             # {'a': None, 'b': None, 'c': None}

for k in d: print(k)                # keys
for v in d.values(): print(v)       # values
for k, v in d.items(): print(k, v)  # (key, value) pairs
list(d.keys())                      # list of keys
sorted(d.keys())                    # sorted list of keys

d = {}
d[(1, 8, 5)] = 100                  # tuple keys: a sparse 3D matrix
d.get((1, 8, 5))                    # 100
d.get((1, 1, 1), -1)                # -1: get() returns a default instead of raising KeyError
```

`dict.fromkeys(keys, [])` gives every key the *same* list, so appending to one key's list changes them all. Use `{k: [] for k in keys}` instead (see Mutability and References).

### Sets

```python
s = {1, 3, 5}
s = set([1, 3, 1, 5, 3])   # {1, 3, 5}: duplicates removed
3 in s                     # True; membership tests are fast
empty = set()              # {} is an empty dict, not an empty set

s1 = {1, 2, 3}
s2 = {2, 3, 4}
s1 | s2                    # union: {1, 2, 3, 4}
s1 & s2                    # intersection: {2, 3}
s1 - s2                    # difference (in s1 but not s2): {1}
s1 ^ s2                    # symmetric difference (in one but not both): {1, 4}
s1 <= s2                   # subset? False
```

The method forms of the above (`s1.union(x)`, `s1.intersection(x)`, `s1.difference(x)`) do the same thing but accept any iterable, not just sets. Sets don't support `+`.

### Conditionals

```python
if x > 10:
    print("big")
elif x > 5:
    print("medium")
else:
    print("small")

if ready: start()          # a one-line body is allowed...
# if a: if b: print(x)     # ...but not a nested if on the same line (SyntaxError)

result = thing1 if cond else thing2   # conditional expression (Python's ternary)

if not items:              # empty containers, 0, "" and None all count as false
    print("nothing to do")
```

#### `and` and `or` Return Values

```python
x = None
x = x or default           # or returns the first true operand, so x becomes default
name = user and user.name  # and returns the first false operand (or the last one)
```

`x or default` also replaces `0`, `""` and `[]`. When those are valid values, write `default if x is None else x`.

### Loops

```python
list(range(6))             # [0, 1, 2, 3, 4, 5]
list(range(1, 6))          # [1, 2, 3, 4, 5]
list(range(1, 6, 2))       # [1, 3, 5]

for t in my_list:
    some_func(t)

L = [1, 3, 5]
for i, v in enumerate(L):           # (index, value): (0, 1), (1, 3), (2, 5)
    ...
for i, v in enumerate(L, start=1):  # count from 1 instead
    ...
for x in reversed(L):               # 5, 3, 1
    ...
for x in sorted(set([3, 1, 3, 2])): # 1, 2, 3: the unique values, in order
    ...

D = {'f1': 10, 'f2': 20}
for k, v in D.items():
    print(f"D[{k}]={v}")            # D[f1]=10, then D[f2]=20
```

#### `zip()`

```python
first_names = ['Joe', 'Earnst', 'Thomas', 'Martin', 'Charles']
last_names  = ['Schmoe', 'Ehlmann', 'Fischer', 'Walter', 'Rogan', 'Green']
ages        = [23, 65, 11, 36, 83]

for first, last, age in zip(first_names, last_names, ages):
    print(f"{first} {last} is {age} years old")
```

`zip()` stops at the shortest input, so `'Green'` is silently dropped here. Pass `strict=True` (Python 3.10+) to raise a `ValueError` instead, or use `itertools.zip_longest()` to pad the shorter inputs.

### Functions

```python
def func_name(arg1, arg2=0):     # arg2 has a default value
    """Optional docstring."""
    return arg1 + arg2           # with no return (or a bare return), the function returns None
```

#### Functions Are Objects

```python
def f(x):
    print(x)

pointer = f       # no parentheses: refers to the function without calling it
pointer(1)        # prints 1
```

Functions can be passed as arguments, returned from other functions, stored in lists and dictionaries, and even given attributes (see Counting Calls under Decorators).

### Modules and Imports

```python
import mymodule                  # mymodule.py contains a function called greeting()
mymodule.greeting("Jonathan")

from mymodule import person1     # mymodule.py contains a dictionary called person1
print(person1["age"])

import random as ran             # import under a shorter name
ran.randrange(1, 101)
```

### Exceptions

```python
try:
    raise TypeError("arg")
except (RuntimeError, NameError):   # catch any of several types
    pass                            # empty statement (does nothing)
except TypeError as e:              # e is the exception object
    print(type(e).__name__, e)      # TypeError arg
    raise                           # re-raise the same exception
else:
    ...                             # runs only if no exception was raised
finally:
    ...                             # always runs on the way out: release resources here
```

#### Catching Everything

```python
import sys
import traceback

try:
    risky()
except:                             # a bare except catches everything, even KeyboardInterrupt
    info = sys.exc_info()           # (type, value, traceback) of the current exception
    print(info[0])                  # the exception's class
    print(info[1])                  # the exception object
    traceback.print_tb(info[2])     # the stack trace
    raise
```

Prefer `except Exception as e:`, which leaves `KeyboardInterrupt` and `SystemExit` alone. `traceback.print_exc()` prints the whole report in one call.

### File Input and Output

## b. Intermediate Features

### Classes and Objects

```python
class Person:
    count = 0                       # class variable: shared by every instance

    def __init__(self, name, age=0):
        self.name = name            # instance variables
        self.age = age
        Person.count += 1
        self.id = Person.count

    def last_name(self):
        return self.name.split()[-1]

    def __str__(self):              # used by print() and str()
        return f"{self.__class__.__name__}({self.name}, {self.age})"

p = Person("Ann Lee", 30)
print(p)               # Person(Ann Lee, 30)
p.last_name()          # 'Lee'
```

A class variable is Python's version of a static member. Update it through the class (`Person.count += 1`): assigning `self.count = ...` would create a separate instance variable that hides the class one.

### Inheritance

```python
class Worker(Person):
    def __init__(self, name, position, age=0):
        super().__init__(name, age)          # run the parent's __init__
        self.position = position

    def __str__(self):                       # overrides Person.__str__
        return f"{self.__class__.__name__}({self.name}, {self.position}, {self.age})"

bob = Worker("Bob Smith", "developer", 25)
print(bob)                 # Worker(Bob Smith, developer, 25)
bob.last_name()            # 'Smith': inherited from Person
isinstance(bob, Person)    # True
```

### Instance, Class and Static Methods

```python
class MyClass:
    def method(self):              # instance method: receives the instance
        return 'instance method called', self

    @classmethod
    def class_method(cls):         # class method: receives the class
        return 'class method called', cls

    @staticmethod
    def static_method():           # static method: receives neither
        return 'static method called'

obj = MyClass()
obj.method()
MyClass.class_method()             # class and static methods can be called on the class
MyClass.static_method()            # or on an instance
```

- **Class methods** are typically alternative constructors, such as `Date.from_string("2024-01-01")`. Because they call `cls(...)`, they build the right subclass when inherited.
- **Static methods** are helpers that belong with the class but don't need the instance or the class.

### Properties

### Dunder Methods

Double-underscore ("dunder") methods let your own classes work with Python's built-in syntax and functions.

#### Container Methods

```python
import random as ran

class CustomList:
    def __init__(self, num):
        self.my_list = [ran.randrange(1, 101) for _ in range(num)]

    def __str__(self):                     # print(obj), str(obj)
        return str(self.my_list)

    def __setitem__(self, index, value):   # obj[i] = value
        self.my_list[index] = value

    def __getitem__(self, index):          # obj[i]
        return self.my_list[index]

    def __len__(self):                     # len(obj)
        return len(self.my_list)

obj = CustomList(5)
print(obj)          # e.g. [59, 83, 96, 86, 59]
len(obj)            # 5
obj[1]              # e.g. 83
for item in obj:    # works too: see below
    print(item)
```

`CustomList` has no `__iter__`, yet the `for` loop still works: Python falls back on calling `__getitem__` with 0, 1, 2 and so on until it raises `IndexError`.

#### `__call__`

Makes an instance callable like a function.

```python
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def __call__(self):
        print(f"Person: {self.name}, Age: {self.age}")

person = Person("Sarah", 25)
person()            # Person: Sarah, Age: 25
```

#### Operator Methods

| Operator | Method |
|----------|--------|
| `+` | `__add__(self, other)` |
| `-` | `__sub__(self, other)` |
| `*` | `__mul__(self, other)` |
| `+=` | `__iadd__(self, other)` |
| `-=` | `__isub__(self, other)` |
| `*=` | `__imul__(self, other)` |
| `<` | `__lt__(self, other)` |
| `<=` | `__le__(self, other)` |
| `==` | `__eq__(self, other)` |
| `!=` | `__ne__(self, other)` |
| `>=` | `__ge__(self, other)` |
| `>` | `__gt__(self, other)` |

- Return `NotImplemented` (not raise) when `other` is a type you don't handle, so Python can try the other operand's method.
- Without `__iadd__`, `a += b` falls back on `a = a + b` using `__add__`.

For `__iter__` and `__next__`, see Iterators and Iterables. For `__getattr__` and `__setattr__`, see `getattr()` and `setattr()`.

### Variable Arguments

```python
def my_fun(*args, **kwargs):
    print("args:", args)        # a tuple of the extra positional arguments
    print("kwargs:", kwargs)    # a dict of the extra keyword arguments

my_fun(1, 2, x=3)
# args: (1, 2)
# kwargs: {'x': 3}
```

The names `args` and `kwargs` are only a convention: the `*` and `**` are what matter.

### Unpacking

```python
def my_sum(a, b, c):
    print(a + b + c)

my_list = [1, 2, 3]
my_sum(*my_list)                       # * unpacks a sequence into positional arguments: 6
my_sum(**{'a': 1, 'b': 2, 'c': 3})     # ** unpacks a dict into keyword arguments: 6

a, b, c = (1, 2, 3)                    # unpack into variables
first, *rest = [1, 2, 3, 4]            # first = 1, rest = [2, 3, 4]
```

### Comprehensions

A quick way to build a list, set or dictionary from a `for` loop.

```python
multiples = [i for i in range(30) if i % 3 == 0]
# [0, 3, 6, 9, 12, 15, 18, 21, 24, 27]

names = ['Ann', 'Bob', 'Carla']
[n.upper() for n in names]           # list: ['ANN', 'BOB', 'CARLA']
{len(n) for n in names}              # set: {3, 5}
{n: len(n) for n in names}           # dict: {'Ann': 3, 'Bob': 3, 'Carla': 5}
(n.upper() for n in names)           # generator expression: lazy (see Generators)
```

### Lambda Functions

```python
f = lambda x: x + 10       # creates an anonymous function
f(5)                       # 15

sorted(['ccc', 'a', 'bb'], key=lambda w: len(w))   # ['a', 'bb', 'ccc']
```

The body must be a single expression. Lambdas are mostly written inline, as a `key` or a callback. Assigning one to a name, like `f` above, works, but PEP 8 recommends a `def` for that.

### Map, Filter and Reduce

- **`map`** applies a function to each item of the input.
- **`filter`** keeps the items for which the function returns `True`.
- **`reduce`** applies a rolling computation to the items: the first two, then that result with the third, and so on.

```python
items = [1, 2, 3, 4, 5]
squared = list(map(lambda x: x**2, items))                     # [1, 4, 9, 16, 25]

less_than_zero = list(filter(lambda x: x < 0, range(-5, 5)))   # [-5, -4, -3, -2, -1]

from functools import reduce
product = reduce(lambda x, y: x * y, [1, 2, 3, 4])            # 24: ((1 * 2) * 3) * 4
```

In Python 3, `map()` and `filter()` return lazy iterators, not lists: hence the `list()` calls. A comprehension is often clearer: `[x**2 for x in items]`, `[x for x in items if x < 0]`.

### Iterators and Iterables

- **Iterable:** an object that can return an iterator, through `__iter__()`. Lists, tuples, dicts, sets, strings and files are all iterables.
- **Iterator:** an object with `__next__()`, which returns the next item or raises `StopIteration` when there are none left. Its `__iter__()` returns itself.
- The built-in functions `iter()` and `next()` call these methods for you. A `for` loop uses them behind the scenes.

```python
l = [1, 2]
it = iter(l)       # get an iterator from an iterable
next(it)           # 1
next(it)           # 2
next(it)           # raises StopIteration (a for loop catches this for you)
next(it, None)     # None: a default instead of raising
```

#### Writing an Iterator

```python
class Count:
    """Iterator that counts from start up to (but not including) end."""

    def __init__(self, start=0, end=10):
        self.num = start
        self.end = end

    def __iter__(self):
        return self

    def __next__(self):
        if self.num < self.end:
            num = self.num
            self.num += 1
            return num
        else:
            raise StopIteration

c = Count()
next(c)            # 0
next(c)            # 1

for n in Count():
    print(n)       # 0, 1, 2 ... 9
```

`Count` is both the iterable and the iterator here; the iterator could be a separate class. Because `__iter__` returns `self`, a `Count` can only be looped over once. A list, by contrast, hands out a fresh iterator each time.

### Generators

- A generator produces values one at a time, without storing them all in memory, so it can walk through a very large (or endless) sequence such as the Fibonacci numbers.
- Any function that uses `yield` is a generator function. Calling it returns a generator object; the body runs up to the next `yield` each time a value is requested.

```python
def count(start=0):
    num = start
    while True:
        yield num
        num += 1

c = count()
next(c)            # 0
next(c)            # 1

for n in count():
    print(n)       # 0, 1, 2 ... (this goes on forever)
```

```python
def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

from itertools import islice
list(islice(fibonacci(), 10))   # [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]

sum(x * x for x in range(1_000_000))   # a generator expression: no million-item list is built
```

#### Sending Values into a Generator

`yield` can also receive values, sent in with `send()`:

```python
def grep(pattern):
    print("Searching for", pattern)
    while True:
        line = (yield)
        if pattern in line:
            print(line)

search = grep('coroutine')
next(search)       # runs to the first yield. Output: Searching for coroutine
search.send("I love you")
search.send("Don't you love me?")
search.send("I love coroutines instead!")
# Output: I love coroutines instead!
```

This is the older "generator-based coroutine" style. For asynchronous code, see Async and Await.

### Mutability and References

Variables are references to objects. Normally, if `a` and `b` refer to the same object, a change made through either one changes that single underlying object. The object is mutable.

With immutable objects, they can't be changed once an instance is created, only copied. Obvious examples: ints, floats, tuples.

```python
a = [1, 2, 3]
b = a              # b refers to the same list: it's not a copy
b.append(4)
a                  # [1, 2, 3, 4]
a is b             # True: the same object

c = a.copy()       # a new list (so are list(a) and a[:])
c is a             # False

x = 5
y = x
y += 1             # ints are immutable: y now refers to a different object
x                  # still 5
```

- **Mutable:** `list`, `dict`, `set` and most objects. **Immutable:** `int`, `float`, `str`, `tuple`, `frozenset`.
- `.copy()` is shallow: nested lists inside are still shared. Use `copy.deepcopy()` for a full copy.
- A mutable default argument is created once and shared by every call: `def f(items=[])` keeps growing. Use `items=None`, then `if items is None: items = []`.

### Scope

### `getattr()` and `setattr()`

```python
class Person:
    name = "John"
    age = 36
    country = "Norway"

getattr(Person, 'age')            # 36: like Person.age, but the name is a string
getattr(Person, 'height', 0)      # 0: a default instead of AttributeError
setattr(Person, 'age', 40)        # like Person.age = 40
hasattr(Person, 'country')        # True
```

#### Overriding Attribute Access

```python
class Employee:
    def __init__(self, data):
        super().__setattr__('data', dict())   # bypasses our own __setattr__ (see below)
        self.data = data

    def __getattr__(self, name):              # called only when normal lookup fails
        if name in self.data:
            return self.data[name]
        else:
            return 0

    def __setattr__(self, key, value):        # called on every assignment
        if key in self.data:
            self.data[key] = value
        else:
            super().__setattr__(key, value)

emp = Employee({'age': 23, 'name': 'John'})
emp.age            # 23
emp.name           # 'John'
emp.salary         # 0: missing attributes default to 0
```

The `super().__setattr__('data', ...)` line matters. A plain `self.data = dict()` would call our `__setattr__`, which reads `self.data` before it exists. That triggers `__getattr__('data')`, which reads `self.data` again, and so on until a `RecursionError`.

### Context Managers

## c. Advanced Features

### Closures

A nested function that remembers variables from the function that created it, even after that function has returned.

```python
def print_msg(msg):
    # This is the outer enclosing function
    def printer():
        # This is the nested function
        print(msg)
    return printer      # returns the nested function

another = print_msg("Hello")
another()               # Hello
```

To *change* a remembered variable, declare it `nonlocal`:

```python
def make_counter():
    count = 0
    def counter():
        nonlocal count  # without this, count += 1 raises UnboundLocalError
        count += 1
        return count
    return counter

c = make_counter()
c()                     # 1
c()                     # 2
```

### Decorators

- A decorator is a function that takes a function and returns a replacement for it, usually a wrapper around it.
- The wrapper receives the same parameters as the function it wraps.

#### Basic Decorator

```python
def my_decorator(func):
    def wrapper(x):
        print("Before the function is called.")
        func(x)
        print("After the function is called.")
    return wrapper

# Without the @ syntax: replaces say_x with the wrapper
def say_x(x):
    print(x)

say_x = my_decorator(say_x)

# With the @ syntax: exactly the same effect
@my_decorator
def say_x(x):
    print(x)
```

#### Accepting Any Arguments

```python
def my_decorator(func):
    def wrapper(*args, **kwargs):
        print("Before the function is called.")
        result = func(*args, **kwargs)
        print("After the function is called.")
        return result               # don't forget to pass the return value back
    return wrapper
```

With `*args, **kwargs`, one decorator works on functions with any parameters.

#### Preserving Metadata with `wraps`

Without help, the decorated function takes on the wrapper's name and docstring. `functools.wraps` copies the original's `__name__` (its name), `__doc__` (its docstring) and `__module__` (the module it was defined in) onto the wrapper.

```python
import functools

def do_twice(func):
    @functools.wraps(func)
    def wrapper_do_twice(*args, **kwargs):
        func(*args, **kwargs)
        return func(*args, **kwargs)
    return wrapper_do_twice

@do_twice
def greet(name):
    """Say hello."""
    print(f"Hello {name}")

greet("Ann")        # prints Hello Ann twice
greet.__name__      # 'greet' (without @wraps it would be 'wrapper_do_twice')
```

#### Decorators with Arguments

Needs one more level of nesting: the outer function takes the arguments and returns the actual decorator.

```python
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
```

#### Counting Calls

A function is an object, so the wrapper can carry its own attributes:

```python
def call_counter(func):
    def helper(x):
        helper.calls += 1
        return func(x)
    helper.calls = 0
    return helper

@call_counter
def succ(x):
    return x + 1

print(succ.calls)   # 0
for i in range(10):
    succ(i)
print(succ.calls)   # 10
```

#### Class as a Decorator

```python
class DecoratorClass:
    def __init__(self, f):
        self.f = f

    def __call__(self):
        print("Decorating", self.f.__name__)
        self.f()

@DecoratorClass
def foo():
    print("inside foo()")

foo()
# Decorating foo
# inside foo()
```

`@DecoratorClass` is the same as `foo = DecoratorClass(foo)`: `foo` becomes an instance, and calling `foo()` runs its `__call__()`. Give `__call__` the parameters `*args, **kwargs` to decorate functions that take arguments.

### Type Hints

### Dataclasses

### Abstract Base Classes

### Structural Pattern Matching

### Async and Await

### Threading and Multiprocessing

### `functools` and `itertools`

Covered elsewhere so far: `functools.reduce` (Map, Filter and Reduce), `functools.wraps` (Decorators), `itertools.islice` (Generators) and `itertools.zip_longest` (Loops).

### Descriptors

### Metaclasses
