# Copilot instructions for PPDS 2026

## Repository purpose and architecture

This is a public, download-only collection of teaching material for the
Python Programming for Data Science course (Block 2, 2026-27). It is not a
Python package or application. The main content is organized by course week
under `weeks/` and mixes Markdown worksheets, Jupyter notebooks, small
standalone Python exercises, shell exercises, data files, PDFs, and videos.
`installer help/` contains environment setup guidance. `practice_exams/` is a
static website containing the published practice exams and browser-side quiz
logic; its HTML pages are generated artifacts, not the course's Python
source.

Many activities have a deliberate student/teacher progression: files with
`STUDENT`, `problems`, or TODOs are incomplete classroom material, while
files with `SOLUTION` or `solutions` are reference material released after
class. Preserve that distinction when changing or adding content. The README
is the authoritative map of what has been shared and explains that hand-ins,
quizzes, and announcements live on Absalon rather than in this repository.

## Build, test, and lint

There is currently no repository-wide build command, dependency manifest,
automated test suite, or configured formatter/linter. The checked-in practice
exam site is already generated and there is no checked-in build script for
rebuilding it. Do not invent a package setup or CI workflow for routine
content changes.

For a single Python exercise, run it from the exercise's own directory so
relative data paths resolve, for example:

```bash
cd weeks/week03
python 2026_w03_wed_csv_exercise.py
```

For a syntax-only check of one Python file:

```bash
python -m py_compile weeks/week03/2026_w03_wed_csv_exercise.py
```

Replace the example path with the actual file; `py_compile` does not execute
the exercise or validate its data-dependent behavior. Notebooks are intended
to be opened in VS Code/Jupyter and run cell by cell with the selected conda
kernel. The documented classroom setup uses the `base (miniconda3)` kernel;
week 4 notebooks additionally require NumPy and Matplotlib. Keep input data
next to the notebook or script when the material says it is required there.

## Code and content conventions

- Follow the existing naming scheme: `weekNN/`, date/week-prefixed lesson
  names, and explicit `STUDENT`/`SOLUTION` or `problems`/`Solutions` pairs.
  Keep a solution aligned with its student version rather than silently
  changing the exercise's learning progression.
- Small Python exercises are normally scripts with named helper functions and
  a `main()` entry point guarded by
  `if __name__ == "__main__":`. Student files often leave only the intended
  TODOs incomplete; do not fill in unrelated teaching scaffolding.
- Data files are commonly consumed with paths relative to the current lesson
  folder. CSV examples use the standard library `csv` module, read
  UTF-8/UTF-8-with-BOM input with `encoding="utf-8-sig"`, and use
  `newline=""` when writing CSV. Preserve these details because the examples
  intentionally teach cross-platform file handling.
- Week 4's sequence is stateful: the Naughty-and-Nice exercise reads
  `naught_nice.csv` and writes `out.csv`; later NumPy/Matplotlib sessions read
  that generated `out.csv` and the climate text file. Changes must preserve
  those filenames, locations, and column orientations unless the worksheet is
  updated consistently.
- Notebooks contain both explanatory Markdown and executable cells, often
  with saved outputs in solution versions. Preserve the teaching order,
  visible checkpoints, expected output, and kernel/data setup notes when
  editing cells.
- Practice-exam pages are static browser content: `quiz.js` supplies the
  answer-checking and score behavior, while the exam HTML embeds questions,
  answers, and explanations. A page comment identifies generated HTML; edit
  the upstream authoring source when it is available rather than hand-editing
  generated pages. Keep the exam behavior of hiding answers until the learner
  requests the score.
- Avoid committing local work products such as notebook checkpoints,
  `__pycache__`, `.pyc`, or personal copies. The existing `.gitignore` also
  intentionally keeps selected unpublished course files out of the public
  repository.

## Environment and documentation references

Use `README.md` for the release map, download workflow, and public/private
course boundaries. Use `installer help/` for conda, VS Code, and Jupyter
kernel troubleshooting. When a lesson has its own README or setup notes,
those local instructions take precedence for that lesson.
