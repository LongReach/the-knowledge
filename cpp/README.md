# CPP Cheat Sheet

## Table of Contents

1. [Compiling and Running](#1-compiling-and-running)
2. [Static Typing and Type Inference](#2-static-typing-and-type-inference)
   - [`auto`](#auto)
   - [`const`](#const)
     - [Basics](#basics)
     - [With Classes](#with-classes)
3. [Classes and Objects](#3-classes-and-objects)
   - [Basic Example](#basic-example)
   - [Static Members](#static-members)
4. [Inheritance and Polymorphism](#4-inheritance-and-polymorphism)
   - [Inheritance](#inheritance)
   - [Virtual Functions](#virtual-functions)
5. [RAII](#5-raii)
6. [Pointers and References](#6-pointers-and-references)
   - [Pointers](#pointers)
   - [References](#references)
   - [Function Pointers](#function-pointers)
7. [Memory Management](#7-memory-management)
   - [`unique_ptr`](#unique_ptr)
   - [`shared_ptr`](#shared_ptr)
8. [Templates](#8-templates)
   - [Example 1](#example-1)
   - [Example 2](#example-2)
9. [Concepts](#9-concepts)
10. [Standard Template Library](#10-standard-template-library)
    - [Vector](#vector)
    - [Map](#map)
    - [Other Containers](#other-containers)
    - [Strings](#strings)
      - [Construction](#construction)
      - [Access and Info](#access-and-info)
      - [Modification](#modification)
11. [Move Semantics](#11-move-semantics)
    - [Rvalue References](#rvalue-references)
    - [Rule of Five](#rule-of-five)
12. [Lambda Expressions](#12-lambda-expressions)
13. [Operator Overloading](#13-operator-overloading)
    - [Prefix vs. Postfix Increment](#prefix-vs-postfix-increment)
14. [Exception Handling](#14-exception-handling)
15. [Compile-Time Computation](#15-compile-time-computation)
16. [Concurrency](#16-concurrency)

---

## 1. Compiling and Running

```powershell
g++ .\main.cpp -o .\main.exe
.\main.exe
```

---

## 2. Static Typing and Type Inference

Strong compile-time types, with `auto` and `decltype` to infer them.

### `auto`

```cpp
auto x = 7; // figures out that it's an int from context
```

Good news: don't have to remember type when you want an iterator to go through a map — the compiler infers.

```cpp
std::map<int, std::string> myMap;
myMap[1] = "one";
myMap[2] = "two";
myMap[3] = "three";
for (auto it = myMap.begin(); it != myMap.end(); ++it) {
    std::cout << it->first << " -> " << it->second << '\n';
}
```

### `const`

#### Basics

```cpp
const double pi = 3.14159265; // can't modify value

// The pointer can be changed, but not used to modify the object
const MyClass* p_my_class = &obj;

// The pointer CAN'T be changed, but changes can be made to the object
MyClass* const p_my_class = &obj;
```

#### With Classes

```cpp
class MyClass {
public:
    MyClass(int x);
    ~MyClass();
    int getValue() const; // const promises not to modify object contents
};
```

---

## 3. Classes and Objects

Encapsulation with `public`, `private` and `protected`, plus constructors and destructors.

### Basic Example

```cpp
#include <iostream>

class MyClass {
public:
    MyClass(int x);
    ~MyClass();
    int getValue() const;
private:
    int value_;
};

MyClass::MyClass(int x) : value_(x) {
    std::cout << "MyClass constructor called with value: " << x << std::endl;
}

MyClass::~MyClass() {
    std::cout << "MyClass destructor called with value: " << value_ << std::endl;
}

int MyClass::getValue() const {
    return value_;
}

int main() {
    MyClass obj(43);
    std::cout << "The value is: " << obj.getValue() << std::endl;
    return 0;
}
```

### Static Members

```cpp
#include <iostream>
using namespace std;

class Dummy {
  public:
    static int n;
    Dummy () { n++; };
    static int count() {return n;};
};

int Dummy::n=0;

int main () {
  Dummy a;
  Dummy b[5];
  cout << a.n << '\n';
  Dummy * c = new Dummy;
  cout << Dummy::count() << '\n';
  delete c;
  return 0;
}
```

---

## 4. Inheritance and Polymorphism

Single and multiple inheritance, `virtual` functions, abstract classes, and `override` and `final`.

### Inheritance

```cpp
class MyClass2 : public MyClass {
public:
    // ...
};
```

### Virtual Functions

```cpp
struct Shape {
    virtual double area() const = 0;   // pure virtual
    virtual ~Shape() = default;
};

struct Circle : Shape {
    double radius;
    double area() const override { return 3.14159 * radius * radius; }
};
```

---

## 5. RAII

Resource Acquisition Is Initialization: resources are tied to object lifetime, so they are released automatically when the object goes out of scope.

```cpp
// f is destroyed automatically when it goes out of scope — no need to close by hand
std::ifstream f("data.txt");
```

---

## 6. Pointers and References

Raw pointers, references (`&`), pointer arithmetic and `nullptr`.

### Pointers

```cpp
int *p = &x;
int y = *p;
```

### References

Once bound to something, a reference can never be bound to something else.

```cpp
int x = 10;
int& r = x;     // r is an alias for x
r = 20;         // x is now 20
&r == &x;       // true—same address, same object
```

### Function Pointers

```cpp
#include <iostream>
using namespace std;

int addition (int a, int b)
{ return (a+b); }

int subtraction (int a, int b)
{ return (a-b); }

int operation (int x, int y, int (*functocall)(int,int))
{
  int g;
  g = (*functocall)(x,y);
  return (g);
}

int main ()
{
  int m,n;
  int (*minus)(int,int) = subtraction;

  m = operation (7, 5, addition);
  n = operation (20, m, minus);
  cout <<n;
  return 0;
}
```

---

## 7. Memory Management

Manual allocation with `new` and `delete`, plus the smart pointers `std::unique_ptr`, `std::shared_ptr` and `std::weak_ptr`.

### `unique_ptr`

One owner, deleted when it goes out of scope.

```cpp
#include <memory>

std::unique_ptr<Widget> a = std::make_unique<Widget>();

auto p = std::make_unique<Widget>();
use(*p);                    // dereference is fine, p still owns
use(p.get());               // getting raw pointer is fine, p still owns
consume(std::move(p));      // ownership transferred, p is now null
```

### `shared_ptr`

Multiple owners, deleted when the last one goes out of scope.

```cpp
auto a = std::make_shared<Widget>();   // refcount = 1
auto b = a;                            // refcount = 2, both own it

// From raw pointer
Widget* raw = new Widget;
std::shared_ptr<Widget> c(raw);  // creates control block

// POTENTIAL DANGER: two objects could hold shared_ptrs to each other (use weak_ptr to break cycles)
```

---

## 8. Templates

Generic programming with function and class templates, variadic templates and template specialization.

### Example 1

```cpp
template <class SomeType>
SomeType sum (SomeType a, SomeType b)
{
  return a+b;
}
```

### Example 2

All of this goes in a header file (`Box.h`).

```cpp
template <typename T>
class Box {
public:
    T& get();   // declaration
private:
    T value_;
};

template <typename T>
T& Box<T>::get() {   // definition—must also be in the header
    return value_;
}
```

---

## 9. Concepts

Named constraints on template parameters (C++20), which give clearer compile errors.

---

## 10. Standard Template Library

Containers (`vector`, `map`, `unordered_map`), iterators and algorithms (`sort`, `find`, `transform`).

### Vector

```cpp
#include <algorithm>
#include <iostream>
#include <vector>
using namespace std;

int main() {
    vector<int> nums = { 5, 2, 8, 1, 9 };
    sort(nums.begin(), nums.end());

    std::vector numbers = {11, 12, 13, 14, 15};
    for (int i = 0; i < 5; ++i) {
        std::cout << "Loop iteration " << i << std::endl;
        std::cout << "Vector member: " << numbers[i] << std::endl;
    }
    numbers.push_back(16);
    std::cout << "Added a new member to the vector: " << numbers.back() << std::endl;
}
```

### Map

```cpp
#include <map>
#include <string>
#include <iostream>

int main() {
    std::map<int, std::string> myMap;
    myMap[1] = "one";
    myMap[2] = "two";
    myMap[3] = "three";
    for (auto it = myMap.begin(); it != myMap.end(); ++it) {
        std::cout << it->first << " -> " << it->second << '\n';
    }
    return 0;
}
```

### Other Containers

| Container | Notes |
|-----------|-------|
| `array`   | Thin wrapper around a C-style array |
| `list`    | Quick insertions |

> When `insert()` is applied on an iterator, the inserted element always goes **before** the element being pointed to.

### Strings

#### Construction

```cpp
std::string a;                          // empty
std::string b = "hello";                // from C-string literal
std::string c("hello");                 // same
std::string d(5, 'x');                  // "xxxxx"
std::string e(b);                       // copy
std::string f(b.begin(), b.begin()+3);  // "hel"
std::string g = std::move(b);           // move; b is now valid but unspecified
```

#### Access and Info

```cpp
std::string s = "hello";
s[0];           // 'h', no bounds check
s.at(0);        // 'h', throws std::out_of_range if invalid
s.front();      // 'h'
s.back();       // 'o'
s.size();       // 5
s.length();     // 5 (identical to size())
s.empty();      // false
```

#### Modification

```cpp
std::string s = "hello";
s += " world";              // "hello world"
s.append(" again");         // "hello world again"
s.push_back('!');           // append single char
s.insert(0, ">>> ");        // ">>> hello world again!"
s.erase(0, 4);              // remove 4 chars from position 0
s.replace(0, 5, "HELLO");   // replace 5 chars at pos 0 with "HELLO"
s.clear();                  // empty
```

---

## 11. Move Semantics

Rvalue references (`&&`), `std::move`, perfect forwarding, and move constructors and move assignment.

### Rvalue References

A double-ampersand (rvalue) reference refers to something that is about to be destroyed anyway.

```cpp
MyVector& operator=(MyVector&& other) noexcept;

int x = 5;
int& a = x;              // OK
int& b = 5;              // ERROR: can't bind lvalue ref to rvalue
int&& c = 5;             // OK
int&& d = x;             // ERROR: can't bind rvalue ref to lvalue
int&& e = std::move(x);  // OK
```

### Rule of Five

```cpp
class MyString {
public:
    MyString();
    MyString(const char* str);
    MyString(const MyString& other);              // copy constructor
    MyString& operator=(const MyString& other);   // copy assignment
    MyString(MyString&& other) noexcept;           // move constructor
    MyString& operator=(MyString&& other) noexcept; // move assignment
    ~MyString();

private:
    char* m_data;
    size_t m_size;
};
```

---

## 12. Lambda Expressions

Anonymous functions with capture lists (`[=]`, `[&]`), usable as callbacks and with algorithms.

---

## 13. Operator Overloading

Custom behavior for operators such as `+`, `==`, `<<` and `[]`, including the spaceship operator `<=>` (C++20).

### Prefix vs. Postfix Increment

```cpp
x = ++i; // x gets post-increment value of i (i's new value)
x = i++; // x gets pre-increment value of i (i's old value)
```

---

## 14. Exception Handling

`try`, `catch` and `throw`, the standard exception hierarchy, and `noexcept`.

```cpp
#include <iostream>
#include <stdexcept>
using namespace std;

int main() {
    try {
        int x = 10, y = 0;
        if (y == 0)
            throw runtime_error("Divide by zero error");
        cout << "Result: " << x / y << endl;
    }
    catch (const runtime_error& e) {
        cout << "Exception caught: " << e.what() << endl;
    }
    return 0;
}
```

---

## 15. Compile-Time Computation

`constexpr`, `consteval`, `static_assert` and template metaprogramming.

---

## 16. Concurrency

`std::thread`, `std::mutex`, `std::atomic`, `std::async` and `std::future`, plus coroutines (C++20).

```cpp
#include <iostream>
#include <thread>
using namespace std;

void threadFunction() {
    cout << "Hello from thread!" << endl;
}

int main() {
    thread t(threadFunction);
    t.join();
    cout << "Main thread" << endl;
    return 0;
}
```
