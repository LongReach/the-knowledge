# CPP Cheat Sheet

![](../images/Dune1984Humor.jpg)    
`Some features are more intuitive than others. (Sting is templates).`

This is my reference guide on the Python programming langauge, mostly up-to-date for 2026. I use it as a study guide for job interviews as well as a quick refresher on features that I might not remember off the top of my head (e.g. threading).

I prepared it with the help of Claude -- which cut out a lot of the tedium that comes with writing a document like this -- but incorporated many of my existing hand-written notes and code samples.

_To potential employers: you can assume that everything mentioned in this document is something that I understand. Also, please note that I'm highly experienced in Python, as well. There are enough commonalities between the two languages that knowledge of one reinforces understanding of the other._

## Table of Contents

1. [Compiling and Running](#1-compiling-and-running)
2. [Types](#2-types)
   - [Fundamental Data Types](#fundamental-data-types)
   - [`auto`](#auto)
   - [`using`](#using)
   - [`const`](#const)
     - [Basics](#basics)
     - [With Classes](#with-classes)
   - [Casting](#casting)
     - [`reinterpret_cast`](#reinterpret_cast)
3. [Operators and Control Flow](#3-operators-and-control-flow)
   - [Logical Operators](#logical-operators)
   - [Ternary Operator](#ternary-operator)
   - [`sizeof`](#sizeof)
   - [Loops](#loops)
   - [`switch`](#switch)
4. [Functions](#4-functions)
   - [Declaration and Definition](#declaration-and-definition)
   - [Choosing a Parameter Type](#choosing-a-parameter-type)
   - [Function Overloading](#function-overloading)
   - [Default Arguments](#default-arguments)
   - [`inline`](#inline)
   - [Return Types](#return-types)
   - [Returning Multiple Values](#returning-multiple-values)
   - [`static` Local Variables](#static-local-variables)
5. [Preprocessor](#5-preprocessor)
   - [`#include`](#include)
   - [`#define`](#define)
   - [Conditional Compilation](#conditional-compilation)
   - [Include Guards](#include-guards)
     - [`#pragma once`](#pragma-once)
6. [Pointers and References](#6-pointers-and-references)
   - [Pointers](#pointers)
   - [References](#references)
   - [Passing Arguments by Reference](#passing-arguments-by-reference)
   - [Function Pointers](#function-pointers)
7. [Classes and Objects](#7-classes-and-objects)
   - [Basic Example](#basic-example)
   - [Access Specifiers](#access-specifiers)
   - [Copy Constructor](#copy-constructor)
   - [Static Members](#static-members)
8. [Inheritance and Polymorphism](#8-inheritance-and-polymorphism)
   - [Inheritance](#inheritance)
   - [Virtual Functions](#virtual-functions)
   - [Abstract Base Classes](#abstract-base-classes)
9. [Operator Overloading](#9-operator-overloading)
   - [Overloading an Operator](#overloading-an-operator)
   - [Prefix vs. Postfix Increment](#prefix-vs-postfix-increment)
10. [Exception Handling](#10-exception-handling)
11. [Memory Management](#11-memory-management)
    - [`new` and `delete`](#new-and-delete)
    - [`unique_ptr`](#unique_ptr)
    - [`shared_ptr`](#shared_ptr)
12. [RAII](#12-raii)
13. [Standard Template Library](#13-standard-template-library)
    - [Arrays](#arrays)
    - [Vector](#vector)
    - [Map](#map)
    - [Other Containers](#other-containers)
    - [Strings](#strings)
      - [Construction](#construction)
      - [Access and Info](#access-and-info)
      - [Modification](#modification)
14. [Templates](#14-templates)
    - [Example 1](#example-1)
    - [Example 2](#example-2)
    - [`class` vs. `typename`](#class-vs-typename)
15. [Lambda Expressions](#15-lambda-expressions)
    - [Syntax](#syntax)
    - [Captures](#captures)
    - [`mutable`](#mutable)
    - [Generic Lambdas](#generic-lambdas)
    - [With Algorithms](#with-algorithms)
    - [`std::function`](#stdfunction)
16. [Move Semantics](#16-move-semantics)
    - [Rvalue References](#rvalue-references)
    - [Rule of Five](#rule-of-five)
17. [Concepts](#17-concepts)
    - [Constraining a Template](#constraining-a-template)
    - [Writing a Concept](#writing-a-concept)
    - [Requires Expressions](#requires-expressions)
    - [Common Standard Concepts](#common-standard-concepts)
18. [Compile-Time Computation](#18-compile-time-computation)
    - [`constexpr`](#constexpr)
    - [`consteval` and `constinit`](#consteval-and-constinit)
    - [`if constexpr`](#if-constexpr)
    - [`static_assert`](#static_assert)
    - [Type Traits](#type-traits)
    - [Template Metaprogramming](#template-metaprogramming)
19. [Concurrency](#19-concurrency)
    - [Threads](#threads)
      - [Passing Arguments](#passing-arguments)
      - [`std::jthread` (C++20)](#stdjthread-c20)
    - [Mutexes and Locks](#mutexes-and-locks)
    - [Atomics](#atomics)
    - [Futures and `async`](#futures-and-async)
    - [Condition Variables](#condition-variables)
    - [Coroutines (C++20)](#coroutines-c20)

---

## 1. Compiling and Running

```powershell
g++ .\main.cpp -o .\main.exe
.\main.exe
```

---

## 2. Types

Strong compile-time types, with `auto` and `decltype` to infer them.

### Fundamental Data Types

| Type | Typical size | Notes |
|------|--------------|-------|
| `bool` | 1 byte | `true` / `false` |
| `char` | 1 byte | Signed or unsigned depending on the compiler |
| `short` | 2 bytes | |
| `int` | 4 bytes | |
| `long` | 4 or 8 bytes | 4 on Windows, 8 on 64-bit Linux and macOS |
| `long long` | 8 bytes | |
| `float` | 4 bytes | About 7 significant digits |
| `double` | 8 bytes | About 15 significant digits |
| `long double` | 8–16 bytes | Depends on the compiler |
| `size_t` | 8 bytes on 64-bit | Unsigned; returned by `sizeof` and `.size()` |

The standard only guarantees minimum sizes. When the exact size matters, use the fixed-width types:

```cpp
#include <cstdint>

int8_t   a;   // exactly 8 bits
int32_t  b;   // exactly 32 bits
uint64_t c;   // unsigned, exactly 64 bits
```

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

### `using`

```cpp
using namespace std;               // brings all of std into scope (avoid in header files)
using std::cout;                   // brings in one name only

using IntVec = std::vector<int>;   // type alias, the modern form of typedef
typedef std::vector<int> IntVec2;  // older equivalent

template <typename T>
using Vec = std::vector<T>;        // alias template (typedef can't do this)
Vec<double> v;                     // std::vector<double>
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

### Casting

```cpp
double d = 3.7;
int a = (int)d;                    // C-style: tries the casts below in turn, unchecked
int b = static_cast<int>(d);       // conversion between related types, checked at compile time

Base* base = new Derived;
Derived* der = dynamic_cast<Derived*>(base);  // checked at run time; nullptr if wrong type
// dynamic_cast needs a polymorphic base (at least one virtual function).
// On references, a failed dynamic_cast throws std::bad_cast.

const int* cp = &x;
int* p = const_cast<int*>(cp);     // removes const; writing through p is undefined if x is really const

char* bytes = reinterpret_cast<char*>(&x);  // reinterprets the bits; low-level code only
```

#### `reinterpret_cast`

Treats the same bits as a different type. Nothing is converted or checked, so it's the most dangerous cast.

- **What it does:** converts between unrelated pointer types, between pointer and reference types, and between pointers and integers.
- **What it can't do:** remove `const` (that's `const_cast`'s job).
- **Safe uses:** viewing any object as raw bytes through `char*`, `unsigned char*` or `std::byte*`; converting a pointer to `std::uintptr_t` and back; casting to another pointer type and back to the original.
- **The trap:** reading or writing an object through a pointer to an unrelated type, such as an `int` through a `float*`, breaks the *strict aliasing* rule and is undefined behavior. To reinterpret a value's bits, copy them with `std::bit_cast` (C++20) or `std::memcpy`.
- **Typical uses:** hardware registers, serialization, and C APIs such as sockets (`sockaddr_in*` to `sockaddr*`).
- **`void*`:** use `static_cast`, not `reinterpret_cast`.

```cpp
#include <bit>
#include <cstdint>
#include <cstring>

int x = 42;

auto* bytes = reinterpret_cast<unsigned char*>(&x);   // OK: view an object as bytes

auto addr = reinterpret_cast<std::uintptr_t>(&x);     // OK: pointer to integer...
int* same = reinterpret_cast<int*>(addr);             // ...and back gives the original pointer

float bad = *reinterpret_cast<float*>(&x);            // UNDEFINED: int read through a float*

float good = std::bit_cast<float>(x);                 // OK (C++20): copies the bits; sizes must match
float old;
std::memcpy(&old, &x, sizeof old);                    // OK before C++20
```

---

## 3. Operators and Control Flow

Logical and conditional operators, `sizeof`, loops and `switch`.

### Logical Operators

```cpp
!a          // NOT
a && b      // AND: b isn't evaluated if a is false
a || b      // OR: b isn't evaluated if a is true
not a; a and b; a or b;   // alternative spellings, also valid
```

### Ternary Operator

```cpp
int bigger = (a > b) ? a : b;   // condition ? result1 : result2
```

### `sizeof`

```cpp
sizeof(int);    // size of a type in bytes, e.g. 4
sizeof x;       // size of a variable; parentheses are optional for expressions
sizeof(char);   // always 1
```

Worked out at compile time. Returns a `size_t`.

### Loops

```cpp
while (n < 10) { ++n; }

do {                       // the body always runs at least once
    ++n;
} while (n < 10);

for (int n = 0; n < 10; n++) { /* ... */ }

for (int x : vec) { /* ... */ }    // range-based for
for (auto& x : vec) { x *= 2; }    // by reference, to change the elements

break;      // leaves the loop
continue;   // skips to the next iteration
```

### `switch`

```cpp
switch (choice) {
    case 1:
        std::cout << "one\n";
        break;              // without break, execution falls through to the next case
    case 2:
    case 3:                 // several values sharing one block
        std::cout << "two or three\n";
        break;
    default:
        std::cout << "something else\n";
}
```

Works on integer and enum types only, not on strings.

---

## 4. Functions

Declarations, overloading, default arguments, `inline`, return types and `static` local variables. See also [Function Pointers](#function-pointers) and [Lambda Expressions](#15-lambda-expressions).

### Declaration and Definition

```cpp
int add(int a, int b);        // declaration (prototype): usually in a header

int add(int a, int b) {       // definition: usually in a .cpp file
    return a + b;
}

void log(const std::string& msg);   // void: returns nothing
```

A function must be declared before it's called. Parameter names are optional in a declaration.

### Choosing a Parameter Type

| Parameter | Use when |
|-----------|----------|
| `T` | `T` is cheap to copy (`int`, `double`, pointers), or the function needs its own copy anyway |
| `const T&` | `T` is large and the function only reads it |
| `T&` | The function changes the caller's object |
| `T&&` | The function takes over a temporary's resources (see [Move Semantics](#16-move-semantics)) |
| `T*` | The argument is optional and may be `nullptr` |

Examples are in [Passing Arguments by Reference](#passing-arguments-by-reference).

### Function Overloading

```cpp
int    area(int side);              // same name, different parameter lists
double area(double w, double h);
double area(const Circle& c);

area(5);         // calls area(int)
area(2.0, 3.0);  // calls area(double, double)

int    f(int x);
double f(int x); // ERROR: can't overload on the return type alone
```

The compiler picks the best match for the arguments. If two overloads match equally well, the call is ambiguous and won't compile: with only `g(int)` and `g(double)`, the call `g(5L)` is an error.

### Default Arguments

```cpp
void connect(const std::string& host, int port = 80, bool secure = false);

connect("example.com");              // port 80, not secure
connect("example.com", 443);         // not secure
connect("example.com", 443, true);
```

- Defaults fill in from the right: once a parameter has a default, every parameter after it needs one too.
- You can't skip an argument in the middle: to pass `secure`, you must also pass `port`.
- Put the defaults in the declaration (the header) only, not again in the definition.

### `inline`

```cpp
// In a header, included by several .cpp files:
inline int clamp_to_byte(int x) { return x < 0 ? 0 : (x > 255 ? 255 : x); }

inline int instance_count = 0;   // C++17: an inline variable; all files share one instance
```

- Today `inline` means "this may be defined in more than one file". Without it, a function defined in a header causes a "multiple definition" link error once two `.cpp` files include it.
- It no longer controls whether the compiler inlines the call: the compiler decides that by itself.
- Functions defined inside a class body, `constexpr` functions and templates are `inline` automatically.

### Return Types

Note: the trailing return type is merely an alternative way to specify return type, more like how Python does it.
```cpp
int  add(int a, int b)        { return a + b; }   // traditional
auto add(int a, int b) -> int { return a + b; }   // trailing return type
```

Examples:
```cpp
auto square(int x) { return x * x; }              // C++14: the return type is deduced (int)
auto add(int a, int b) -> int { return a + b; }   // trailing return type

template <typename A, typename B>
auto mul(A a, B b) -> decltype(a * b) {            // a trailing return type can use the parameters
    return a * b;
}

[[nodiscard]] int parse(const std::string& s);   // warns if the caller ignores the result
[[noreturn]] void fatal(const std::string& msg);  // never returns: always throws or exits
```

### Returning Multiple Values

```cpp
#include <tuple>

std::pair<int, int> divide(int a, int b) { return {a / b, a % b}; }
// Next line unpacks the pair/tuple into two named variables
auto [quotient, remainder] = divide(17, 5);   // structured bindings (C++17): 3 and 2

std::tuple<std::string, int, bool> lookup();  // function declaration
auto [name, age, found] = lookup();           // another Python-like unpacking

struct MinMax { int min, max; };              // a struct gives the values names
MinMax min_max(const std::vector<int>& v);    // function declaration
auto [lo, hi] = min_max({4, 1, 7});           // structured bindings work on structs too
```

### `static` Local Variables

```cpp
int next_id() {
    static int id = 0;   // initialized once, on the first call, then keeps its value
    return ++id;
}

next_id();   // 1
next_id();   // 2
```

The first-call initialization is thread-safe (since C++11).

---

## 5. Preprocessor

Directives that change the source text before it's compiled.

### `#include`

```cpp
#include <vector>       // standard and system headers: searches the system paths
#include "MyClass.h"    // your own headers: searches the current directory first
```

### `#define`

```cpp
#define PI 3.14159               // object-like macro: plain text substitution
#define SQUARE(x) ((x) * (x))    // function-like macro: parenthesize everything
#undef PI
```

Macros ignore scope and types, and arguments can be evaluated more than once: `SQUARE(i++)` expands to `((i++) * (i++))`, which is undefined behavior. Prefer `constexpr double pi = 3.14159;` and ordinary (or `inline`) functions.

### Conditional Compilation

```cpp
#ifdef DEBUG
    std::cout << "debug build\n";
#endif

#if defined(_WIN32)
    // Windows-only code
#elif defined(__linux__)
    // Linux-only code
#else
    // everything else
#endif
```

Define a symbol from the command line with `g++ -DDEBUG main.cpp`.

### Include Guards

```cpp
// MyClass.h
#ifndef MYCLASS_H
#define MYCLASS_H

// ... declarations ...

#endif
```

#### `#pragma once`

```cpp
// MyClass.h
#pragma once

class MyClass {
    // ...
};
```

Put it on the first line of a header. The compiler then skips the file if it has already been included in the same source file, which is the same job as an include guard.

- **Pros:** one line instead of three; no macro name to invent, so no clash when two headers pick the same guard name (one of them silently disappears); no risk of a typo between the `#ifndef` and the `#define`.
- **Cons:** it isn't in the C++ standard, although GCC, Clang and MSVC all support it. The compiler recognizes the file by its location, so the same header reached by two different paths (symbolic links, copies, some network drives) can be included twice. Include guards don't have this problem.
- **Both:** some projects use `#pragma once` and an include guard together.

---

## 6. Pointers and References

Raw pointers, references (`&`), pointer arithmetic and `nullptr`.

### Pointers

```cpp
int *p = &x;   // using reference operator on x
int y = *p;    // using dereference operator on p
```

### References

Once bound to something, a reference can never be bound to something else.

```cpp
int x = 10;
int& r = x;     // r is an alias for x
r = 20;         // x is now 20
&r == &x;       // true—same address, same object
```

### Passing Arguments by Reference

```cpp
void byValue(int x)        { x = 1; }    // changes a copy
void byReference(int& x)   { x = 1; }    // changes contents of the caller's variable
void byPointer(int* x)     { *x = 1; }   // C style; the caller passes an address
void byConstRef(const std::string& s);   // no copy and no changes: the usual choice for large objects

int n = 0;
byValue(n);       // n is still 0
byReference(n);   // n is now 1
byPointer(&n);    // n is 1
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

## 7. Classes and Objects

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

### Access Specifiers

```cpp
class Base {
public:      // accessible from anywhere
    int a;
protected:   // accessible from this class and derived classes
    int b;
private:     // accessible from this class (and its friends) only
    int c;
};
```

- Members of a `class` are `private` by default; members of a `struct` are `public` by default.
- Inheritance has an access level too: `class D : public B` keeps `B`'s access levels, `protected` makes `B`'s public members protected, and `private` makes everything private. Inheritance is `private` by default for a `class` and `public` for a `struct`.

### Copy Constructor

Runs when a new object is created from an existing one. Write your own when the class owns a resource that needs a deep copy.

```cpp
class Buffer {
public:
    Buffer(size_t n) : size_(n), data_(new int[n]) {}
    Buffer(const Buffer& other)                       // copy constructor
        : size_(other.size_), data_(new int[other.size_]) {
        std::copy(other.data_, other.data_ + size_, data_);
    }
    ~Buffer() { delete[] data_; }
private:
    size_t size_;
    int* data_;
};

Buffer a(10);
Buffer b(a);     // copy constructor
Buffer c = a;    // also the copy constructor, not assignment
```

If you need a copy constructor, you almost certainly need copy assignment and a destructor too. See [Rule of Five](#rule-of-five).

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

## 8. Inheritance and Polymorphism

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

### Abstract Base Classes

A class with at least one pure virtual function (`= 0`) is abstract: it can't be instantiated. A derived class stays abstract until it overrides every pure virtual function.

```cpp
Shape s;           // ERROR: Shape is abstract
Circle c;          // OK: Circle overrides area()
Shape* p = &c;     // OK: pointers and references to an abstract class are fine
p->area();         // calls Circle::area()
```

---

## 9. Operator Overloading

Custom behavior for operators such as `+`, `==`, `<<` and `[]`, including the spaceship operator `<=>` (C++20).

### Overloading an Operator

```cpp
#include <ostream>

struct Vec2 {
    double x, y;

    Vec2 operator+(const Vec2& o) const { return {x + o.x, y + o.y}; }
    bool operator==(const Vec2& o) const = default;                     // C++20
    Vec2& operator++()    { ++x; ++y; return *this; }                   // prefix: ++v
    Vec2  operator++(int) { Vec2 old = *this; ++*this; return old; }    // postfix: v++ (dummy int)
};

// A non-member, so that the stream goes on the left: std::cout << v
std::ostream& operator<<(std::ostream& os, const Vec2& v) {
    return os << '(' << v.x << ", " << v.y << ')';
}
```

### Prefix vs. Postfix Increment

```cpp
x = ++i; // x gets post-increment value of i (i's new value)
x = i++; // x gets pre-increment value of i (i's old value)
```

---

## 10. Exception Handling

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

## 11. Memory Management

Manual allocation with `new` and `delete`, plus the smart pointers `std::unique_ptr`, `std::shared_ptr` and `std::weak_ptr`.

### `new` and `delete`

```cpp
int* p = new int(5);              // one object
delete p;

int* arr = new int[10];           // an array
delete[] arr;                     // arrays need delete[], not delete

MyClass* obj = new MyClass(43);   // the constructor runs
delete obj;                       // the destructor runs

p = nullptr;                      // avoids a dangling pointer
```

Every `new` needs exactly one matching `delete`. Prefer smart pointers or containers, which do this for you.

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

## 12. RAII

Resource Acquisition Is Initialization: resources are tied to object lifetime, so they are released automatically when the object goes out of scope.

```cpp
// f is destroyed automatically when it goes out of scope — no need to close by hand
std::ifstream f("data.txt");
```

---

## 13. Standard Template Library

Containers (`vector`, `map`, `unordered_map`), iterators and algorithms (`sort`, `find`, `transform`).

### Arrays

```cpp
#include <array>

int c_arr[5] = {1, 2, 3, 4, 5};              // C-style: fixed size, decays to a pointer
int len = sizeof(c_arr) / sizeof(c_arr[0]);  // 5 (only works before it decays)

std::array<int, 5> arr = {1, 2, 3, 4, 5};    // STL: just as fast, but knows its size
arr.size();                                  // 5
arr.at(10);                                  // throws std::out_of_range
for (int x : arr) { /* ... */ }
```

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

## 14. Templates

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

### `class` vs. `typename`

`template <class T>` and `template <typename T>` mean exactly the same thing. The `template <...>` line goes directly before the function or class declaration.

---

## 15. Lambda Expressions

Anonymous functions with capture lists (`[=]`, `[&]`), usable as callbacks and with algorithms.

### Syntax

```cpp
// Define a lambda function
auto add = [](int a, int b) { return a + b; };
add(2, 3);                                       // 5

// How to specify return type
auto divide = [](double a, double b) -> double {  // explicit return type
    return a / b;
};

[] { std::cout << "called immediately\n"; }();   // () is optional when there are no parameters
```

Every lambda has its own unnamed type, so store one in `auto`, pass it as a template parameter, or wrap it in `std::function`.

### Captures

"Capturing" means using variables from the function in which lambda function is declared, same idea as with a function-declared-within-a-function in Python.

Examples:
```cpp
int a = 10;
auto by_value = [a]  { return a; };   // uses the value a has NOW, i.e. 10
auto by_ref   = [&a] { return a; };   // uses whatever value a has at call time

a = 20;
std::cout << by_value() << ' ' << by_ref();   // prints: 10 20
```

Rules:
```cpp
int x = 1, y = 2;

[]      { /* ... */ };   // captures nothing
[x]     { /* ... */ };   // x by value: a copy, taken when the lambda is created
[&x]    { /* ... */ };   // x by reference
[=]     { /* ... */ };   // everything it uses, by value
[&]     { /* ... */ };   // everything it uses, by reference
[=, &y] { /* ... */ };   // everything by value, except y by reference
[&, x]  { /* ... */ };   // everything by reference, except x by value

[this]  { /* ... */ };   // inside a member function: members, through the this pointer
[*this] { /* ... */ };   // a copy of the whole object (C++17)

[n = x + 1] { /* ... */ };           // init-capture (C++14): a new variable from any expression
[p = std::move(ptr)] { /* ... */ };  // init-capture can move in move-only types like unique_ptr
```

- Variables captured by value are `const` inside the lambda unless it's declared `mutable`.
- A lambda that captures by reference must not outlive what it captured. Watch out when returning a lambda, storing it, or handing it to a thread.
- Global and `static` variables aren't captured; the lambda uses them directly.
- `[=]` capturing `this` implicitly is deprecated in C++20. Write `[=, this]` instead.

### `mutable`

```cpp
int count = 0;
auto counter = [count]() mutable { return ++count; };   // changes its own copy
counter();   // 1
counter();   // 2
// count is still 0
```

### Generic Lambdas

```cpp
auto print = [](const auto& v) { std::cout << v << '\n'; };   // C++14: works like a template
print(42);
print("hello");

auto sum = []<typename T>(T a, T b) { return a + b; };         // C++20: a named template parameter
sum(1, 2);       // OK
sum(1, 2.5);     // ERROR: T can't be both int and double
```

### With Algorithms

```cpp
std::vector<int> v = {5, 2, 8, 1, 9};

std::sort(v.begin(), v.end(), [](int a, int b) { return a > b; });   // descending: 9 8 5 2 1

int limit = 4;
auto n = std::count_if(v.begin(), v.end(), [limit](int x) { return x > limit; });   // 3

std::erase_if(v, [](int x) { return x % 2 == 0; });   // C++20: removes the even numbers
```

### `std::function`

`std::function` is a variable that can hold "something you can call". The template argument is the call signature: `std::function<int(int, int)>` holds anything that takes two `int`s and returns an `int`.

The problem it solves: every lambda has its own unique, unnamed type, and a functor class is a type of its own too. So there's no ordinary type you can write for a member variable, a container element or a non-template parameter that means "a lambda". A plain function pointer has a name you can write, but it can't hold a lambda that captures anything. `std::function` is one type that can hold any of them: a function pointer, a lambda with or without captures, or a functor object.

```cpp
#include <functional>

std::function<int(int, int)> op = [](int a, int b) { return a * b; };
op(3, 4);                    // 12
op = std::plus<int>{};       // now holds a different callable of a different type
op(3, 4);                    // 7

std::vector<std::function<void()>> callbacks;   // different lambdas in one container
callbacks.push_back([] { std::cout << "first\n"; });
int n = 5;
callbacks.push_back([n] { std::cout << n << '\n'; });   // captures, so a function pointer couldn't hold it
for (auto& f : callbacks) f();

std::function<void()> empty;
if (!empty) { /* nothing stored yet */ }      // calling an empty one throws std::bad_function_call
```

Its main use is storing a callback to call later, as in an event handler:

```cpp
class Button {
public:
    void on_click(std::function<void()> handler) { m_handler = std::move(handler); }
    void click() { if (m_handler) m_handler(); }

private:
    std::function<void()> m_handler;   // a member can't be "some lambda type", but it can be this
};

Button b;
int clicks = 0;
b.on_click([&clicks] { ++clicks; });
b.click();                   // clicks is now 1
```

`std::function` has a cost: a call through it can't be inlined, and it may allocate memory. To just accept a callable as a parameter, a template or an `auto` parameter is cheaper. Use `std::function` when you need to store one.

---

## 16. Move Semantics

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

## 17. Concepts

Named constraints on template parameters (C++20), which give clearer compile errors.

### Constraining a Template

A constraint is a compile-time condition that a template argument must meet. A *requires clause* (`requires` followed by a condition, placed after the template parameter list) attaches one to a template. `std::integral<T>` is a `bool` that's `true` when `T` is an integer type, so the first `twice` below reads as "this template exists only for types `T` where `std::integral<T>` is true".

When the condition is false, the compiler drops the template from consideration, as if it hadn't been declared. That's what `std::enable_if` used to do, but here the condition is readable and the error message names the condition that failed, instead of pages of failed substitutions from deep inside the template.

Three ways to write the same constraint:

```cpp
#include <concepts>

template <typename T>
    requires std::integral<T>                // 1. a requires clause
T twice(T x) { return x * 2; }

template <std::integral T>                    // 2. the concept in place of typename
T twice2(T x) { return x * 2; }

auto twice3(std::integral auto x) { return x * 2; }   // 3. abbreviated function template

twice(4);      // OK
twice(4.5);    // ERROR: and the message says double doesn't satisfy std::integral
```

### Writing a Concept

A concept is a named, reusable compile-time test on a type. It's declared like a variable template whose value is a `bool` condition: `template <typename T> concept Name = condition;`. Then `Name<SomeType>` is `true` or `false` at compile time, and the name can go anywhere a constraint can (a requires clause, in place of `typename`, or before `auto`).

Think of it as an interface checked at compile time. `HasArea` below accepts any type that has `area()` and `name()` member functions, with no base class and no `virtual` needed, but unlike plain templates the requirement is written down and checked at the call site.

```cpp
template <typename T>
concept HasArea = requires(const T& s) {
    { s.area() } -> std::convertible_to<double>;   // area() must exist and return something like a double
    s.name();                                      // name() must exist; any return type
};

template <typename T>
concept Number = std::integral<T> || std::floating_point<T>;   // combine concepts with && and ||

double total_area(const HasArea auto& a, const HasArea auto& b) {
    return a.area() + b.area();
}
```

### Requires Expressions

Most concepts are about what you can *do* with a type ("it has a `size()`", "it can be added") rather than what it *is*. A *requires expression* checks that: `requires (parameters) { requirements; }` is a `bool` that's `true` when every requirement inside it is valid for the type.

Each requirement is a statement about the type. It's only checked to see whether it would compile; it is never run. The parameters (`c` below) are imaginary objects, there just so you have something to write expressions with. So `c.begin();` means "calling `begin()` on a `T` must compile".

`requires` has two jobs, which is confusing. A requires *clause* (previous section) attaches a condition to a template. A requires *expression* (this section) is a condition. They can appear together, as `template <typename T> requires requires (T x) { x + x; }`, but it's cleaner to put the expression in a named concept.

The four kinds of requirement that can go inside `requires { }`:

```cpp
template <typename T>
concept SmallContainer = requires(T c) {
    typename T::value_type;                         // type: the nested type must exist
    c.begin();                                      // simple: the expression must compile
    { c.size() } -> std::same_as<std::size_t>;      // compound: also checks the result type
    requires sizeof(typename T::value_type) <= 8;   // nested: the condition must be true
};

static_assert(SmallContainer<std::vector<int>>);
static_assert(!SmallContainer<int>);
```

A `requires` expression also works on its own, without a named concept:

```cpp
template <typename T>
std::size_t length(const T& x) {
    if constexpr (requires { x.size(); })
        return x.size();
    else
        return 1;
}
```

### Common Standard Concepts

| Concept | Satisfied when |
|---------|----------------|
| `std::integral<T>` | `T` is an integer type (including `bool` and `char`) |
| `std::floating_point<T>` | `T` is `float`, `double` or `long double` |
| `std::same_as<T, U>` | `T` and `U` are the same type |
| `std::convertible_to<From, To>` | `From` converts implicitly to `To` |
| `std::derived_from<D, B>` | `D` publicly inherits from `B` |
| `std::invocable<F, Args...>` | `F` can be called with `Args...` |
| `std::equality_comparable<T>` | `T` supports `==` and `!=` |
| `std::totally_ordered<T>` | `T` supports `<`, `>`, `<=` and `>=` |
| `std::copyable<T>` / `std::movable<T>` | `T` can be copied / moved |
| `std::ranges::range<R>` | `R` has `begin()` and `end()` (in `<ranges>`) |

---

## 18. Compile-Time Computation

`constexpr`, `consteval`, `static_assert` and template metaprogramming.

The idea is to have the compiler do work once, at build time, instead of the program doing it on every run. That gives you:

- **No run-time cost.** The result is baked into the executable as a constant, as if you'd typed it in yourself.
- **Values where the language demands a constant.** Array sizes, template arguments, `case` labels and `std::array` sizes all need compile-time values. A `constexpr` function can compute them, where before you'd have needed a macro or a hand-written number.
- **Errors at build time.** A mistake found during compile-time evaluation stops the build, so it can't reach users. Undefined behavior, such as overflow or reading past the end of an array, is a compile error inside a constant evaluation.
- **No magic numbers.** Instead of pasting in a table of values made by a separate script, you write the code that makes the table and the compiler runs it.

```cpp
#include <array>

constexpr std::array<int, 10> make_squares() {
    std::array<int, 10> t{};
    for (int i = 0; i < 10; ++i) t[i] = i * i;
    return t;
}

constexpr auto squares = make_squares();   // built by the compiler; no loop runs at start-up
static_assert(squares[9] == 81);           // checked while compiling
```

### `constexpr`

```cpp
constexpr int square(int x) { return x * x; }   // can run at compile time or at run time

constexpr int a = square(5);   // worked out by the compiler (a is also const)
int b = square(n);             // also fine: n is only known at run time, so this runs at run time

int arr[square(3)];            // an array size must be a compile-time constant: OK
```

`constexpr` functions can use loops and local variables (C++14), and since C++20 also `try` blocks, virtual calls, and `std::vector` or `std::string` as long as they're freed before the function returns.

### `consteval` and `constinit`

```cpp
consteval int cube(int x) { return x * x * x; }   // C++20: must run at compile time
constexpr int c = cube(3);    // OK
int d = cube(n);              // ERROR: n isn't known at compile time

constinit int counter = 42;   // C++20: initialized at compile time, but not const
counter++;                    // OK
```

`constinit` only applies to global, `static` and `thread_local` variables. It guarantees there's no run-time initialization, which avoids the *static initialization order fiasco*.

### `if constexpr`

```cpp
#include <string>
#include <type_traits>

template <typename T>
std::string describe(const T& x) {
    if constexpr (std::is_integral_v<T>)
        return "integer: " + std::to_string(x);
    else if constexpr (std::is_floating_point_v<T>)
        return "floating point: " + std::to_string(x);
    else
        return "something else";
}

describe(42);              // "integer: 42"
describe("hi");            // "something else"
```

The branches that aren't taken are never compiled for that `T`, so `std::to_string(x)` doesn't have to work for every type.

### `static_assert`

`static_assert` is an `assert` that's checked by the compiler instead of at run time. If the condition is false, the build fails with your message. It costs nothing at run time, since it generates no code.

Use it to write down an assumption the code depends on, so the build breaks, with a clear message, the moment the assumption stops being true: on a new platform, after someone changes a struct, or when a template is used with a type it wasn't written for. A run-time `assert` only catches the problem if that line happens to run during testing, and only in debug builds.

```cpp
static_assert(sizeof(int) == 4, "this code assumes a 32-bit int");
static_assert(sizeof(void*) == 8);   // C++17: the message is optional

struct FileHeader {                  // must match a binary file format exactly
    std::uint32_t magic;
    std::uint16_t version;
    std::uint16_t flags;
};
static_assert(sizeof(FileHeader) == 8, "FileHeader has padding or a wrong field size");

template <typename T>
class Packet {
    static_assert(std::is_trivially_copyable_v<T>, "T must be trivially copyable");
};
```

### Type Traits

```cpp
#include <type_traits>

static_assert(std::is_integral_v<int>);
static_assert(std::is_pointer_v<int*>);
static_assert(std::is_same_v<int, int>);
static_assert(std::is_base_of_v<Shape, Circle>);

using A = std::remove_reference_t<int&>;          // int
using B = std::remove_cvref_t<const int&>;        // int (C++20)
using C = std::decay_t<int[5]>;                   // int*
using D = std::conditional_t<true, int, double>;  // int
```

`_v` gives a trait's `bool` value and `_t` gives its resulting type. They're shorthand for `::value` and `::type`.

### Template Metaprogramming

The classic approach (the old way) is recursive templates, with a specialization to stop the recursion:

```cpp
template <unsigned N>
struct Factorial {
    static constexpr unsigned long long value = N * Factorial<N - 1>::value;
};

template <>
struct Factorial<0> {
    static constexpr unsigned long long value = 1;
};

static_assert(Factorial<5>::value == 120);
```

A `constexpr` function now does the same job far more readably:

```cpp
constexpr unsigned long long factorial(unsigned n) {
    return n <= 1 ? 1 : n * factorial(n - 1);
}

static_assert(factorial(5) == 120);
```

---

## 19. Concurrency

`std::thread`, `std::mutex`, `std::atomic`, `std::async` and `std::future`, plus coroutines (C++20).

### Threads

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

#### Passing Arguments

```cpp
void work(int a, int b);
void work_ref(int& x);

int x = 0;
std::thread t1(work, 1, 2);              // arguments are copied into the thread
std::thread t2(work_ref, std::ref(x));   // std::ref passes a reference instead
std::thread t3([] { std::cout << "a lambda works too\n"; });

t1.join();     // waits for the thread to finish
t2.join();
t3.detach();   // lets it run on its own
```

Every `std::thread` must be joined or detached before it's destroyed. Otherwise the program calls `std::terminate`.

#### `std::jthread` (C++20)

```cpp
std::jthread jt([](std::stop_token st) {
    while (!st.stop_requested()) {
        // ... work ...
    }
});

jt.request_stop();   // asks it to finish
// no join() needed: the destructor requests a stop and joins
```

### Mutexes and Locks

```cpp
#include <mutex>

std::mutex m;
int counter = 0;

void increment() {
    std::lock_guard<std::mutex> lock(m);   // locks now, unlocks when lock goes out of scope (RAII)
    ++counter;
}

std::mutex a, b;

void transfer() {
    std::scoped_lock lock(a, b);   // C++17: locks several mutexes at once without deadlocking
    // ...
}

void flexible() {
    std::unique_lock<std::mutex> lock(m);   // like lock_guard, but can unlock early and relock,
    // ...                                  // and it's the one condition variables need
    lock.unlock();
}
```

- Avoid calling `m.lock()` and `m.unlock()` yourself: if an exception is thrown in between, the mutex stays locked.
- For many readers and one writer, use `std::shared_mutex` with `std::shared_lock` for reading and `std::unique_lock` for writing.

### Atomics

```cpp
#include <atomic>

std::atomic<int> hits{0};
hits++;               // thread-safe, no mutex needed
hits.fetch_add(5);
int now = hits.load();
hits.store(0);

std::atomic<bool> done{false};   // a simple flag shared between threads
```

An atomic protects one variable. When several values have to change together, use a mutex.

### Futures and `async`

```cpp
#include <future>

int compute(int x) { return x * x; }

std::future<int> f = std::async(std::launch::async, compute, 7);   // runs on another thread
// ... do other work ...
int result = f.get();   // waits for the result: 49. get() can only be called once.

// A promise sets a value in one thread that a future reads in another
std::promise<int> p;
std::future<int> fp = p.get_future();
std::thread t([&p] { p.set_value(42); });
int answer = fp.get();   // 42
t.join();
```

- An exception thrown by the task is rethrown by `get()`.
- Without `std::launch::async`, the library may defer the task and run it inside `get()` instead.

### Condition Variables

```cpp
#include <condition_variable>

std::mutex m;
std::condition_variable cv;
bool ready = false;

void waiter() {
    std::unique_lock<std::mutex> lock(m);
    cv.wait(lock, [] { return ready; });   // unlocks while waiting; the check handles spurious wakeups
    // ... ready is true and m is locked here ...
}

void notifier() {
    {
        std::lock_guard<std::mutex> lock(m);
        ready = true;
    }
    cv.notify_one();   // or notify_all()
}
```

### Coroutines (C++20)

A coroutine is a function that can pause and resume. Any function that uses `co_await`, `co_yield` or `co_return` is one.

```cpp
#include <generator>   // C++23

std::generator<int> count_to(int n) {
    for (int i = 1; i <= n; ++i)
        co_yield i;   // hands back a value and pauses here
}

for (int x : count_to(3))
    std::cout << x;   // 123
```

- C++20 only provides the language machinery. You write the coroutine's return type yourself or use a library. C++23 adds `std::generator`.
- Coroutines aren't threads: a coroutine runs on whichever thread resumes it.
