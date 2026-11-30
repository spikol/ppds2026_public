# Week 02 Monday - Worksheet Solutions: The Zodiac Wheel

23 Nov 2026

For TAs and for checking your own work **after** you have tried the exercises. All code and outputs below were run in Python.

![Chinese zodiac wheel](../../../images/chinese-zodiac.png)

---

### Exercise 0: Read the wheel

2. The Rat years are **12 years apart**. The whole wheel repeats every 12 years.
3. The table:

| Year | `year - 1996` | `(year - 1996) % 12` | Animal at that index | Wheel says |
| ---- | ---- | ---- | ---- | ---- |
| 1996 | 0 | 0 | Rat | Rat |
| 2000 | 4 | 4 | Dragon | Dragon |
| 2026 | 30 | 6 | Horse | Horse |
| 1994 | -2 | 10 | Dog | Dog |

4. `-2 % 12` is `10`. In Python, `%` with a positive number on the right always gives a result from 0 to 11. So years **before** 1996 work too: count 2 steps back from Rat and you land on Dog.

**TA tip:** draw the wheel as a clock with 12 positions. `%` is "how far round the clock am I?". Students who see this rarely get the formula wrong later.

---

### Exercise 1: The zodiac function

```python
def get_zodiac(year):
    """Return the Chinese zodiac animal for a year."""
    zodiacs = ["Rat", "Ox", "Tiger", "Rabbit", "Dragon", "Snake",
               "Horse", "Goat", "Monkey", "Rooster", "Dog", "Pig"]
    index = (year - 1996) % 12
    return zodiacs[index]


print(get_zodiac(1996))    # Rat
print(get_zodiac(1994))    # Dog
print(get_zodiac(2000))    # Dragon
print(get_zodiac(2026))    # Horse
print(get_zodiac(1985))    # Ox    (inner ring)
print(get_zodiac(2019))    # Pig   (outer ring)
```

**Common mistakes:**

- `print(zodiacs[index])` instead of `return`: every later exercise then gets `None` (Exercise 2a shows why).
- Missing colon after `def get_zodiac(year)`, or the body not indented.
- `year % 12` without subtracting 1996: the index is then counted from year 0, which is not a Rat year, so the animal is wrong.
- Using `% 13` or `% 11`: "12 animals" means `% 12`.

---

### Exercise 2: `print` vs `return`, and a default argument

**a)** Output:

```
Dog
The animal is None
```

`print_zodiac()` **prints** `Dog` while it runs, but it has no `return`, so it gives back `None`. `animal` is `None`. This is exactly what happens in a hand-in when a function prints instead of returns: CodeGrade gets `None`.

**b)**

```python
def zodiac_sentence(year, name="Someone"):
    """Return a sentence about the zodiac animal of a birth year."""
    return name + " born in " + str(year) + " is a " + get_zodiac(year) + "."


print(zodiac_sentence(2000))            # Someone born in 2000 is a Dragon.
print(zodiac_sentence(1994, "Maja"))    # Maja born in 1994 is a Dog.
```

An f-string is fine too: `return f"{name} born in {year} is a {get_zodiac(year)}."`

**Common mistakes:**

- `"born in " + year`: `TypeError: can only concatenate str (not "int") to str`. Use `str(year)`.
- Copying the zodiac list into `zodiac_sentence()` instead of **calling** `get_zodiac()`. It works, but the point is that functions can use other functions.

---

### Exercise 3: Draw the wheel with `for` and `range()`

**a)**

```python
for year in range(2017, 2029):
    print(year, get_zodiac(year))
```

```
2017 Rooster
2018 Dog
2019 Pig
2020 Rat
2021 Ox
2022 Tiger
2023 Rabbit
2024 Dragon
2025 Snake
2026 Horse
2027 Goat
2028 Monkey
```

The end is **2029** because `range()` stops **before** the end value.

**b)**

```python
for year in range(1984, 2021, 12):
    print(year)
```

```
1984
1996
2008
2020
```

Any end from 2021 to 2032 works. `range(1984, 2020, 12)` misses 2020.

**c)**

```python
def same_sign_years(year, count=4):
    """Return a list of count years with the same zodiac animal, 12 years apart."""
    years = []
    for i in range(count):
        years.append(year + 12 * i)
    return years


print(same_sign_years(1994))       # [1994, 2006, 2018, 2030]
print(same_sign_years(1990, 3))    # [1990, 2002, 2014]
```

Yes: 1994, 2006 and 2018 are on the **Dog** spoke. 2030 is off the wheel, but `get_zodiac(2030)` also gives `Dog`.

A shorter version without `append()`: `return list(range(year, year + 12 * count, 12))`.

---

### Exercise 4: A whole team: lists and counting

```python
def zodiac_list(years):
    """Return a list with the zodiac animal of each year."""
    signs = []
    for year in years:
        signs.append(get_zodiac(year))
    return signs


team = [1994, 2006, 2000, 1982, 2018, 1999, 2012]

signs = zodiac_list(team)
print(signs)
print(signs.count("Dog"))

total = 0
count = 0
for year in team:
    total += 2026 - year
    count += 1

print(total, count, total / count)
```

