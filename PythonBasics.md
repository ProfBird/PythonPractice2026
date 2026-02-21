# Python 3 Fundamentals — Practice Problems

A collection of examples and challenges covering core Python 3 concepts. Work through each section, study the example, then attempt the challenge on your own.

---

## 1. Variables & Data Types

### Example

```python
# Variables can hold different data types
name = "Alice"          # str
age = 30                # int
height = 5.6            # float
is_student = True       # bool

print(type(name))       # <class 'str'>
print(type(age))        # <class 'int'>
print(type(height))     # <class 'float'>
print(type(is_student)) # <class 'bool'>

# Type conversion
age_str = str(age)          # "30"
height_int = int(height)    # 5
numeric = float("3.14")     # 3.14
```

### Challenge

Write a program that:
1. Asks the user for their name, birth year, and favorite decimal number (use `input()`).
2. Calculates their approximate age (current year minus birth year).
3. Prints a sentence like: `"Hi Alice, you are about 25 years old and half your favorite number is 1.57."`
4. Print the data type of each variable you created.

---

## 2. Strings & String Methods

### Example

```python
greeting = "Hello, World!"

# Common string operations
print(greeting.lower())         # "hello, world!"
print(greeting.upper())         # "HELLO, WORLD!"
print(greeting.replace("World", "Python"))  # "Hello, Python!"
print(greeting.split(", "))     # ["Hello", "World!"]
print(len(greeting))            # 13

# f-strings (formatted string literals)
item = "coffee"
price = 4.99
print(f"One {item} costs ${price:.2f}.")  # "One coffee costs $4.99."

# Slicing
text = "Python"
print(text[0:3])   # "Pyt"
print(text[::-1])   # "nohtyP"  (reversed)
```

### Challenge

Write a function `analyze_string(s)` that takes a string and prints:
1. The string in title case.
2. The number of vowels in the string.
3. The string reversed.
4. Whether the string is a palindrome (reads the same forwards and backwards, ignoring case and spaces).

```
>>> analyze_string("racecar")
Title Case : Racecar
Vowels     : 3
Reversed   : racecar
Palindrome : True
```

---

## 3. Conditionals (if / elif / else)

### Example

```python
temperature = 72

if temperature > 85:
    print("It's hot outside!")
elif temperature > 60:
    print("Nice weather.")
else:
    print("It's a bit chilly.")

# Ternary (inline) conditional
status = "even" if temperature % 2 == 0 else "odd"
print(f"{temperature} is {status}.")  # "72 is even."
```

### Challenge

Write a function `grade_calculator(score)` that:
1. Accepts a numeric score (0–100).
2. Returns a letter grade using this scale:
   - **A**: 90–100
   - **B**: 80–89
   - **C**: 70–79
   - **D**: 60–69
   - **F**: below 60
3. If the score is outside 0–100, return `"Invalid score"`.

```
>>> grade_calculator(88)
'B'
>>> grade_calculator(105)
'Invalid score'
```

---

## 4. Loops (for & while)

### Example

```python
# for loop with range
for i in range(5):
    print(i, end=" ")  # 0 1 2 3 4
print()

# for loop over a collection
fruits = ["apple", "banana", "cherry"]
for fruit in fruits:
    print(fruit)

# while loop
count = 0
while count < 3:
    print(f"Count is {count}")
    count += 1

# Loop with enumerate
for index, fruit in enumerate(fruits):
    print(f"{index}: {fruit}")

# break and continue
for num in range(10):
    if num == 3:
        continue  # skip 3
    if num == 7:
        break     # stop at 7
    print(num, end=" ")  # 0 1 2 4 5 6
```

### Challenge

Write a program that:
1. Prints all **FizzBuzz** numbers from 1 to 50:
   - Print `"Fizz"` for multiples of 3.
   - Print `"Buzz"` for multiples of 5.
   - Print `"FizzBuzz"` for multiples of both 3 and 5.
   - Otherwise print the number itself.
