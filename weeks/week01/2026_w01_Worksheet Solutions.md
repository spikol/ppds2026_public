# Week 01 Monday - Worksheet Solutions
16 Nov 2026

For TAs and for checking your own work **after** you have tried the exercises. There is often more than one correct answer.

---

### Exercise 1: Variables and print

```python
# variables
my_name = "Alex"
my_course = "Python Programming for Data Science"
week = 1

# print the sentence
print("Hi, I'm " + my_name + ". This is week " + str(week) + " of " + my_course + ".")

# change the week and print again
week = 2
print("Hi, I'm " + my_name + ". This is week " + str(week) + " of " + my_course + ".")
```

Output:

```
Hi, I'm Alex. This is week 1 of Python Programming for Data Science.
Hi, I'm Alex. This is week 2 of Python Programming for Data Science.
```

**Point 3:** only the value of `week` changed; the other variables and the code are the same. A variable can be updated.
**Common mistake:** forgetting `str(week)` gives `TypeError: can only concatenate str (not "int") to str`.

---

### Exercise 2: Find the bug

| | Error type | Cause | Fix |
| --- | --- | --- | --- |
| a | `NameError` | `pring` is not a function. Python even suggests `print` | `print("Hello")` |
| b | `SyntaxError` | `unterminated string literal`: the closing quote is missing | `print("Hello, world")` |
| c | `SyntaxError` | `invalid decimal literal`: a variable name cannot start with a digit | rename it, e.g. `first_place = "Alex"` and `print(first_place)` |
| d | `TypeError` | `can only concatenate str (not "int") to str`: mixing text and a number | `print("I am " + str(age) + " years old")` |
| e | `NameError` | `Greeting` is not defined: Python is **case sensitive**, the variable is `greeting` | `print(greeting)` |

---

### Exercise 3: Ask the user

```python
name = input("What is your name? ")
birth_year = int(input("What year were you born? "))

age = 2026 - birth_year

print("Hello, " + name + "!")
print("In 2026 you turn " + str(age) + ".")
```

**Common mistakes:**

- Not wrapping `input()` in `int()`: `2026 - "2005"` gives a `TypeError`.
- Forgetting `str(age)` when printing.
- Calling `input()` once and expecting it to ask two questions.

An equivalent version converts in a separate step: `birth_year = input(...)` then `age = 2026 - int(birth_year)`.

---

### Exercise 4: Extract substrings

```python
the_word = "PythonProgramming"

# 1. The first character
print(the_word[0])        # P

# 2. The last character
print(the_word[-1])       # g

# 3. Extract "Python"
print(the_word[:6])       # Python   ([0:6] also works)

# 4. Extract "Programming"
print(the_word[6:])       # Programming

# 5. Every second character
print(the_word[::2])      # PtoPormig

# 6. Reverse the string
print(the_word[::-1])     # gnimmargorPnohtyP

# 7. Number of characters
print(len(the_word))      # 17
```

**Common mistake:** `[:5]` gives `Pytho`. The end index is the one *after* the last character you want.

---

### Exercise 5: Decoder

**Message 1**

```python
# Given reversed string
reversed_string = "do4gtac3edoc"

# Step 1: Reverse the string
decoded_string = reversed_string[::-1]

# Step 2: Slice the decoded string to get the word "code"
word = decoded_string[:4]

# Step 3: Print the results
print("Reversed string:", reversed_string)
print("Decoded string:", decoded_string)
print("Extracted word:", word)
```

Output:

```
Reversed string: do4gtac3edoc
Decoded string: code3catg4od
Extracted word: code
```

**Message 2**

```python
secret = "n*u*f* *s*i* *g*n*i*c*i*l*s"
print(secret[::-2])
```

Output:

```
slicing is fun
```

A negative step walks backwards from the last character, taking every second one, so it both reverses the string and skips the `*` characters. (A student who does it in two steps, `secret[::-1][::2]`, is also correct.)

---

### Exercise 6 (optional): Word explorer

```python
word = input("Type a word: ")

print("Word:", word)
print("Length:", len(word))
print("First letter:", word[0])
print("Last letter:", word[-1])
print("Reversed:", word[::-1])
print("Three times:", word + "-" + word + "-" + word)
```

For "Three times", `(word + "-") * 2 + word` also works. Note that `word * 3` gives `pythonpythonpython` without the `-`.

---

### Challenge (optional)

**1. Initials**

```python
firstname = "Maja"
lastname = "Hansen"
print(firstname[0] + lastname[0])      # MH
```

Making them capitals for any input needs `.upper()`, which comes on Wednesday: `(firstname[0] + lastname[0]).upper()`.

**2. Palindrome**

```python
word = input("Type a word: ")
print(word == word[::-1])
```

`word[::-1]` is the word reversed, and `==` asks "are these two values equal?". It prints `True` for `level` and `False` for `python`. The answer is `True` or `False`, a **boolean**, which we meet properly on Wednesday.

---

### Questions for Reflection (discussion points)

1. `[::-1]` means "the whole string, one character at a time, going backwards".
2. The end index is **not included**, so `[0:6]` stops after index 5.
3. `"5"` is a string and `5` is an integer. It mattered with `+` (Exercise 1 and 2d) and with `input()`, which always returns a string (Exercise 3).
4. Most likely `SyntaxError` (typos, missing quotes) or `NameError` (typos in names, wrong capital letters) or `TypeError` (mixing string and number).
5. Open question: for example cleaning IDs, extracting a year from a date string, or reversing text.
