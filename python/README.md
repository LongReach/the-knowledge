# Python Cheat Sheet

![](../images/PythonHumor.png)

This is my reference guide on the Python programming langauge, mostly up-to-date for 2026. I use it as a study guide for job interviews as well as a quick refresher on features that I might not remember off the top of my head (e.g. context managers).

I prepared it with the help of Claude -- which cut out a lot of the tedium that comes with writing a document like this -- but incorporated many of my existing hand-written notes and code samples.

_To potential employers: you can assume that everything mentioned in this document is something that I understand. Also, please note that I'm highly experienced in C++, as well. There are enough commonalities between the two languages that knowledge of one reinforces understanding of the other._


## Table of Contents

- [a. Basic Features](#a-basic-features)
  - [Variables and Data Types](#variables-and-data-types)
    - [Numbers](#numbers)
    - [`None` and Identity](#none-and-identity)
  - [Strings and f-Strings](#strings-and-f-strings)
    - [String Methods](#string-methods)
    - [f-String Formatting](#f-string-formatting)
  - [Lists](#lists)
    - [Sorting](#sorting)
  - [Tuples](#tuples)
  - [Dictionaries](#dictionaries)
  - [Sets](#sets)
  - [Conditionals](#conditionals)
    - [`and` and `or` Return Values](#and-and-or-return-values)
    - [Assignment Expressions (`:=`)](#assignment-expressions-)
  - [Loops](#loops)
    - [`zip()`](#zip)
    - [`while`, `break` and `continue`](#while-break-and-continue)
  - [Functions](#functions)
    - [Functions Are Objects](#functions-are-objects)
    - [Keyword-Only and Positional-Only Parameters](#keyword-only-and-positional-only-parameters)
  - [Modules and Imports](#modules-and-imports)
    - [Running as a Script](#running-as-a-script)
    - [Packages](#packages)
  - [Exceptions](#exceptions)
    - [Catching Everything](#catching-everything)
    - [Custom Exceptions and `raise from`](#custom-exceptions-and-raise-from)
  - [File Input and Output](#file-input-and-output)
    - [`pathlib`](#pathlib)
    - [JSON and CSV](#json-and-csv)
- [b. Intermediate Features](#b-intermediate-features)
  - [Classes and Objects](#classes-and-objects)
  - [Inheritance](#inheritance)
  - [Instance, Class and Static Methods](#instance-class-and-static-methods)
  - [Properties](#properties)
  - [Dunder Methods](#dunder-methods)
    - [Container Methods](#container-methods)
    - [`__call__`](#__call__)
    - [Operator Methods](#operator-methods)
    - [`__repr__`, `__eq__` and `__hash__`](#__repr__-__eq__-and-__hash__)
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
    - [`contextlib`](#contextlib)
  - [Enums](#enums)
  - [The `collections` Module](#the-collections-module)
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
    - [Generics and Aliases](#generics-and-aliases)
    - [More from `typing`](#more-from-typing)
  - [Dataclasses](#dataclasses)
  - [Abstract Base Classes](#abstract-base-classes)
  - [Structural Pattern Matching](#structural-pattern-matching)
    - [Other Patterns](#other-patterns)
  - [Async and Await](#async-and-await)
    - [Task Groups](#task-groups)
  - [Threading and Multiprocessing](#threading-and-multiprocessing)
    - [Threads and Locks](#threads-and-locks)
  - [`functools` and `itertools`](#functools-and-itertools)
    - [`functools`](#functools)
    - [`itertools`](#itertools)
  - [Descriptors](#descriptors)
  - [Metaclasses](#metaclasses)

## a. Basic Features

### Variables and Data Types

```python
x = 42                 # int: no size limit
pi = 3.14              # float (64-bit)
z = 2 + 3j             # complex
name = "Ann"           # str
ok = True              # bool, a subclass of int: True + True == 2
nothing = None         # the "no value" object

type(x)                # <class 'int'>
isinstance(x, int)     # True: prefer this to comparing types

int("42"), float("3.5"), str(42), bool(0)   # conversions: (42, 3.5, '42', False)

a, b = 1, 2
a, b = b, a            # swap without a temporary variable
c = d = 0              # chained assignment
big = 1_000_000        # underscores make long numbers readable
```

#### Numbers

```python
7 / 2                  # 3.5: / always returns a float
7 // 2                 # 3: floor division
-7 // 2                # -4: rounds toward negative infinity, not toward zero
7 % 3                  # 1
2 ** 10                # 1024
divmod(7, 2)           # (3, 1)
round(2.5), round(3.5) # (2, 4): rounds halves to the even number ("banker's rounding")
0.1 + 0.2 == 0.3       # False: floats are inexact. Use math.isclose(0.1 + 0.2, 0.3)
```

#### `None` and Identity

```python
x is None              # test for None with is, not ==
a == b                 # equal values?
a is b                 # the very same object?
```

These count as false in an `if`: `False`, `None`, `0`, `0.0`, `""`, `[]`, `{}`, `set()` and `range(0)`. Everything else counts as true.

### Strings and f-Strings

```python
k, v = "f1", 10
"D[{}]={}".format(k, v)   # str.format: 'D[f1]=10'
f"D[{k}]={v}"             # f-string (Python 3.6+): the same result, easier to read
```

#### String Methods

```python
s = "  Hello, World  "
s.strip()                  # 'Hello, World' (also lstrip() and rstrip())
s.lower(), s.upper()       # ('  hello, world  ', '  HELLO, WORLD  ')
"a,b,c".split(",")         # ['a', 'b', 'c']
", ".join(["a", "b"])      # 'a, b'
"hello".replace("l", "L")  # 'heLLo'
"hello".startswith("he")   # True (also endswith())
"hello".find("l")          # 2 (-1 if missing; index() raises ValueError instead)
"ell" in "hello"           # True
"hello"[1:4]               # 'ell': strings slice like lists
"hello"[::-1]              # 'olleh'
"ab" * 3                   # 'ababab'
"42".isdigit()             # True
```

Strings are immutable: every method returns a new string.

```python
r"C:\new\folder"           # raw string: backslashes aren't escape characters
"""Spans
several lines"""           # triple quotes
"text".encode("utf-8")     # str -> bytes: b'text' (bytes.decode() goes back)
```

#### f-String Formatting

```python
x, name = 3.14159, "Ann"
f"{x:.2f}"                 # '3.14': 2 decimal places
f"{x:8.2f}"                # '    3.14': width 8
f"{42:05d}"                # '00042': pad with zeros
f"{1234567:,}"             # '1,234,567'
f"{0.25:.0%}"              # '25%'
f"{name:>6}"               # '   Ann': right-align (< left-aligns, ^ centers)
f"{name!r}"                # "'Ann'": uses repr()
f"{x=}"                    # 'x=3.14159' (3.8+): handy for debugging
f"{{braces}}"              # '{braces}'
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

#### Sorting

```python
words = ["banana", "Apple", "cherry"]
sorted(words)                          # ['Apple', 'banana', 'cherry']: capitals sort first
sorted(words, key=str.lower)           # case-insensitive
sorted(words, key=len, reverse=True)   # ['banana', 'cherry', 'Apple']

people = [("Ann", 30), ("Bob", 25)]
sorted(people, key=lambda p: p[1])           # by age: [('Bob', 25), ('Ann', 30)]
sorted(people, key=lambda p: (-p[1], p[0]))  # age descending, then name

from operator import itemgetter
sorted(people, key=itemgetter(1))      # the same as the lambda version, by age
```

- `sorted()` works on any iterable and returns a new list. `list.sort()` sorts in place and returns `None`.
- Sorting is *stable*: items with equal keys keep their original order. That's why `banana` stays ahead of `cherry` above.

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

#### Assignment Expressions (`:=`)

The "walrus" operator (3.8+) assigns a value inside an expression.

```python
if (n := len(data)) > 10:          # assign and test in one step
    print(f"{n} items is too many")

while (line := f.readline()):      # read until an empty string comes back
    process(line)
```

For `match` statements, see Structural Pattern Matching.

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

#### `while`, `break` and `continue`

```python
n = 0
while n < 5:
    n += 1
    if n == 2:
        continue        # skip the rest of this pass
    if n == 4:
        break           # leave the loop
    print(n)            # prints 1, then 3

for x in items:
    if x == target:
        print("found")
        break
else:                   # runs only if the loop finished without a break
    print("not found")
```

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

#### Keyword-Only and Positional-Only Parameters

```python
def f(a, b, /, c, *, d):   # a and b: positional only (3.8+). d: keyword only
    ...

f(1, 2, 3, d=4)            # OK
f(1, 2, c=3, d=4)          # OK
f(a=1, b=2, c=3, d=4)      # TypeError: a and b can't be passed by name
f(1, 2, 3, 4)              # TypeError: d must be passed by name
```

A bare `*` makes everything after it keyword-only. Use it for options like `sort(items, *, reverse=False)`, so that calls must say `reverse=True` rather than a mysterious `True`.

### Modules and Imports

```python
import mymodule                  # mymodule.py contains a function called greeting()
mymodule.greeting("Jonathan")

from mymodule import person1     # mymodule.py contains a dictionary called person1
print(person1["age"])

import random as ran             # import under a shorter name
ran.randrange(1, 101)
```

#### Running as a Script

```python
def main():
    ...

if __name__ == "__main__":   # true when the file is run directly, false when it's imported
    main()
```

#### Packages

```text
mypackage/
    __init__.py              # marks the folder as a package; runs on import
    utils.py
```

```python
from mypackage import utils
from mypackage.utils import helper
from . import utils          # relative import: only works inside a package
```

- A module's top-level code runs once, on its first import. Later imports reuse the copy cached in `sys.modules`.
- `python -m mypackage.utils` runs a module inside a package as a script.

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

#### Custom Exceptions and `raise from`

```python
class InsufficientFunds(Exception):
    def __init__(self, needed):
        super().__init__(f"need {needed} more")
        self.needed = needed

try:
    raise InsufficientFunds(50)
except InsufficientFunds as e:
    print(e, e.needed)               # need 50 more 50

try:
    int("abc")
except ValueError as e:
    raise RuntimeError("bad config") from e   # the traceback shows both, with ValueError as the cause

assert balance >= 0, "balance went negative"  # AssertionError if false (skipped under python -O)
```

Derive custom exceptions from `Exception`, not `BaseException`.

### File Input and Output

```python
with open("data.txt", "w", encoding="utf-8") as f:   # "w" write (empties the file), "a" append, "r" read
    f.write("line 1\n")
    print("line 2", file=f)

with open("data.txt", encoding="utf-8") as f:        # "r" is the default mode
    text = f.read()                  # the whole file as one string

with open("data.txt", encoding="utf-8") as f:
    for line in f:                   # one line at a time: memory-friendly
        print(line.rstrip("\n"))
```

- `with` closes the file even if an exception is raised (see Context Managers).
- Always pass `encoding`: the default depends on the operating system.
- Add `b` for binary files: `"rb"`, `"wb"`.

#### `pathlib`

```python
from pathlib import Path

p = Path("data") / "report.txt"           # / joins path parts
p.parent.mkdir(parents=True, exist_ok=True)
p.write_text("hello", encoding="utf-8")
p.read_text(encoding="utf-8")             # 'hello'
p.exists(), p.name, p.stem, p.suffix      # (True, 'report.txt', 'report', '.txt')
list(Path("data").glob("*.txt"))          # matching files
```

#### JSON and CSV

```python
import json

data = {"name": "Ann", "scores": [90, 85]}
s = json.dumps(data)                 # dict -> JSON string
json.loads(s)                        # JSON string -> dict

with open("data.json", "w", encoding="utf-8") as f:
    json.dump(data, f, indent=2)     # to a file
with open("data.json", encoding="utf-8") as f:
    data = json.load(f)              # from a file

import csv

with open("people.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["name", "age"])
    writer.writerow(["Ann", 30])

with open("people.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):    # each row as a dict, keyed by the header row
        print(row["name"], row["age"])   # Ann 30 (CSV values are always strings)
```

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

```python
class Temperature:
    def __init__(self, celsius):
        self.celsius = celsius            # goes through the setter below

    @property
    def celsius(self):                    # getter: t.celsius
        return self._celsius

    @celsius.setter
    def celsius(self, value):             # setter: t.celsius = value
        if value < -273.15:
            raise ValueError("below absolute zero")
        self._celsius = value

    @property
    def fahrenheit(self):                 # read-only computed attribute
        return self._celsius * 9 / 5 + 32

t = Temperature(25)
t.fahrenheit          # 77.0
t.celsius = 30        # runs the setter's check
t.fahrenheit = 0      # AttributeError: it has no setter
```

- Start with plain attributes. If you need checks or computed values later, switch to a property: callers don't change.
- A leading underscore (`_celsius`) marks a name as internal, by convention only. Two leading underscores (`__x`) trigger *name mangling* to `_ClassName__x`, which avoids clashes with subclasses.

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

#### `__repr__`, `__eq__` and `__hash__`

```python
class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

    def __repr__(self):          # for developers: the REPL, lists, repr()
        return f"Point({self.x}, {self.y})"

    def __str__(self):           # for users: print() and str(). Falls back on __repr__
        return f"({self.x}, {self.y})"

    def __eq__(self, other):
        if not isinstance(other, Point):
            return NotImplemented
        return (self.x, self.y) == (other.x, other.y)

    def __hash__(self):          # needed for sets and dict keys once __eq__ is defined
        return hash((self.x, self.y))

p = Point(1, 2)
print(p)             # (1, 2)
[p]                  # [Point(1, 2)]
p == Point(1, 2)     # True
len({p, Point(1, 2)})   # 1: equal objects must have equal hashes
```

- Defining `__eq__` without `__hash__` makes instances unhashable, so they can't go in sets or be dict keys.
- Other useful ones: `__bool__` (truth value), `__contains__` (`in`), and `__enter__`/`__exit__` (see Context Managers).
- A dataclass writes `__init__`, `__repr__` and `__eq__` for you (see Dataclasses).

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

Python looks a name up in four places, in order: **L**ocal, **E**nclosing function, **G**lobal (module), **B**uilt-in (LEGB).

```python
x = "global"

def outer():
    x = "enclosing"
    def inner():
        x = "local"
        print(x)        # local
    inner()
    print(x)            # enclosing

outer()
print(x)                # global
```

```python
counter = 0

def increment():
    global counter      # without this, counter += 1 raises UnboundLocalError
    counter += 1
```

- Assigning to a name anywhere in a function makes it local for the *whole* function. To assign to a module-level name, use `global`. For an enclosing function's name, use `nonlocal` (see Closures).
- `if` blocks and loops don't create a scope, so a loop variable still exists after the loop. Comprehensions do have their own scope.

```python
for i in range(3):
    pass
print(i)                # 2
```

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

A context manager sets something up at the start of a `with` block and is guaranteed to clean up at the end, even if an exception is raised.

```python
import time

class Timer:
    def __enter__(self):
        self.start = time.perf_counter()
        return self                    # bound to the name after "as"

    def __exit__(self, exc_type, exc, tb):
        self.elapsed = time.perf_counter() - self.start
        return False                   # False: let any exception carry on. True would swallow it

with Timer() as t:
    sum(range(1_000_000))
print(f"{t.elapsed:.3f} s")
```

#### `contextlib`

```python
from contextlib import contextmanager, suppress
import os

@contextmanager
def tag(name):
    print(f"<{name}>")       # setup
    try:
        yield                # the with block runs here (a yielded value is bound by "as")
    finally:
        print(f"</{name}>")  # cleanup, even after an exception

with tag("p"):
    print("hello")
# <p>
# hello
# </p>

with suppress(FileNotFoundError):   # ignore one kind of exception
    os.remove("missing.txt")
```

Several context managers can share one `with`: `with open(a) as src, open(b, "w") as dst:`.

### Enums

```python
from enum import Enum, auto

class Color(Enum):
    RED = 1
    GREEN = 2
    BLUE = auto()        # the next value: 3

Color.RED                # <Color.RED: 1>
Color.RED.name           # 'RED'
Color.RED.value          # 1
Color(2)                 # <Color.GREEN: 2>: look up by value
Color["BLUE"]            # <Color.BLUE: 3>: look up by name
list(Color)              # every member, in definition order
```

- Members are singletons, so compare them with `is` or `==`.
- `IntEnum` and `StrEnum` (3.11+) members also compare equal to plain ints or strings. `Flag` is for bit flags that combine with `|`.

### The `collections` Module

```python
from collections import Counter, defaultdict, namedtuple, deque

Counter("mississippi").most_common(2)     # [('i', 4), ('s', 4)]

groups = defaultdict(list)                # a missing key starts as list()
for word in ["apple", "avocado", "banana"]:
    groups[word[0]].append(word)          # no KeyError on the first word for each letter
# {'a': ['apple', 'avocado'], 'b': ['banana']}

Point = namedtuple("Point", ["x", "y"])   # a tuple with named fields
p = Point(1, 2)
p.x, p[1]                                 # (1, 2)

q = deque([1, 2, 3])
q.appendleft(0)                           # fast at both ends (list.insert(0, x) is slow)
q.pop(), q.popleft()                      # (3, 0)
recent = deque(maxlen=3)                  # keeps only the last 3 items appended
```

Ordinary dicts keep insertion order (guaranteed since 3.7), so `OrderedDict` is rarely needed now.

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

```python
def greet(name: str, times: int = 1) -> str:
    return name * times

age: int = 30
scores: list[int] = [90, 85]          # built-in types as generics (3.9+)
lookup: dict[str, float] = {}
maybe: int | None = None              # union (3.10+). Older: Optional[int]

from typing import Callable, Iterable
def apply(f: Callable[[int], int], xs: Iterable[int]) -> list[int]:
    return [f(x) for x in xs]
```

Python doesn't check hints when the code runs. A type checker such as mypy or Pyright, or your editor, checks them.

#### Generics and Aliases

```python
def first[T](items: list[T]) -> T:    # 3.12+ syntax for a generic function
    return items[0]

type Vector = list[float]             # 3.12+ type alias

from typing import TypeVar            # the older way to write first()
T = TypeVar("T")
def first_old(items: list[T]) -> T:
    return items[0]
```

#### More from `typing`

```python
from typing import Protocol, Literal, TypedDict

class Drawable(Protocol):        # structural typing: any class with a draw() method fits
    def draw(self) -> None: ...

Mode = Literal["r", "w"]         # only these exact values

class Movie(TypedDict):          # a dict with known keys and value types
    title: str
    year: int
```

### Dataclasses

```python
from dataclasses import dataclass, field

@dataclass
class Point:
    x: float
    y: float = 0.0                                  # a default
    tags: list[str] = field(default_factory=list)   # mutable defaults need default_factory

p = Point(1.5)
p                       # Point(x=1.5, y=0.0, tags=[]): __repr__ is written for you
p == Point(1.5)         # True: __eq__ compares the fields
```

`@dataclass` writes `__init__`, `__repr__` and `__eq__` from the annotated fields. Useful options:

```python
@dataclass(frozen=True, order=True)
class Version:
    major: int
    minor: int

    def __post_init__(self):          # runs after the generated __init__: good for checks
        if self.major < 0:
            raise ValueError("major must be >= 0")

Version(1, 2) < Version(1, 10)        # True: order=True compares the fields in order, like tuples
v = Version(1, 2)
v.major = 2                           # FrozenInstanceError: frozen=True makes it immutable (and hashable)
```

Other options: `slots=True` (3.10+) to use less memory, and `kw_only=True` (3.10+) to make every field keyword-only.

### Abstract Base Classes

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self) -> float: ...

    def describe(self):                  # ordinary methods are allowed too
        return f"{type(self).__name__} with area {self.area():.2f}"

class Circle(Shape):
    def __init__(self, r):
        self.r = r

    def area(self):
        return 3.14159 * self.r ** 2

Shape()                  # TypeError: can't instantiate an abstract class
Circle(1).describe()     # 'Circle with area 3.14'
```

- A subclass can't be instantiated until it overrides every `@abstractmethod`.
- `collections.abc` has ready-made ABCs such as `Iterable`, `Sequence` and `Mapping`. Use them for `isinstance()` checks, or inherit from one to get its extra methods for free.
- A `Protocol` (see Type Hints) is the alternative that doesn't need inheritance.

### Structural Pattern Matching

`match` (3.10+) compares a value against the *shape* of each pattern in turn.

```python
def handle(command):
    match command.split():
        case ["quit"]:
            return "bye"
        case ["go", direction]:               # binds the second word to direction
            return f"going {direction}"
        case ["take", *items]:                # binds the rest of the words
            return f"taking {', '.join(items)}"
        case _:                               # wildcard: matches anything
            return "unknown"

handle("go north")         # 'going north'
handle("take key lamp")    # 'taking key, lamp'
```

#### Other Patterns

```python
match value:
    case 0 | 1:                            # alternatives
        ...
    case int(n) if n > 100:                # a type check plus a guard
        ...
    case {"type": "user", "name": name}:   # a dict with these keys (others are ignored)
        ...
    case Point(x=0, y=y):                  # an instance with these attribute values
        ...
    case str() | bytes():
        ...
```

`match` isn't a C-style `switch`: a bare name in a pattern *captures* the value rather than comparing against it. To compare against a constant, use a dotted name such as `Color.RED`, or a literal.

### Async and Await

```python
import asyncio

async def fetch(name, delay):        # a coroutine function
    await asyncio.sleep(delay)       # pauses this task; other tasks run in the meantime
    return f"{name} done"

async def main():
    results = await asyncio.gather(fetch("a", 1), fetch("b", 1))   # concurrent: about 1 s, not 2
    print(results)                   # ['a done', 'b done']

asyncio.run(main())                  # starts the event loop
```

- Everything runs on one thread. Async helps when tasks spend their time *waiting* (on the network, disk or timers), not with CPU-heavy work.
- Calling `fetch(...)` without `await` doesn't run it: it just creates a coroutine object, and Python warns that it was never awaited.
- Never call `time.sleep()` or other blocking functions inside async code: they freeze every task. Use `await asyncio.sleep()` and async libraries.
- `async with` and `async for` are the async versions of `with` and `for`.

#### Task Groups

```python
async def main():
    async with asyncio.TaskGroup() as tg:      # 3.11+: waits for every task; cancels the rest if one fails
        t1 = tg.create_task(fetch("a", 1))
        t2 = tg.create_task(fetch("b", 2))
    print(t1.result(), t2.result())            # a done b done

asyncio.run(main())
```

`asyncio.wait_for(coro, timeout=5)` adds a timeout to any awaitable.

### Threading and Multiprocessing

CPython's *global interpreter lock* (GIL) lets only one thread run Python code at a time.

- **Threads** speed up work that waits on I/O (network, disk), because the waiting thread releases the GIL.
- **Processes** are needed to use several CPU cores for computation.

(Python 3.13 has an experimental "free-threaded" build without the GIL.)

```python
import time
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor

def wait(n):                    # I/O-bound stand-in: sleeping, like waiting on a network
    time.sleep(1)
    return n

def crunch(n):                  # CPU-bound
    return sum(i * i for i in range(n))

if __name__ == "__main__":      # required when using processes on Windows and macOS
    with ThreadPoolExecutor(max_workers=4) as pool:
        print(list(pool.map(wait, range(4))))         # [0, 1, 2, 3] in about 1 s, not 4

    with ProcessPoolExecutor() as pool:
        print(list(pool.map(crunch, [10**6] * 4)))    # spread across CPU cores
```

#### Threads and Locks

```python
import threading

counter = 0
lock = threading.Lock()

def work():
    global counter
    for _ in range(100_000):
        with lock:              # counter += 1 isn't atomic, even with the GIL
            counter += 1

threads = [threading.Thread(target=work) for _ in range(4)]
for t in threads: t.start()
for t in threads: t.join()      # wait for them all to finish
counter                         # 400000
```

Use `queue.Queue` to pass work between threads safely.

### `functools` and `itertools`

#### `functools`

```python
from functools import lru_cache, partial

@lru_cache(maxsize=None)          # memoize: remembers each result by its arguments (@cache in 3.9+)
def fib(n):
    return n if n < 2 else fib(n - 1) + fib(n - 2)

fib(100)                          # 354224848179261915075, instantly

from_binary = partial(int, base=2)    # fix some arguments in advance
from_binary("1010")                   # 10
```

Also: `@cached_property` (computed once per instance), `@total_ordering` (fills in the remaining comparison methods from `__eq__` and one other), and `@singledispatch` (chooses an implementation by the first argument's type).

#### `itertools`

```python
from itertools import (chain, count, islice, product, permutations,
                       combinations, accumulate, pairwise, groupby)

list(chain([1, 2], [3]))               # [1, 2, 3]: one iterable after another
list(islice(count(10), 3))             # [10, 11, 12]: count() never ends, islice() takes a slice
list(product("ab", [1, 2]))            # [('a', 1), ('a', 2), ('b', 1), ('b', 2)]
list(permutations("abc", 2))           # 6 ordered pairs: ('a', 'b'), ('a', 'c'), ('b', 'a') ...
list(combinations("abc", 2))           # [('a', 'b'), ('a', 'c'), ('b', 'c')]
list(accumulate([1, 2, 3, 4]))         # [1, 3, 6, 10]: running totals
list(pairwise([1, 2, 3]))              # [(1, 2), (2, 3)] (3.10+)

for key, group in groupby("aaabbc"):   # groups *consecutive* equal items: sort first to group them all
    print(key, list(group))            # a ['a', 'a', 'a'], then b ['b', 'b'], then c ['c']
```

Covered elsewhere: `functools.reduce` (Map, Filter and Reduce), `functools.wraps` (Decorators) and `itertools.zip_longest` (Loops).

### Descriptors

A descriptor is an object, stored as a class attribute, whose `__get__`, `__set__` or `__delete__` methods take over attribute access on instances. It lets one piece of validation be reused for many attributes, where properties would need the same code repeated.

```python
class Positive:
    def __set_name__(self, owner, name):    # told the attribute's name when the class is created
        self.name = "_" + name

    def __get__(self, obj, objtype=None):
        if obj is None:                     # accessed on the class itself
            return self
        return getattr(obj, self.name)

    def __set__(self, obj, value):
        if value <= 0:
            raise ValueError(f"{self.name[1:]} must be positive")
        setattr(obj, self.name, value)

class Product:
    price = Positive()           # descriptors are class attributes...
    quantity = Positive()

    def __init__(self, price, quantity):
        self.price = price       # ...that intercept access on instances: this calls Positive.__set__
        self.quantity = quantity

p = Product(10, 3)
p.price                          # 10
p.quantity = -1                  # ValueError: quantity must be positive
```

- `property`, `classmethod` and `staticmethod` are descriptors, and so are ordinary methods. That's how `self` gets passed in.
- A descriptor with `__set__` (a *data descriptor*) takes priority over the instance's own attributes. One with only `__get__` doesn't.

### Metaclasses

A metaclass is the class of a class: it controls how classes are created. The default metaclass is `type`.

```python
type(42)                 # <class 'int'>
type(int)                # <class 'type'>: classes are objects too, made by type

Dog = type("Dog", (), {"sound": "woof"})   # type(name, bases, namespace) builds a class at run time
Dog().sound              # 'woof'
```

```python
class Registry(type):
    classes = {}

    def __new__(mcls, name, bases, namespace):
        cls = super().__new__(mcls, name, bases, namespace)
        mcls.classes[name] = cls       # runs whenever a class with this metaclass is defined
        return cls

class Plugin(metaclass=Registry):
    pass

class CsvExporter(Plugin):             # subclasses inherit the metaclass
    pass

list(Registry.classes)                 # ['Plugin', 'CsvExporter']
```

Metaclasses are rarely needed. `__init_subclass__` and class decorators cover most uses more simply:

```python
class Plugin:
    registry = {}

    def __init_subclass__(cls, **kwargs):    # called for every new subclass
        super().__init_subclass__(**kwargs)
        Plugin.registry[cls.__name__] = cls

class CsvExporter(Plugin):
    pass

list(Plugin.registry)                    # ['CsvExporter']
```