2. After the loop, print how many times each label (`Fizz`, `Buzz`, `FizzBuzz`, and plain numbers) appeared.

---

## 5. Functions

### Example

```python
# Basic function with a default parameter
def greet(name, greeting="Hello"):
    return f"{greeting}, {name}!"

print(greet("Alice"))              # "Hello, Alice!"
print(greet("Bob", "Good morning")) # "Good morning, Bob!"

# Function with *args and **kwargs
def summarize(*args, **kwargs):
    print(f"Positional args: {args}")
    print(f"Keyword args: {kwargs}")

summarize(1, 2, 3, language="Python", version=3)

# Returning multiple values
def min_max(numbers):
    return min(numbers), max(numbers)

lo, hi = min_max([4, 1, 9, 2])
print(lo, hi)  # 1 9
```

### Challenge

Write the following functions:

1. **`power(base, exp)`** — Returns `base` raised to `exp` *without* using the `**` operator or `pow()`. Use a loop.
2. **`is_prime(n)`** — Returns `True` if `n` is a prime number, `False` otherwise.
3. **`first_n_primes(n)`** — Uses `is_prime()` to return a list of the first `n` prime numbers.

```
>>> power(2, 10)
1024
>>> is_prime(17)
True
>>> first_n_primes(5)
[2, 3, 5, 7, 11]
```

---

## 6. Lists (Arrays)

### Example

```python
# Creating and modifying lists
numbers = [10, 20, 30, 40, 50]

numbers.append(60)            # [10, 20, 30, 40, 50, 60]
numbers.insert(0, 5)          # [5, 10, 20, 30, 40, 50, 60]
numbers.remove(30)            # [5, 10, 20, 40, 50, 60]
popped = numbers.pop()        # popped = 60, list = [5, 10, 20, 40, 50]

# Slicing
print(numbers[1:4])           # [10, 20, 40]

# List comprehension
squares = [x ** 2 for x in range(1, 6)]
print(squares)                # [1, 4, 9, 16, 25]

# Sorting
unsorted = [3, 1, 4, 1, 5]
print(sorted(unsorted))                # [1, 1, 3, 4, 5]
print(sorted(unsorted, reverse=True))  # [5, 4, 3, 1, 1]
```

### Challenge

Write a function `list_stats(nums)` that accepts a list of numbers and returns a dictionary with the following keys:

| Key | Value |
|---|---|
| `"mean"` | Average of the numbers |
| `"median"` | Middle value (or avg of two middle values) |
| `"mode"` | Most frequently occurring value |
| `"range"` | Difference between max and min |

Do **not** import any statistics libraries — implement each calculation yourself.

```
>>> list_stats([4, 1, 2, 2, 3, 5])
{'mean': 2.8333, 'median': 2.5, 'mode': 2, 'range': 4}
```

---

## 7. Tuples & Sets

### Example

```python
# Tuples — immutable sequences
coordinates = (10, 20)
x, y = coordinates          # unpacking
print(x, y)                 # 10 20

# Tuples as dictionary keys (lists can't be used as keys)
locations = {(0, 0): "origin", (1, 2): "point A"}

# Sets — unordered, unique elements
a = {1, 2, 3, 4}
b = {3, 4, 5, 6}

print(a & b)   # intersection: {3, 4}
print(a | b)   # union: {1, 2, 3, 4, 5, 6}
print(a - b)   # difference: {1, 2}
print(a ^ b)   # symmetric difference: {1, 2, 5, 6}
```

### Challenge

Write a function `common_elements(list1, list2)` that:
1. Returns a **sorted list** of elements that appear in both lists.
2. Returns only **unique** common elements (no duplicates).
3. Also returns a tuple containing the count of unique elements in each original list.

```
>>> common_elements([1, 2, 2, 3, 4], [2, 3, 3, 5])
([2, 3], (4, 3))
```

---

## 8. Dictionaries

### Example

