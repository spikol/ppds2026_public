# PPDS 2026: course files

## slowGPT: search the course material

**<https://spikol.github.io/slowgpt/>**

slowGPT is a search tool for the PPDS course material. Type a question in English or Danish, for example "What is the difference between a list and a tuple?" or "Hvordan foregår eksamen?", and it finds the passages in the course files that match the meaning of your question. It runs in your browser, so your question never leaves your computer.

> **Warning:** slowGPT only finds passages; it does not write answers, and its results can miss things. If slowGPT and Absalon disagree, the official course pages on Absalon take precedence.

## This Repository is for sharing `py` and `ipynb` files and other files.

This repository is where the teachers share Python files (`.py`) and Jupyter notebooks (`.ipynb`) for Python Programming for Data Science, Block 2, 2026-27.

It is **download only**. You can view and download everything here, but you cannot upload, change or delete files. Only the teachers can do that.

Hand-ins, quizzes and announcements are still on Absalon, not here.

## What is where

All files are in the `weeks` folder, one folder per course week:

```
weeks/
├── week01/
├── week02/
├── week03/
├── week04/
├── week05/
├── week06/
├── week07/
└── week08/
```

A week's folder is empty until the files for that week are shared.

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

## Working with the files

Save your own work as a **copy** with a new name, for example `week03_lists_mine.py`. If you edit the original file and download or pull again later, your changes can be overwritten or cause a conflict.

## Something wrong?

If a file is missing or has a mistake, tell a teacher or TA, post in the Absalon discussion forum, or email Daniel Spikol at <ds@di.ku.dk>.
