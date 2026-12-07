"""Week 4, Session 1: naughty and nice kids (v5): SOLUTION.

Complete the TODOs Part by Part. Run the file after EACH Part (the ▶ button in VS Code)
and compare the Checkpoint lines with the worksheet.

Core (in class): Part 1 and Part 2. Together they write out.csv, which Sessions 2 and 3 need.
Extra:           Part 3 and Part 4.
Needs naught_nice.csv in the same folder as this file.
"""
import csv
import os
import re

# ------------------------------------------ Part 1 (core): read the file, skip the junk
def read_file(filename):
    """Return the rows as a list of lists, without comment rows and empty rows."""
    rows = []
    with open(filename, "r", encoding="utf-8-sig") as file:
        for row in csv.reader(file):
            if not row or re.findall(r"[%!@#]", row[0]):
                continue
            rows.append(row)
    return rows


# ------------------------------------------ Part 2 (core): write the clean rows to out.csv
def write_file(filename, table):
    """Write a list of lists to a CSV file."""
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerows(table)


# ------------------------------------------ Part 3 (extra): turn the table: one city per row
def transpose_list(table):
    """Return the table with rows and columns swapped."""
    flipped = []
    for c in range(len(table[0])):
        new_row = []
        for r in range(len(table)):
            new_row.append(table[r][c])
        flipped.append(new_row)
    return flipped


# ------------------------------------------ Part 4 (extra): add up one column
def add_up(table, column):
    """Return the sum of one column, without the header row."""
    total = 0
    for r in range(1, len(table)):
        total = total + int(table[r][column])
    return total

# ------------------------------------------ main(): PROVIDED, it calls your helpers and prints checkpoints
def main():
    """Read, write, flip and add up: one helper per step."""
    rows = read_file("naught_nice.csv")
    print("Checkpoint 1:", len(rows), "rows, the first starts with", rows[0][:2])

    write_file("out.csv", rows)
    if os.path.exists("out.csv"):
        with open("out.csv", encoding="utf-8") as file:
            print("Checkpoint 2: out.csv has", len(file.readlines()), "lines")
    else:
        print("Checkpoint 2: no out.csv yet: finish Part 2")

    flipped = transpose_list(rows)
    print("Checkpoint 3:", len(flipped), "rows x", len(flipped[0]), "columns")
    print("Checkpoint 4: nice", add_up(flipped, 3), "naughty", add_up(flipped, 4))


if __name__ == "__main__":
    main()
