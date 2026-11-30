# Week 01 Wednesday - Worksheet Solutions
18 Nov 2026

For TAs and for checking your own work **after** you have tried the exercises. There is often more than one correct answer.

---

### Exercise 1: String methods

```python
raw = "  data SCIENCE is fun  "

clean = raw.strip()
title = clean.title()
words = clean.split()
s_count = clean.lower().count("s")
position = clean.find("is")
has_fun = "fun" in clean

print(f"Clean: '{clean}'")
print(f"Title: {title}")
print(f"Words: {words}")
print(f"Number of s: {s_count}")
print(f"'is' starts at: {position}")
print(f"Has fun: {has_fun}")
```

**Common mistakes:**

- Forgetting the `()` after a method: `raw.strip` gives `<built-in method ...>` instead of the string.
- `clean.count("s")` without `.lower()` misses the capital `S` in `SCIENCE` (it gives 1).
- `clean.find("is")` is 13, not 7: the `IS` inside `SCIENCE` is upper case, and there is no `is` in `data`.

---

### Exercise 2: Numbers and f-strings

```python
import math

minutes = 125
hours = minutes // 60
rest = minutes % 60

s1, s2, s3, s4 = 7, 9, 12, 6
average = (s1 + s2 + s3 + s4) / 4

radius = 3
area = math.pi * radius ** 2

age = 17
has_permission = True
can_enter = age >= 18 or has_permission

print(f"{minutes} minutes = {hours} h {rest} min")
print(f"Average: {average:.1f}")
print(f"Area: {area:.2f}")
print(f"Can enter: {can_enter}")
```

`int(19.99)` is **19** (it cuts off the decimals) and `round(19.99)` is **20**.

**Common mistakes:**

- `s1 + s2 + s3 + s4 / 4` (no parentheses) divides only `s4`: gives 29.5.
- `math.pi * radius * 2` is the circumference formula, not `** 2`.
- Forgetting `import math` at the top gives `NameError: name 'math' is not defined`.
- Writing `age >= 18 and has_permission` gives `False`: the rule says **or**.

---

### Exercise 3: Lists

```python
fruits = ["apple", "banana", "orange", "pear", "grape"]

first = fruits[0]
last = fruits[-1]
first_three = fruits[:3]

fruits[1] = "mango"
fruits.append("kiwi")

count = len(fruits)
alphabetical = sorted(fruits)

print(f"Fruits: {fruits}")
print(f"First: {first}, last: {last}")
print(f"First three: {first_three}")
print(f"Count: {count}")
print(f"Alphabetical: {alphabetical}")
```

Output (for this list of fruits):

```
Fruits: ['apple', 'mango', 'orange', 'pear', 'grape', 'kiwi']
First: apple, last: grape
First three: ['apple', 'banana', 'orange']
Count: 6
Alphabetical: ['apple', 'grape', 'kiwi', 'mango', 'orange', 'pear']
```

Note that `first_three` was taken **before** the change in step 4, so it still has `banana`. Also `last` is `grape` because `last` was taken before `append`.

**Then:**

```python
colours = "red,green,blue".split(",")
print(colours[-1])        # blue
```

**Common mistakes:**

- `alphabetical = fruits.sort()` gives `None`: `sort()` changes the list and returns nothing. Use `sorted(fruits)`.
- `fruits[:2]` for the first three (the end index is **not included**).

---

### Exercise 4: Files

```python
# 1. Write
with open("notes.txt", "w") as file:
    file.write("First line\n")
    file.write("Second line\n")
    file.write("Third line\n")

# 2. Append
with open("notes.txt", "a") as file:
    file.write("Fourth line\n")

# 3. Read everything
with open("notes.txt", "r") as file:
    content = file.read()
print(content)

# 4. Read as a list of lines
with open("notes.txt", "r") as file:
    lines = file.readlines()
print(len(lines))
print(len(content[-1].strip()))
```

If you run step 1 again, the file **starts again** with only three lines: `"w"` deletes the old content. Step 2 is what adds the fourth line, so run the whole program from the top.

**Common mistakes:**

- Forgetting `\n`: all the text ends up on one line.
- Mixing up the modes `"w"` and `"a"`.
- `FileNotFoundError` when reading: the file is in a different folder from where VS Code runs the script. Open the course folder with **File → Open Folder**.

---

### Exercise 5: A mini data task

```python
with open("weather.txt", "r") as file:
    file_content = file.read()

comment_count = file_content.count("#")

with open("weather.txt", "r") as file:
    list_of_lines = file.readlines()

total_lines = len(list_of_lines)
data_rows = total_lines - comment_count - 1      # minus the header line

column_count = len(list_of_lines[2].split(","))

last_line = list_of_lines[-1].strip()
last_temp = float(last_line.split(",")[1])
last_temp_f = last_temp * 9 / 5 + 32

print(f"Comment lines: {comment_count}")
print(f"Total lines: {total_lines}")
print(f"Data rows: {data_rows}")
print(f"Columns: {column_count}")
print(f"Last temperature: {last_temp} C = {last_temp_f:.1f} F")
```

Output:

```
Comment lines: 2
Total lines: 8
Data rows: 5
Columns: 3
Last temperature: 5.5 C = 41.9 F
```

**Notes for TAs:**

- `count("#")` works here because `#` only appears at the start of the two comment lines. In real data a `#` could appear elsewhere; mention that to strong students.
- `float("5.5")` works with or without `strip()`, but `last_line.split(",")[2]` would carry `\n` into a string. Good moment to show `strip()`.
- `list_of_lines[2]` is the header line. A student who reads `list_of_lines[0]` counts the columns of a comment line (1 column).
- Remind students: everything from `split()` is a **string**. `float(...)` is needed before doing arithmetic.

---

### Exercise 6 (optional): Clean the file

```python
with open("weather_clean.txt", "w") as file:
    file.writelines(list_of_lines[3:])

with open("weather_clean.txt", "r") as file:
    clean_lines = file.readlines()

print(len(clean_lines))      # 5
```

`writelines` does **not** add newlines, but the lines from `readlines()` already end with `\n`, so nothing is missing.

---

### Challenge (optional)

```python
# 1. Data cleaning
print("  JOHN doe  ".strip().title())              # John Doe

# 2. Domain
email = "student@university.edu"
print(email.split("@")[1])                          # university.edu

# 3. Decoder
encoded = "!dlroW ,olleH"
print(encoded[::-1])                                # Hello, World!

# 4. Dates
date = "2026-11-03"
year, month, day = date[:4], date[5:7], date[8:]    # slicing
print(year, month, day)                             # 2026 11 03
year, month, day = date.split("-")                  # split
print(year, month, day)                             # 2026 11 03
```

---

### Questions for Reflection (discussion points)

1. `read()` gives one string; `readlines()` gives a list of lines. Use `read()` for counting characters or searching the whole text, and `readlines()` when you want to work line by line.
2. `with` closes the file automatically, even if an error happens in the middle.
3. `"w"` **deletes** the old content. Use `"a"` to add to the end.
4. `split()` always returns strings. `int(month)` converts `"11"` to `11`.
5. `=` assigns a value; `==` compares two values and gives `True` or `False`.
6. `sorted(my_list)` returns a **new** sorted list. `my_list.sort()` changes the list itself and returns `None`.