```python
# Creating and accessing dictionaries
student = {
    "name": "Alice",
    "age": 22,
    "courses": ["Math", "CS101"]
}

print(student["name"])            # "Alice"
print(student.get("gpa", "N/A")) # "N/A" (default if key missing)

# Adding / updating
student["gpa"] = 3.8
student["age"] = 23

# Iterating
for key, value in student.items():
    print(f"{key}: {value}")

# Dictionary comprehension
word = "mississippi"
freq = {ch: word.count(ch) for ch in set(word)}
print(freq)  # {'m': 1, 'i': 4, 's': 4, 'p': 2}
```

### Challenge

Write a function `word_frequency(text)` that:
1. Takes a string of text.
2. Returns a dictionary where each key is a **lowercase** word (strip punctuation) and the value is the number of times it appears.
3. Also print the **top 3** most common words.

```
>>> word_frequency("To be or not to be, that is the question.")
{'to': 2, 'be': 2, 'or': 1, 'not': 1, 'that': 1, 'is': 1, 'the': 1, 'question': 1}
Top 3: [('to', 2), ('be', 2), ('or', 1)]
```

---

## 9. File I/O

### Example

```python
# Writing to a file
with open("output.txt", "w") as f:
    f.write("Line 1\n")
    f.write("Line 2\n")

# Reading from a file
with open("output.txt", "r") as f:
    contents = f.read()
    print(contents)

# Reading line by line
with open("output.txt", "r") as f:
    for line in f:
        print(line.strip())

# Appending to a file
with open("output.txt", "a") as f:
    f.write("Line 3\n")
```

### Challenge

Write a program that:
1. Creates a file called `students.txt` with at least 5 lines, each in the format: `Name,Age,Grade` (e.g., `Alice,20,A`).
2. Reads the file and stores each student as a dictionary in a list.
3. Prints all students sorted by name.
4. Writes a new file `honor_roll.txt` containing only students with a grade of `A` or `B`.

---

## 10. List Comprehensions & Generators

### Example

```python
# List comprehension with condition
evens = [x for x in range(20) if x % 2 == 0]
print(evens)  # [0, 2, 4, 6, 8, 10, 12, 14, 16, 18]

# Nested list comprehension (flatten a 2D list)
matrix = [[1, 2], [3, 4], [5, 6]]
flat = [num for row in matrix for num in row]
print(flat)  # [1, 2, 3, 4, 5, 6]

# Generator expression (lazy evaluation, memory-efficient)
squares_gen = (x ** 2 for x in range(1_000_000))
print(next(squares_gen))  # 0
print(next(squares_gen))  # 1

# Generator function
def countdown(n):
    while n > 0:
        yield n
        n -= 1

for num in countdown(5):
    print(num, end=" ")  # 5 4 3 2 1
```

### Challenge

Using **only** comprehensions or generators (no explicit for-loop bodies):

1. Generate a list of all **Pythagorean triples** `(a, b, c)` where `a, b, c <= 30` and `a < b < c`.
2. Create a generator that yields the **Fibonacci sequence** indefinitely. Then use it to print the first 20 Fibonacci numbers.

```
>>> pythagorean_triples(30)
[(3, 4, 5), (5, 12, 13), (6, 8, 10), ...]
```

---

## 11. Error Handling (try / except)

### Example

```python
def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        return "Cannot divide by zero."
    except TypeError:
        return "Invalid types — numbers required."
    else:
        return result
    finally:
        print("Division attempted.")

print(safe_divide(10, 3))   # 3.333...
print(safe_divide(10, 0))   # "Cannot divide by zero."
print(safe_divide("a", 2))  # "Invalid types — numbers required."
```

### Challenge

Write a function `safe_int_input(prompt)` that:
1. Repeatedly asks the user for input until they provide a valid integer.
2. Returns the integer value.

Then write a small **number guessing game** that:
- Picks a random number between 1 and 100.
- Gives the user unlimited guesses, telling them "Too high" or "Too low".
- Uses `safe_int_input()` so the game never crashes on bad input.
- When they guess correctly, print how many attempts it took.

