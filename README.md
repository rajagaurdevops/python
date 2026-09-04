# 🐍 Python Zero-to-Hero: Complete Hands-on Master Guide

> **A comprehensive, practical documentation covering Python fundamentals, data structures, control flow, functions, recursion, object-oriented programming (OOP), file I/O, and real-world scripts.**

---

## 📑 Table of Contents

1. [Python Fundamentals & String Manipulation (`string-modify.py`, `python.py`)](#1-python-fundamentals--string-manipulation)
2. [Conditional Statements & Decision Making (`if_elif_else.py`)](#2-conditional-statements--decision-making)
3. [Loops & Control Flow (`loops_detiels.py`, `for_loop.py`, `while_loop.py`, `break_continue.py`, `range_function.py`, `table.py`)](#3-loops--control-flow)
4. [Python Data Structures (`list.py`, `tuple.py`, `dictionary.py`, `set.py`)](#4-python-data-structures)
   - [Lists (`list.py`)](#41-lists-mutable-ordered-sequences)
   - [Tuples (`tuple.py`)](#42-tuples-immutable-ordered-sequences)
   - [Dictionaries (`dictionary.py`)](#43-dictionaries-key-value-mappings)
   - [Sets (`set.py`)](#44-sets-unique-unordered-collections)
5. [Functions, Arguments, Scope & Recursion (`function_recursion.py`, `python.py`)](#5-functions-arguments-scope--recursion)
   - [Functions & Parameters](#51-functions--parameters)
   - [Positional, Keyword, `*args` & `**kwargs`](#52-positional-keyword-args--kwargs)
   - [Variable Scope: Local, Global & Nonlocal](#53-variable-scope-local-global--nonlocal)
   - [Recursion & Call Stack](#54-recursion--the-call-stack)
6. [Object-Oriented Programming (OOP) (`opps.py`)](#6-object-oriented-programming-oop)
   - [Classes, Objects & Constructors (`__init__`)](#61-classes-objects--the-__init__-constructor)
   - [Instance vs Class Attributes](#62-instance-vs-class-attributes)
   - [Methods & Static Methods (`@staticmethod`)](#63-methods--static-methods)
   - [Abstraction & Encapsulation](#64-abstraction--encapsulation)
7. [File I/O & OS Module (`File_io.py`)](#7-file-io--os-module)
   - [File Modes & Operations](#71-file-modes--operations)
   - [The `with` Context Manager](#72-the-with-context-manager)
   - [File Searching & Word Parsing](#73-file-searching--word-parsing)
8. [Practice Questions & Utility Projects (`questions.py`, `birthday.py`, `birthday1.py`)](#8-practice-questions--utility-projects)
9. [Repository File Map](#9-repository-file-map)

---

## 1. Python Fundamentals & String Manipulation

📁 **Files:** [`string-modify.py`](./string-modify.py), [`python.py`](./python.py)

### How Strings Work in Python
Strings in Python are **immutable sequences of Unicode characters**. Because strings are immutable, any modification method returns a *new* string without altering the original.

```
Index:    0   1   2   3   4   5   6   7   8   9  10  11  12
String:   H   e   l   l   o   ,       W   o   r   l   d   !
-Index: -13 -12 -11 -10  -9  -8  -7  -6  -5  -4  -3  -2  -1
```

### Essential String Methods:
* **`.upper()` / `.lower()`**: Transforms case.
  ```python
  a = "Hello, World!"
  print(a.upper())  # "HELLO, WORLD!"
  print(a.lower())  # "hello, world!"
  ```
* **`.strip()`**: Removes leading and trailing whitespaces.
  ```python
  a = "  Hello, World!  "
  print(a.strip())  # "Hello, World!"
  ```
* **`.replace(old, new)`**: Replaces occurrences of a substring.
  ```python
  a = "Hello, World!"
  print(a.replace("H", "J"))  # "Jello, World!"
  ```
* **`.split(delimiter)`**: Splits string into a list based on separator.
  ```python
  a = "apple,banana,mango"
  print(a.split(","))  # ['apple', 'banana', 'mango']
  ```

### Formatted Strings (f-strings)
Introduced in Python 3.6+, f-strings provide fast, readable string interpolation:
```python
name = "Raja"
age = 20
price = 59.9984

# Interpolation with expression evaluation & decimal precision formatting
print(f"My name is {name}, and I am {age} years old.")
print(f"Formatted Price: ${price:.2f}")   # Output: $60.00
print(f"Calculated: {10 * 5} INR")         # Output: 50 INR
```

---

## 2. Conditional Statements & Decision Making

📁 **File:** [`if_elif_else.py`](./if_elif_else.py)

### How Conditionals Work
Python evaluates expressions to a boolean value (`True` or `False`) and routes code execution accordingly using indentation.

```
               [ Condition 1 ]
                  /        \
             (True)        (False)
              /                \
      [ Execute Block 1 ]   [ Condition 2 (elif) ]
                               /            \
                          (True)            (False)
                           /                    \
                  [ Execute Block 2 ]     [ Execute else Block ]
```

### Syntax Patterns:
```python
# 1. Simple if-elif-else
number = 14
if number % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")

# 2. Finding the greatest of three numbers
num1, num2, num3 = 45, 78, 23
if num1 >= num2 and num1 >= num3:
    print(f"Largest: {num1}")
elif num2 >= num1 and num2 >= num3:
    print(f"Largest: {num2}")
else:
    print(f"Largest: {num3}")

# 3. Nested if
x = 25
if x > 10:
    print("Above 10")
    if x > 20:
        print("Also above 20")
    else:
        print("Not above 20")
```

---

## 3. Loops & Control Flow

📁 **Files:** [`loops_detiels.py`](./loops_detiels.py), [`for_loop.py`](./for_loop.py), [`while_loop.py`](./while_loop.py), [`break_continue.py`](./break_continue.py), [`range_function.py`](./range_function.py), [`table.py`](./table.py)

Loops are used for repeating blocks of code based on a condition (`while`) or traversing an iterable collection (`for`).

### 3.1 The `while` Loop
Repeats as long as the condition evaluates to `True`. Requires manual loop variable initialization and increment/decrement to prevent infinite loops.

```python
# Print numbers from 1 to 5
i = 1
while i <= 5:
    print(f"Count: {i}")
    i += 1
```

### 3.2 The `for` Loop
Used for sequential traversal over lists, tuples, strings, dictionaries, or ranges.

```python
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(f"Fruit: {fruit}")
```

### 3.3 The `range()` Function
Generates an immutable sequence of numbers. Syntax: `range(start, stop[, step])`
* `range(stop)`: Starts at `0`, stops at `stop - 1`.
* `range(start, stop)`: Starts at `start`, stops at `stop - 1`.
* `range(start, stop, step)`: Increments by `step`.

```python
# 1 to 10
for i in range(1, 11):
    print(i, end=" ")  # 1 2 3 4 5 6 7 8 9 10

# Even numbers 2 to 20
for i in range(2, 21, 2):
    print(i, end=" ")  # 2 4 6 8 10 12 14 16 18 20

# Countdown 10 to 1
for i in range(10, 0, -1):
    print(i, end=" ")  # 10 9 8 7 6 5 4 3 2 1
```

### 3.4 Loop Control Statements (`break`, `continue`, `pass`)

| Keyword | Behavior | Real-World Use Case |
| :--- | :--- | :--- |
| **`break`** | Exits the loop immediately | Stopping a search once an item is found |
| **`continue`** | Skips the rest of current iteration & jumps to next | Skipping invalid data/odd numbers |
| **`pass`** | Null statement (placeholder) | Defining empty loop/function for future code |

```python
# break example
for num in range(1, 10):
    if num == 5:
        break  # Loop stops completely when num reaches 5
    print(num)

# continue example
for num in range(1, 6):
    if num == 3:
        continue  # Skips 3, continues with 4 and 5
    print(num)
```

---

## 4. Python Data Structures

Python provides four built-in collection data types:

| Data Structure | Syntax | Ordered? | Mutable? | Allows Duplicates? | Indexing? |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **List** | `[1, 2, 3]` | ✅ Yes | ✅ **Yes** | ✅ Yes | ✅ `list[0]` |
| **Tuple** | `(1, 2, 3)` | ✅ Yes | ❌ **No (Immutable)** | ✅ Yes | ✅ `tuple[0]` |
| **Dictionary** | `{"k": "v"}` | ✅ Yes (3.7+) | ✅ **Yes (Keys immutable)** | ❌ No duplicate keys | ✅ `dict["k"]` |
| **Set** | `{1, 2, 3}` | ❌ No | ✅ **Yes** | ❌ **No (Unique only)** | ❌ No |

---

### 4.1 Lists (Mutable Ordered Sequences)
📁 **File:** [`list.py`](./list.py)

```python
# Creating & indexing
marks = [85, 92, 78, 90, 88]
print(marks[0])     # 85
print(marks[-1])    # 88 (last element)
print(marks[1:4])   # Slicing: [92, 78, 90]

# List Methods
marks.append(95)         # Adds to end: [85, 92, 78, 90, 88, 95]
marks.extend([60, 70])   # Adds multiple elements
marks.insert(1, 99)      # Inserts 99 at index 1
popped_val = marks.pop() # Removes & returns last element
marks.remove(78)         # Removes first occurrence of 78
marks.sort()             # Sorts in ascending order
marks.reverse()          # Reverses in-place
del marks[0]             # Deletes item at index 0

# Palindrome Checker using List Copy
lst = [1, 2, 3, 2, 1]
lst_copy = lst.copy()
lst_copy.reverse()
if lst == lst_copy:
    print("List is a Palindrome!")
```

---

### 4.2 Tuples (Immutable Ordered Sequences)
📁 **File:** [`tuple.py`](./tuple.py)

Tuples cannot be modified after creation, making them memory-efficient and write-protected (ideal for constants, coordinates, and dictionary keys).

```python
# Creating tuples
point = (10, 20)
single_element = (5,)  # Note the trailing comma!

# Tuple Operations
grades = ("A", "B", "A", "C", "A", "B")
print(grades.count("A"))  # Counts occurrences of "A" -> 3
print(grades.index("B"))  # Returns first index of "B" -> 1
```

---

### 4.3 Dictionaries (Key-Value Mappings)
📁 **File:** [`dictionary.py`](./dictionary.py)

Stores data in associative `key: value` pairs with $O(1)$ average time complexity for lookups.

```python
student = {
    "name": "Raja Gaur",
    "role": "DevOps Engineer",
    "skills": ["Linux", "Docker", "Kubernetes", "Python"],
    "score": 95
}

# Accessing
print(student["name"])            # "Raja Gaur" (KeyError if missing)
print(student.get("city", "N/A")) # Safe access with default fallback

# Modification & Addition
student["score"] = 98             # Update existing key
student["location"] = "India"     # Add new key
student.update({"cloud": "AWS", "iac": "Terraform"}) # Bulk update

# Inspecting keys, values, items
print(list(student.keys()))       # List of all keys
print(list(student.values()))     # List of all values
for key, val in student.items():
    print(f"{key}: {val}")

# Deletion
del student["score"]
removed_val = student.pop("location")
```

---

### 4.4 Sets (Unique Unordered Collections)
📁 **File:** [`set.py`](./set.py)

Sets store unique, hashable elements. They are ideal for deduplication and mathematical set operations (union, intersection, difference).

```python
# Creating sets
numbers = {1, 2, 3, 3, 4, 4, 5}
print(numbers)  # Output: {1, 2, 3, 4, 5} (duplicates stripped)

# Set Operations
set_a = {1, 2, 3, 4}
set_b = {3, 4, 5, 6}

print(set_a.union(set_b))         # {1, 2, 3, 4, 5, 6}
print(set_a.intersection(set_b))  # {3, 4}
print(set_a.difference(set_b))    # {1, 2}

# Methods
nums = set()
nums.add(10)
nums.add(20)
nums.remove(10)  # KeyError if not found
nums.discard(99) # Safe remove (no error if missing)
```

---

## 5. Functions, Arguments, Scope & Recursion

📁 **Files:** [`function_recursion.py`](./function_recursion.py), [`python.py`](./python.py)

### 5.1 Functions & Parameters
A function is a reusable block of code that takes inputs (arguments), performs logic, and returns an output.

```python
def calculate_area(width, height):
    """Calculates rectangular area."""
    return width * height

# Calling
area = calculate_area(5, 10)
print(f"Area: {area}")  # 50
```

---

### 5.2 Positional, Keyword, `*args` & `**kwargs`

Python provides flexible parameter handling:

1. **Default Parameters:**
   ```python
   def greet(name, role="Developer"):
       print(f"Hello {name}, Role: {role}")

   greet("Raja")                  # Uses default: Role: Developer
   greet("Raja", role="Lead SRE") # Overrides default
   ```

2. **Variable Positional Arguments (`*args`):**
   Gathers excess positional arguments into a **tuple**.
   ```python
   def sum_all(*args):
       return sum(args)

   print(sum_all(10, 20, 30))         # 60
   print(sum_all(1, 2, 3, 4, 5, 6))   # 21
   ```

3. **Variable Keyword Arguments (`**kwargs`):**
   Gathers excess keyword arguments into a **dictionary**.
   ```python
   def build_profile(name, **details):
       print(f"Profile: {name}")
       for key, val in details.items():
           print(f"  {key.capitalize()}: {val}")

   build_profile("Raja", role="DevOps", location="India", exp="2 Years")
   ```

4. **Correct Parameter Ordering Rule:**
   $$\text{def func(positional, *args, default=val, **kwargs)}$$

---

### 5.3 Variable Scope (Local, Global & Nonlocal)

```
┌────────────────────────────────────────────────────────┐
│ Global Scope: `global_var = 100`                       │
│   ┌──────────────────────────────────────────────────┐ │
│   │ Enclosing Scope (Outer Function)                 │ │
│   │   ┌────────────────────────────────────────────┐ │ │
│   │   │ Local Scope (Inner Function)               │ │ │
│   │   │   `local_var = 10`                         │ │ │
│   │   └────────────────────────────────────────────┘ │ │
│   └──────────────────────────────────────────────────┘ │
└────────────────────────────────────────────────────────┘
```

* **Local Scope:** Variables created inside a function are accessible only within that function.
* **Global Scope:** Variables defined at the top-level script. To modify a global variable inside a function, use `global`:
  ```python
  counter = 0
  def increment():
      global counter
      counter += 1
  ```
* **Nonlocal Scope:** Modifies variables in the enclosing (outer) function:
  ```python
  def outer():
      count = 0
      def inner():
          nonlocal count
          count += 1
          return count
      return inner

  counter_func = outer()
  print(counter_func())  # 1
  print(counter_func())  # 2
  ```

---

### 5.4 Recursion & The Call Stack
Recursion occurs when a function calls itself to solve smaller sub-problems. Every recursive function **must have a base case** to prevent infinite recursion and a `RecursionError` stack overflow.

```
Execution Stack for factorial(4):
4 * fact(3)
    3 * fact(2)
        2 * fact(1)
            1 (Base Case reached, unwinding stack)
```

```python
# 1. Factorial: n! = n * (n-1)!
def factorial(n):
    if n == 0 or n == 1:  # Base Case
        return 1
    return n * factorial(n - 1)  # Recursive Case

print(factorial(5))  # 120

# 2. Sum of first N natural numbers
def sum_n(n):
    if n == 0:
        return 0
    return n + sum_n(n - 1)

print(sum_n(5))  # 15

# 3. Recursive list traversal
def print_list(lst, idx=0):
    if idx == len(lst):  # Base Case
        return
    print(lst[idx])
    print_list(lst, idx + 1)

print_list(["Docker", "K8s", "Terraform", "Python"])
```

---

## 6. Object-Oriented Programming (OOP)

📁 **File:** [`opps.py`](./opps.py)

OOP models real-world entities as software objects containing **state (attributes)** and **behavior (methods)**.

### 6.1 Classes, Objects & The `__init__` Constructor

* **Class:** Blueprint / template for creating objects.
* **Object:** A concrete instance of a class.
* **`__init__()`:** The constructor method automatically executed whenever a new instance is created.
* **`self`:** Reference to the current instance of the class.

```python
class Student:
    def __init__(self, name, marks):
        self.name = name          # Instance attribute
        self.marks = marks        # Instance attribute

    def get_average(self):
        return sum(self.marks) / len(self.marks)

# Creating instances (objects)
s1 = Student("Raja", [85, 90, 95])
print(f"Student: {s1.name}, Average: {s1.get_average():.2f}")
```

---

### 6.2 Instance vs Class Attributes

* **Class Attribute:** Shared across **all** instances of the class (defined directly inside the class body).
* **Instance Attribute:** Unique to **each specific object** (defined inside `__init__` with `self.attr`).

```python
class Employee:
    company_name = "CloudOps Tech"  # Class attribute (shared)

    def __init__(self, name, salary):
        self.name = name            # Instance attribute (unique)
        self.salary = salary        # Instance attribute (unique)

e1 = Employee("Alice", 80000)
e2 = Employee("Bob", 90000)
print(e1.company_name)  # "CloudOps Tech"
print(e2.company_name)  # "CloudOps Tech"
```

---

### 6.3 Methods & Static Methods

* **Instance Method:** Takes `self` as the first argument, operating on instance data.
* **Static Method (`@staticmethod`):** Does not take `self` or `cls`. Functions as a utility method bundled inside the class.

```python
class MathUtils:
    @staticmethod
    def add(a, b):
        return a + b

print(MathUtils.add(10, 20))  # 30
```

---

### 6.4 Abstraction & Encapsulation

1. **Abstraction:** Hiding complex internal implementation details and exposing only the clean, essential interface to the user.
   ```python
   class Car:
       def __init__(self):
           self.__clutch = False
           self.__accelerator = False

       def start(self):
           # Internal complex sequence hidden from caller
           self.__clutch = True
           self.__accelerator = True
           print("Engine ignited and ready to drive.")

   my_car = Car()
   my_car.start()  # Simple high-level method
   ```

2. **Encapsulation:** Bundling attributes and methods into a single unit, safeguarding internal data from accidental direct modification.
   ```python
   class BankAccount:
       def __init__(self, account_no, initial_balance):
           self.account_no = account_no
           self.__balance = initial_balance  # Encapsulated state

       def deposit(self, amount):
           if amount > 0:
               self.__balance += amount
               print(f"Deposited: ${amount}. New Balance: ${self.__balance}")

       def withdraw(self, amount):
           if 0 < amount <= self.__balance:
               self.__balance -= amount
               print(f"Withdrawn: ${amount}. New Balance: ${self.__balance}")
           else:
               print("Insufficient funds!")

       def get_balance(self):
           return self.__balance

   acc = BankAccount("ACC-9081", 5000)
   acc.deposit(1500)
   acc.withdraw(2000)
   ```

---

## 7. File I/O & OS Module

📁 **File:** [`File_io.py`](./File_io.py)

File I/O allows Python to read, write, update, and delete files on the operating system.

### 7.1 File Modes & Operations

| Mode | Name | Description |
| :---: | :--- | :--- |
| `'r'` | **Read (Default)** | Opens for reading. File must exist (raises `FileNotFoundError` if missing). |
| `'w'` | **Write** | Overwrites file from start. Creates new file if it doesn't exist. |
| `'a'` | **Append** | Appends new data to the end of the file without deleting existing content. |
| `'r+'` | **Read & Write** | Pointer starts at beginning. Does not truncate automatically. |
| `'w+'` | **Write & Read** | Truncates (empties) file and opens for reading and writing. |
| `'x'` | **Exclusive Create** | Creates file, returns error if file already exists. |

---

### 7.2 The `with` Context Manager

> [!TIP]
> **Always use `with open(...) as f:` syntax in production.**  
> The `with` statement guarantees that the file stream is cleanly closed automatically, even if an exception or crash occurs during execution.

```python
# 1. Writing to a file
with open("servers.txt", "w") as f:
    f.write("web-server-01: 192.168.1.10\n")
    f.write("db-server-01: 192.168.1.20\n")

# 2. Reading line-by-line
with open("servers.txt", "r") as f:
    for line in f:
        print(line.strip())

# 3. Deleting a file with os module
import os
if os.path.exists("temp.txt"):
    os.remove("temp.txt")
```

---

### 7.3 File Searching & Word Parsing

```python
# Replacing text in a file
with open("practice.txt", "r") as f:
    content = f.read()

updated_content = content.replace("java", "python")

with open("practice.txt", "w") as f:
    f.write(updated_content)

# Parsing comma-separated numbers and filtering evens
with open("numbers.txt", "r") as f:
    raw_data = f.read()

even_count = sum(1 for x in raw_data.split(",") if int(x.strip()) % 2 == 0)
print(f"Total Even Numbers: {even_count}")
```

---

## 8. Practice Questions & Utility Projects

📁 **Files:** [`questions.py`](./questions.py), [`birthday.py`](./birthday.py), [`birthday1.py`](./birthday1.py)

* **[`questions.py`](./questions.py):** Curated coding problems covering list manipulation, prime number checking, string reversals, and dictionary aggregations.
* **[`birthday.py`](./birthday.py) & [`birthday1.py`](./birthday1.py):** Interactive automation scripts calculating exact age, days remaining until next birthdays, leap year validation, and calendar date parsing using Python's `datetime` module.

---

## 9. Repository File Map

| File | Primary Topic | Core Concepts Demonstrated |
| :--- | :--- | :--- |
| **[`File_io.py`](./File_io.py)** | File I/O & OS | `open()`, `read()`, `write()`, `with` manager, `os.remove()`, text search |
| **[`opps.py`](./opps.py)** | Object-Oriented Programming | Classes, objects, `__init__`, `self`, static methods, abstraction, encapsulation |
| **[`function_recursion.py`](./function_recursion.py)** | Functions & Recursion | Return statements, recursion base cases, factorials, Fibonacci, list traversal |
| **[`dictionary.py`](./dictionary.py)** | Dictionaries | Key-value pairs, nested dicts, `.keys()`, `.values()`, `.items()`, `.update()` |
| **[`list.py`](./list.py)** | Lists | Indexing, slicing, `.append()`, `.extend()`, stack & queue models, palindromes |
| **[`tuple.py`](./tuple.py)** | Tuples | Immutability, `.count()`, `.index()`, memory efficiency |
| **[`set.py`](./set.py)** | Sets | Unique hashing, `.add()`, `.union()`, `.intersection()`, `.difference()` |
| **[`if_elif_else.py`](./if_elif_else.py)** | Conditionals | Boolean logic, `if`, `elif`, `else`, nested conditionals, odd/even check |
| **[`loops_detiels.py`](./loops_detiels.py)** | Loops & Range | `while`, `for`, `range(start, stop, step)`, `break`, `continue`, `pass` |
| **[`string-modify.py`](./string-modify.py)** | String Methods | `.upper()`, `.lower()`, `.strip()`, `.replace()`, `.split()`, f-strings |
| **[`args_kwargs_scope.py`](./args_kwargs_scope.py)** | Advanced Functions & Scope | Positional/Keyword args, `*args`, `**kwargs`, LEGB scope, `global`, `nonlocal` closures |
| **[`questions.py`](./questions.py)** | Logic Practice | Algorithm challenges, array sorting, string manipulation problems |
| **[`birthday.py`](./birthday.py)** | Date Automation | `datetime` manipulation, age calculators, leap year logic |