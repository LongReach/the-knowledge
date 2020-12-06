# DUNDER (UNDERSCORE) FUNCTIONS
# =================================================================================

# Basic
# ----------------------------------------------

import random as ran

class CustomList:
    def __init__(self, num):
        self.my_list = [ran.randrange(1, 101, 1) for _ in range(num)]

    def __str__(self):
        return str(self.my_list)

    def __setitem__(self, index, value):
        self.my_list[index] = value

    def __getitem__(self, index):
        return self.my_list[index]

    def __len__(self):
        return len(self.my_list)


obj = CustomList(5)
print(obj)
# [59, 83, 96, 86, 59]

print(len(obj))
# 5
print(obj[1])
# 83
for item in obj:
    print(item)
# 59
# 83
# 96
# 86
# 59

# __call__
# ----------------------------------------------

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def __call__(self):
        print ('Person: {}, Age: {}'.format(self.name, self.age))

person = Person("Sarah", 25)
person()
# Person: Sarah, Age: 25

# Iterable/Iterator
# ----------------------------------------------

# In this case, Count is both iterable and iterator, but iterator could be separate class
class Count:

    """Iterator that counts upward forever."""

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

# Use 1
c = Count()
next(c)
# 0
next(c)
# 1

# Use 2
c = Count()
for n in c:
    print(n)
# 0
# 1
# 2
# (this goes on to 10)


# Other
# ----------------------------------------------

# +	                            object.__add__(self, other)
# -	                            object.__sub__(self, other)
# *	                            object.__mul__(self, other)

# +=	                        object.__iadd__(self, other)
# -=	                        object.__isub__(self, other)
# *=	                        object.__imul__(self, other)

# <	                            object.__lt__(self, other)
# <=	                        object.__le__(self, other)
# ==	                        object.__eq__(self, other)
# !=	                        object.__ne__(self, other)
# >=	                        object.__ge__(self, other)
# >	                            object.__gt__(self, other)

