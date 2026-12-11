# C++ Cheat Sheet

## Table of contents

- [Compile and run](#compile-and-run)
- [`++` operator](#-operator)
- [`auto` keyword](#auto-keyword)
- [Pointers, references, and `&&`](#pointers-references-and-)
  - [Pointers](#pointers)
  - [References](#references)
  - [Double-ampersand (rvalue) references](#double-ampersand-rvalue-references)
- [`const` keyword](#const-keyword)
- [Classes](#classes)
- [Inheritance](#inheritance)
- [Virtual functions](#virtual-functions)
- [Templates](#templates)
- [RAII](#raii)
- [`unique_ptr` and `shared_ptr`](#unique_ptr-and-shared_ptr)
  - [`unique_ptr` — one owner, deleted when it goes out of scope](#unique_ptr--one-owner-deleted-when-it-goes-out-of-scope)
  - [`shared_ptr` — multiple owners, deleted when last one goes out of scope](#shared_ptr--multiple-owners-deleted-when-last-one-goes-out-of-scope)
- [STL](#stl)
  - [Vector](#vector)
  - [Map](#map)
  - [Other containers](#other-containers)
- [Exceptions](#exceptions)
- [Threading](#threading)
- [String](#string)
  - [Construction](#construction)
  - [Access and info](#access-and-info)
  - [Modification](#modification)
- [Rule of Five](#rule-of-five)

## Compile and run

```sh
g++ .\main.cpp -o .\main.exe
.\main.exe
```

---

## `++` operator

```cpp
x = ++i; // x gets post-increment value of i
x = i++; // x gets pre-increment value of i
```

---

## `auto` keyword

```cpp
auto x = 7; // figures out that it's an int from context
```

Good news: don't have to remember type when you want an iterator to go through a map — the compiler infers.

---

## Pointers, references, and `&&`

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

### Double-ampersand (rvalue) references

References something about to be destroyed anyway.

```cpp
MyVector& operator=(MyVector&& other) noexcept;

int x = 5;
int& a = x;              // OK
int& b = 5;              // ERROR: can't bind lvalue ref to rvalue
int&& c = 5;             // OK
int&& d = x;             // ERROR: can't bind rvalue ref to lvalue
int&& e = std::move(x);  // OK
```

---

## `const` keyword

```cpp
const double pi = 3.14159265; // can't modify value

// Class member function — promises not to modify object contents
int get_value() const;

// The pointer can be changed, but not used to modify the object
const MyClass* p_my_class = &obj;

// The pointer CAN'T be changed, but changes can be made to the object
MyClass* const p_my_class = &obj;
```

---

## Classes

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

---

## Inheritance

```cpp
class MyClass2 : public MyClass {
public:
    // ...
};
```

---

## Virtual functions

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

## Templates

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

## RAII

RAII stands for **Resource Acquisition Is Initialization**.

```cpp
// f is destroyed automatically when it goes out of scope — no need to close by hand
std::ifstream f("data.txt");
```

---

## `unique_ptr` and `shared_ptr`

### `unique_ptr` — one owner, deleted when it goes out of scope

```cpp
#include <memory>

std::unique_ptr<Widget> a = std::make_unique<Widget>();

auto p = std::make_unique<Widget>();
use(*p);                    // dereference is fine, p still owns
use(p.get());               // getting raw pointer is fine, p still owns
consume(std::move(p));      // ownership transferred, p is now null
```

### `shared_ptr` — multiple owners, deleted when last one goes out of scope

```cpp
auto a = std::make_shared<Widget>();   // refcount = 1
auto b = a;                            // refcount = 2, both own it

// From raw pointer
Widget* raw = new Widget;
std::shared_ptr<Widget> a(raw);  // creates control block

// POTENTIAL DANGER: two objects could hold shared_ptrs to each other (use weak_ptr to break cycles)
```

---

## STL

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

### Other containers

| Container | Notes |
|-----------|-------|
| `array`   | Thin wrapper around a C-style array |
| `list`    | Quick insertions |

> When `insert()` is applied on an iterator, the inserted element always goes **before** the element being pointed to.

---

## Exceptions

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

## Threading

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

---

## String

### Construction

```cpp
std::string a;                          // empty
std::string b = "hello";                // from C-string literal
std::string c("hello");                 // same
std::string d(5, 'x');                  // "xxxxx"
std::string e(b);                       // copy
std::string f(b.begin(), b.begin()+3);  // "hel"
std::string g = std::move(b);           // move; b is now valid but unspecified
```

### Access and info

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

### Modification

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

## Rule of Five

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
