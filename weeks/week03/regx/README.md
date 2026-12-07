# RegX Workshop (week 3, Wednesday 2 Dec 2026, 13:15-14:15, optional)

**Optional:** the workshop is announced as additional regex for those interested. The notebooks are on Absalon for everyone, and the self-study route is on the last slide of the deck.

A one-hour regular-expressions workshop run **in Jupyter notebooks**: three live code-alongs, then a self-checking worksheet. The **basics** (`findall`, `search`, `match`, `sub`, sets, quantifiers, `^ $`) are taught in the morning lecture in a 20 minute intro; the workshop covers the **harder concepts**: groups, choices, `\b`, greedy or lazy, `re.sub` with `\1`, `re.compile`, flags and `re.split`.

| File | For | Notes |
| --- | --- | --- |
| `2026_w03_regx_notebook_workshop.md` | projector | Marp deck, 14 slides: timing, notebook set-up, one slide per code-along, worksheet, exam-style questions, self-study route |
| `regx_codealong.ipynb` | students | the code-along: explanations and data are given, the code cells are typed live |
| `regx_codealong_complete.ipynb` | teacher, absentees | the same notebook filled in, with outputs |
| `regx_worksheet.ipynb` | students | 9 exercises (core 1-4); every exercise ends in `check(...)`, which prints ✅ or ❌ |
| `regx_worksheet_solutions.ipynb` | TAs, after the workshop | all patterns, with outputs (every check ✅), and the self-check answers |

Upload `regx_codealong.ipynb`, `regx_worksheet.ipynb` **and** `regx_codealong_complete.ipynb` to Absalon **before** 13:15 (students who fall behind copy cells from the complete code-along). Upload `regx_worksheet_solutions.ipynb` after the workshop.

## Run sheet

| Time | Who | What |
| --- | --- | --- |
| 13:15 | everyone | open `regx_codealong.ipynb`, select the kernel **base (miniconda3)**, run the setup cell ("Setup done") |
| 13:17 | teacher | Part 1: warm-up from the morning (run, do not type), 2-minute "your turn" with prices |
| 13:22 | teacher | Part 2: groups, `group(n)`, `groups()`, `findall` with 0, 1 and 2 groups, unpacking tuples, `(ab)+`; "your turn" with names |
| 13:32 | teacher | Part 3: `[ab]` against `(a\|b)` against `(?:a\|b)`, `^(cat\|dog)$` against `^cat\|dog$`, `\b`, `[-/]`; Part 4: greedy against lazy against `[^>]*` |
| 13:42 | teacher | Part 5: `re.sub` with `\1`, `re.compile` with `re.IGNORECASE`, `re.split` (if time); Part 6: the Hand-in 3 rows into a dictionary |
| 13:50 | TAs | worksheet, core Exercises 1-4 |
| 14:10 | teacher | exam-style slide, summary |

**If behind at 13:42:** skip `re.split` and Part 4's "text between the tags" cell, and go straight to the real-data cell (Exercises 5-9 of the worksheet cover them).

## Common problems in the room

- **`NameError: name 'show' is not defined`**: the setup cell has not run in this kernel. Run it (or Restart → Run All).
- **No kernel / "select kernel" keeps asking**: choose **base (miniconda3)**; if it is missing, install the Jupyter extension in VS Code.
- **"Install ipykernel?"** the first time: click Install and wait about 30 seconds, then run the cell again.
- **`check` says ❌ and the student is stuck**: add a cell `show(pattern, text)` to see what the pattern matches.
- **`re.error`**: an unbalanced bracket or a lone `\` in the pattern; is the `r` in front of the string?
- **"Why does `\w` match `Å`?"**: in Python 3, `\w` matches all letters, including æ ø å; `[a-zA-Z]` does not (there is a cell on it in Part 2).
- **`findall(r"(a|b)c", ...)` gives `['a', 'b']`, not `['ac', 'bc']`**: with a group, `findall` returns only the group. Use `(?:a|b)c` or `[ab]c`.
- **`re.findall(r"^cat|dog$", ...)` accepts `hotdog`**: `|` splits the **whole** pattern. Use `^(cat|dog)$`.
- **A greedy `<.*>` returns one long match**: use `<.*?>` or `<[^>]*>`.
- **Exercise 1.1-1.2 "found 4 numbers" or `21` missing**: `\d{3}` takes three digits at a time; `21` is too short.

## Links to the rest of week 3

- The morning lecture (`../2026_w03_wednesday_nested_loops_csv.md`) has a 20-minute regex intro (why regex, `findall`, `search`, `match`, `sub`, `\d \w \s`, sets, quantifiers, `^ $`) and points here.
- Part 6 and Exercise 7 use rows of `san_jose_drug.csv` (Hand-in 3) as an inline string, so no data file is needed.
- The week 3 quiz has one regex question (`re.findall` returns strings).
- The older slide-based version of this workshop is in `regx_oop_unix_workshops/RegX/` (`2026_w03_regx_workshop.md` and its `.md` worksheet). These notebooks cover the same exam topics.