```
['Dog', 'Dog', 'Dragon', 'Dog', 'Dog', 'Rabbit', 'Dragon']
4
171 7 24.428571428571427
```

**Common mistakes:**

- `signs = []` **inside** the loop: the list is emptied every time and only the last animal is left.
- `return signs` indented **inside** the loop: the function stops after the first year and returns a list with one animal.
- `total = 0` inside the loop: same problem as above. This is the counting pattern students need in Hand-in 2 (rounds won).

---

### Exercise 5: Read the years from a file

```python
with open("class_years.txt", "w") as file:
    file.write("2003\n2005\n2004\n1998\n2006\n2004\n")

years = []
with open("class_years.txt", "r") as file:
    for line in file:
        year = int(line.strip())
        years.append(year)
        print(str(year) + ": " + get_zodiac(year))

print(zodiac_list(years).count("Monkey"))
```

```
2003: Goat
2005: Rooster
2004: Monkey
1998: Tiger
2006: Dog
2004: Monkey
2
```

**Common mistakes:**

- Forgetting `int()`: `TypeError: unsupported operand type(s) for -: 'str' and 'int'` inside `get_zodiac()`. The error is in the function, but the bug is in the loop: a good moment to show that the traceback lists **both** lines.
- `FileNotFoundError`: the program runs in another folder than the file. Open the course folder in VS Code, not a single file.

---

### Exercise 6: Debug the zodiac program

The bugs show up in this order when students fix one at a time (all messages checked in Python):

| # | Error type | Line | Fix |
| ---- | ---- | ---- | ---- |
| 1 | `SyntaxError: expected ':'` | 1 | `def get_zodiac(year):` |
| 2 | `TypeError: unsupported operand type(s) for -: 'str' and 'int'` | 5 (`year - 1996`) | The years are strings: call `get_zodiac(int(year))` in the loop (or make the list numbers and use `str(year)` in the print) |
| 3 | `NameError: name 'zodiac' is not defined. Did you mean: 'zodiacs'?` | 6 | `return zodiacs[index]` |
| 4 | **No error**: prints `Born in 1994: Pig` and `Born in 2026: Dragon`, but the wheel says Dog and Horse | 5 | `% 12`, not `% 13` |
| 5 | `IndexError: list index out of range` (for 2008) | 6 | Same fix as 4: with `% 13`, `(2008 - 1996) % 13` is 12, and the list has indexes 0-11 |

Bugs 4 and 5 have **one** cause. After fix 3, the output is:

```
Born in 1994: Pig
Born in 2000: Dragon
Born in 2026: Dragon
Traceback (most recent call last):
  ...
IndexError: list index out of range
```

`print(index)` inside the function shows `11, 4, 4, 12`. 2000 is right only by luck. **This is the key lesson:** a program that runs is not a program that is right. Test against data you know (the wheel).

**Fixed program:**

```python
def get_zodiac(year):
    """Return the Chinese zodiac animal for a year."""
    zodiacs = ["Rat", "Ox", "Tiger", "Rabbit", "Dragon", "Snake",
               "Horse", "Goat", "Monkey", "Rooster", "Dog", "Pig"]
    index = (year - 1996) % 12
    return zodiacs[index]


years = ["1994", "2000", "2026", "2008"]
for year in years:
    print("Born in " + year + ": " + get_zodiac(int(year)))
```

```
Born in 1994: Dog
Born in 2000: Dragon
Born in 2026: Horse
Born in 2008: Rat
```

---

### Challenge

**1. One full turn**

```python
def zodiac_wheel(start_year):
    """Return 12 lines 'year: animal', one full turn of the wheel."""
    lines = []
    for year in range(start_year, start_year + 12):
        lines.append(str(year) + ": " + get_zodiac(year))
    return lines


for line in zodiac_wheel(1984):
    print(line)
```

```
1984: Rat
1985: Ox
1986: Tiger
1987: Rabbit
1988: Dragon
1989: Snake
1990: Horse
1991: Goat
1992: Monkey
1993: Rooster
1994: Dog
1995: Pig
```

This matches the inner ring of the wheel.

**2. When is my year back?**

```python
def years_until_return(birth_year, now=2026):
    """Return how many years until the birth sign comes round again."""
    return 12 - (now - birth_year) % 12


print(years_until_return(1994), years_until_return(2005), years_until_return(2014))
```

```
4 3 12
```

2014 is a Horse year, and so is 2026. So it gives `12`: the **next** Horse year after this one is 2038. If a student wants `0` for "it's this year", they need `if`, which comes on Wednesday.

**3. Chinese new year**

`get_zodiac()` would need the **date** (month and day), not only the year, and the date of the new year in that year (it moves). With `if` (Wednesday) you could write: *if the birthday is before the new year, use `year - 1`*. Students don't code this today; it's a lead-in to conditionals.

---

### Questions for Reflection

1. `print` shows a value on the screen; `return` gives it back to the caller so it can be stored or used. `print_zodiac()` gave back `None`.
2. `range()` stops **before** the end value, so the end must be one more than the last year you want.
3. `%` gives the remainder, which always stays between 0 and 11 for `% 12`. When you go past Pig, you come back to Rat, like a clock.
4. Usually bug 4: there is no error message, so you only find it by checking the answers against the wheel.