---

## 12. Classes & Object-Oriented Programming

### Example

```python
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            return f"Deposited ${amount:.2f}. New balance: ${self.balance:.2f}"
        return "Deposit amount must be positive."

    def withdraw(self, amount):
        if amount > self.balance:
            return "Insufficient funds."
        self.balance -= amount
        return f"Withdrew ${amount:.2f}. New balance: ${self.balance:.2f}"

    def __str__(self):
        return f"BankAccount(owner={self.owner}, balance=${self.balance:.2f})"

acct = BankAccount("Alice", 100)
print(acct.deposit(50))   # Deposited $50.00. New balance: $150.00
print(acct.withdraw(30))  # Withdrew $30.00. New balance: $120.00
print(acct)               # BankAccount(owner=Alice, balance=$120.00)
```

### Challenge

Create a **`TaskManager`** class that:
1. Stores a list of tasks, where each task is a dictionary with keys: `"title"`, `"priority"` (1–5), and `"done"` (bool).
2. Has methods:
   - `add_task(title, priority)` — adds a new task (not done by default).
   - `complete_task(title)` — marks a task as done.
   - `get_pending()` — returns all incomplete tasks sorted by priority (highest first).
   - `__str__()` — returns a formatted string listing all tasks with their status.

```
>>> tm = TaskManager()
>>> tm.add_task("Write report", 3)
>>> tm.add_task("Fix bug", 5)
>>> tm.add_task("Read docs", 1)
>>> tm.complete_task("Fix bug")
>>> print(tm.get_pending())
[{'title': 'Write report', 'priority': 3, 'done': False},
 {'title': 'Read docs', 'priority': 1, 'done': False}]
```

---

## 13. Lambda, Map, Filter & Reduce

### Example

```python
from functools import reduce

# Lambda — small anonymous function
square = lambda x: x ** 2
print(square(5))  # 25

# map — apply a function to every element
nums = [1, 2, 3, 4, 5]
doubled = list(map(lambda x: x * 2, nums))
print(doubled)  # [2, 4, 6, 8, 10]

# filter — keep elements that satisfy a condition
evens = list(filter(lambda x: x % 2 == 0, nums))
print(evens)  # [2, 4]

# reduce — accumulate a single result
total = reduce(lambda acc, x: acc + x, nums)
print(total)  # 15
```

### Challenge

Given a list of dictionaries representing products:

```python
products = [
    {"name": "Laptop", "price": 999.99, "in_stock": True},
    {"name": "Mouse", "price": 29.99, "in_stock": True},
    {"name": "Monitor", "price": 399.99, "in_stock": False},
    {"name": "Keyboard", "price": 59.99, "in_stock": True},
    {"name": "Webcam", "price": 79.99, "in_stock": False},
]
```

Using **only** `lambda`, `map`, `filter`, and/or `reduce`:
1. Get a list of names of products that are **in stock**.
2. Calculate the **total price** of all in-stock products.
3. Apply a **10% discount** to every product and return the updated list.

---

## Bonus: Putting It All Together

### Final Challenge

Build a **Contact Book** command-line application that combines everything you've learned:

1. Store contacts in a **dictionary** (name → {phone, email, group}).
2. Support these commands via a **loop**:
   - `add` — Add a new contact.
   - `search` — Search contacts by name (partial match).
   - `list` — List all contacts, sorted alphabetically.
   - `delete` — Remove a contact by name.
   - `export` — Write all contacts to a CSV **file**.
   - `import` — Read contacts from a CSV file.
   - `quit` — Exit the program.
3. Use **functions** for each command.
4. Use **try/except** to handle errors gracefully (missing files, bad input, etc.).
5. Wrap the application in a **class** called `ContactBook`.

This project will exercise: variables, strings, conditionals, loops, functions, lists, dictionaries, file I/O, error handling, and classes.

---

*Happy coding! Work through these problems in order, and refer back to the examples whenever you get stuck.*
