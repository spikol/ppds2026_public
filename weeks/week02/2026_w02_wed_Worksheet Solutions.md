# Week 02 Wednesday - Worksheet Solutions
25 Nov 2026

For TAs and for checking your own work **after** you have tried the exercises.

**Core:** Exercises 1, 2, 4 and 5. **If time:** Exercise 3 and the Challenge.

---

### Exercise 1: Age groups

```python
def age_group(age):
    """Return the age group for an age in years."""
    if age < 13:
        return "Child"
    elif age < 20:
        return "Teenager"
    elif age < 60:
        return "Adult"
    else:
        return "Senior"


for a in [0, 12, 13, 19, 20, 59, 60, 100]:
    print(a, age_group(a))
```

**Predict:** the buggy version prints `Teenager` **and** `Adult`. Every `if` is a separate test, and 15 is below 20 *and* below 60, so both run. With `elif`, only the first true branch runs.

**Common mistakes:**

- `elif age <= 19` is correct; `elif age < 19` makes 19 an adult.
- `print` instead of `return` in the function: the test loop then shows `None`.
- Testing `age < 60` before `age < 13`: every child and teenager becomes `"Adult"`, because the first true branch wins.

---

### Exercise 2: Loop and compare

```python
def biggest(numbers):
    """Return the largest number in a non-empty list (do not use max())."""
    best = numbers[0]
    for n in numbers:
        if n > best:
            best = n
    return best


def count_even(numbers):
    """Return how many numbers in the list are even."""
    count = 0
    for n in numbers:
        if n % 2 == 0:
            count += 1
    return count


def winner(mine, theirs):
    """Compare two lists of three numbers round by round.
    Return "me", "them" or "tie" depending on who wins the most rounds."""
    my_wins = 0
    their_wins = 0
    for i in range(3):
        if mine[i] > theirs[i]:
            my_wins += 1
        elif mine[i] < theirs[i]:
            their_wins += 1
    if my_wins > their_wins:
        return "me"
    elif my_wins < their_wins:
        return "them"
    else:
        return "tie"


print(biggest([3, 17, 8, 12]))           # 17
print(count_even([1, 2, 3, 4, 6]))       # 3
print(winner([5, 3, 9], [4, 6, 8]))      # me
print(winner([1, 1, 1], [2, 2, 2]))      # them
print(winner([5, 1, 1], [1, 5, 1]))      # tie
```

**Notes for TAs:** `winner` is the same logic as Hand-in 2, Step B. Students who finish it quickly can move straight on to that step. A starting value of `0` in `biggest` breaks lists of negative numbers; starting with `numbers[0]` does not.

---

### Exercise 3: Random and `while` (if you have time)

```python
import random


def count_heads(flips):
    """Flip a coin `flips` times and return how many were Heads."""
    heads = 0
    for i in range(flips):
        if random.choice(["Heads", "Tails"]) == "Heads":
            heads += 1
    return heads


def rolls_until_six():
    """Roll a die until it shows 6. Return the number of rolls."""
    rolls = 0
    roll = 0
    while roll != 6:
        roll = random.randint(1, 6)
        rolls += 1
    return rolls


print(count_heads(100))
print(rolls_until_six())
```

The output changes every run, so a test can only check the **range** (for example `0 <= count_heads(100) <= 100`, and `rolls_until_six() >= 1`).

**Common mistakes:**

- Forgetting `roll = 0` before the `while`: `NameError`, because `roll` does not exist yet. The start value must not be 6, or the loop never runs.
- `random.randint(1, 6)` includes both ends. `range(1, 6)` does not.
- Forgetting `import random`: `NameError: name 'random' is not defined`.

---

### Exercise 4: Filter a data file

`make_weather.py` is run once (code as in the problem sheet). The solution file, in the same folder:

```python
def read_lines(filename):
    """Return the stripped data lines of a file, without comments and empty lines."""
    lines = []
    with open(filename, "r") as file:
        for line in file:
            line = line.strip()
            if line != "" and not line.startswith("%"):
                lines.append(line)
    return lines


def get_temps(lines, year, city):
    """Return the temperatures (floats) for a year and city."""
    temps = []
    for line in lines:
        parts = line.split("\t")
        if int(parts[0]) == year and parts[1] == city:
            temps.append(float(parts[2]))
    return temps


lines = read_lines("weather.txt")
temps = []
temps.extend(get_temps(lines, 2026, "Copenhagen"))
temps.extend(get_temps(lines, 2025, "Copenhagen"))
print("Temperatures:", temps)
print("Total:", round(sum(temps), 1))
```

Output:

```text
Temperatures: [8.5, 10.5, 9.5]
Total: 28.5
```

**Common mistakes:**

- Splitting on a space instead of `"\t"`: every line becomes one piece.
- `parts[0] == year` compares a string with an integer: always `False`. Convert with `int()`.
- `temps.append(get_temps(...))` instead of `extend`: gives a list of lists.
- Forgetting `strip()`: the empty line is `"\n"`, not `""`, so it is kept and `int(parts[0])` crashes with `ValueError`.
- `FileNotFoundError`: `weather.txt` is not in the folder VS Code runs from. Open the exercise folder with **File → Open Folder**.

---

### Exercise 5: Use the debugger (core)

The bug: `count += 1` is **outside** the `if`, so negative numbers are counted too. For `[4, -2, 6, -8, 2]` the function computed `12 / 5 = 2.4`.

```python
def average_positive(numbers):
    """Return the average of the positive numbers in the list."""
    total = 0
    count = 0
    for n in numbers:
        if n > 0:
            total += n
            count += 1
    return total / count


print(average_positive([4, -2, 6, -8, 2]))    # 4.0
```

In the debugger, `count` reaches 5 although only three numbers are positive. Stepping shows the line that changes it.

**Extra for fast students:** what happens with `[-1, -2]`? (`ZeroDivisionError`, because `count` is 0.)

---

### Challenge (optional)

```python
# skip
import random

secret = random.randint(1, 20)
tries = 0

while tries < 5:
    guess = int(input("Guess a number from 1 to 20: "))
    tries += 1
    if guess == secret:
        print(f"Correct! It took {tries} tries.")
        break
    elif guess < secret:
        print("Too low")
    else:
        print("Too high")

if guess != secret:
    print(f"Out of tries. The number was {secret}.")
```

A `for` loop with `range(5)` also works. Strong students can add `try`/`except ValueError` for bad input (not taught yet).

---

### Questions for Reflection (discussion points)

1. Top to bottom; the first true branch runs and the rest are skipped.
2. Separate `if` statements are all tested. An `elif` chain runs at most one branch.
3. `for` when you know what to loop over (a list, a file, a range); `while` when you repeat until something happens.
4. Read the error (always first), `print()` (quick checks, unknown values), comment out lines (find which line breaks), debugger (step through and watch variables).
