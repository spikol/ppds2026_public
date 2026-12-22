# PPDS 2026: course files

Python files (`.py`), Jupyter notebooks (`.ipynb`) and worksheets for **Python Programming for Data Science**, Block 2, 2026-27, shared by the teachers.

This repository is **download only**. You can view and download everything here, but you cannot upload, change or delete files.

Hand-ins, quizzes and announcements are on Absalon, not here.

## slowGPT: search the course material

**<https://spikol.github.io/slowgpt/>**

slowGPT is a search tool for the PPDS course material. Type a question in English or Danish, for example "What is the difference between a list and a tuple?" or "Hvordan foregår eksamen?", and it finds the passages in the course files that match the meaning of your question. It runs in your browser, so your question never leaves your computer.

> **Warning:** slowGPT only finds passages; it does not write answers, and its results can miss things. If slowGPT and Absalon disagree, the official course pages on Absalon take precedence.

## Practice exams

**<https://spikol.github.io/ppds2026_public/practice_exams/>**

Three practice exams on weeks 1 to 5 (variables, strings, lists, dictionaries, tuples, functions, loops, files, NumPy, Pandas and Matplotlib), plus a mixed exam with 25 random questions. Each exam has 25 questions: 15 True/False and 10 "select all correct", in English with a Danish translation. Give yourself 90 minutes; notes are allowed, as in the real exam. When you are done, press **Show score and answers** to see your score, the correct answers and an explanation for every question. Nothing is saved or sent anywhere.

> These are practice questions: the real exam may look different.

## What is where

| Folder | Contents |
| --- | --- |
| [`weeks/`](weeks/) | Course files, one folder per course week (`week01` to `week08`) |
| [`installer help/`](installer%20help/) | Help with installing and setting up Python, conda and VS Code |
| [`practice_exams/`](practice_exams/) | The practice exams website (open it with the link above, not the files) |

A week's folder is empty until the files for that week are shared.

### Shared so far

| Week | Files |
| --- | --- |
| [Week 1](weeks/week01/) | Monday and Wednesday worksheets, with solutions |
| [Week 2](weeks/week02/) | Monday zodiac worksheet and Wednesday worksheet, with solutions |
| [Week 3](weeks/week03/) | Monday worksheet, helper notebook (lists recap), Wednesday code-along notebook, Wednesday nested loops exercise, Wednesday CSV exercise (`2026_w03_wed_csv_exercise.py` with its data file `cities_exercise.csv`), nested loop transpose video (`transpose_nested_loop.mp4`), review practice notebook for weeks 1 to 3. Optional RegX workshop in [`regx/`](weeks/week03/regx/): slides (PDF), code-along notebook and worksheet notebook. Solutions: review practice, nested loops exercise, CSV exercise, RegX worksheet and completed RegX code-along |
| [Week 4](weeks/week04/) | Monday "Naughty or Nice" slides (PDF), three mini worksheets (sessions 1 to 3), Session 1 exercise file `v5_nn_exercise.py` with its data file `naught_nice.csv`, ready-made `out.csv` for sessions 2 and 3, student notebook with all Monday tasks and mini worksheets (`v5_2026_w04_monday_STUDENT_notebook.ipynb`), teacher's version `nn_excercis.py` for the Session 1 compare task, review cheat sheet for weeks 3 and 4 (PDF). Wednesday climate slides (`v6_2026_w04_wednesday_climate_STUDENT.pdf`), Wednesday student notebook (`v6_2026_w04_wednesday_STUDENT_notebook.ipynb`) with its data file `Land_and_Ocean_summary.txt` (it also reads `out.csv`). Unix workshop: slides in [`unix/`](weeks/week04/unix/) (PDF), practice files for redirection and pipes in [`unix/unix-teaching-materials/`](weeks/week04/unix/unix-teaching-materials/) (input files and two small scripts), and worksheet notebook `2026_w04_unix_worksheet_STUDENT.ipynb`. Solutions: `v5_nn_exercise_solution.py` and the completed Monday notebook `v5_2026_w04_monday_SOLUTION_notebook.ipynb` |

Solutions are added after the class where the worksheet is used.

### Installer help

- [Windows 11: Python, conda and VS Code cheat sheet](installer%20help/win11%20helpers/win11.txt)

## How to download

**One file:** open the file on GitHub and click the **Download raw file** button (the arrow pointing down, top right of the file).

**Everything as a ZIP:** on the front page of the repository, click the green **Code** button and choose **Download ZIP**. Unzip it and open the folder in VS Code.

**With Git (optional):** if you have Git installed, you can copy the whole repository once:

```
git clone https://github.com/spikol/ppds2026_public.git
```

and later fetch new files by running this inside the folder:

```
git pull
```

This repository currently does not require Git LFS. If future files use Git
LFS, install it before pulling them; see <https://git-lfs.com/>.

## Working with the files

Save your own work as a **copy** with a new name, for example `week03_helper_mine.ipynb`. If you edit the original file and download or pull again later, your changes can be overwritten or cause a conflict.

## Something wrong?

If a file is missing or has a mistake, tell a teacher or TA, post in the Absalon discussion forum, or email Daniel Spikol at <ds@di.ku.dk>.
