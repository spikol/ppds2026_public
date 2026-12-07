"""SOLUTIONS (for TAs): in-class CSV exercise, week 3 Wednesday.

Same file as 2026_w03_wed_csv_exercise.py with the code filled in.
Needs cities_exercise.csv in the same folder.
"""
import csv

FILENAME = "cities_exercise.csv"


# ---------------------------------------------------------------- Part 1
def read_rows(filename):
    """Return all rows of the CSV file as a list of lists, without comments and empty rows."""
    rows = []
    with open(filename, "r", encoding="utf-8-sig") as file:
        for row in csv.reader(file):
            if not row or row[0].strip().startswith("%"):
                continue
            rows.append(row)
    return rows


rows = read_rows(FILENAME)
print(rows)
print(len(rows))


# ---------------------------------------------------------------- Part 2
cities = []
for row in rows[1:]:                       # [1:] skips the header
    cities.append((row[0], row[1], int(row[2])))
print(cities[0])


# ---------------------------------------------------------------- Part 3
south_total = 0
biggest_city = ""
biggest_population = 0
for city, region, population in cities:
    if region == "South":
        south_total += population
    if population > biggest_population:
        biggest_population = population
        biggest_city = city
print(south_total)
print(biggest_city)


# ---------------------------------------------------------------- Part 4
with open("big_cities.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["city", "population"])
    for city, region, population in cities:
        if population > 100:
            writer.writerow([city, population])

with open("big_cities.csv", "r", encoding="utf-8") as file:
    print(file.read())


# ---------------------------------------------------------------- Part 5
# FileNotFoundError at the line with open(...): the name is wrong, or the file is in another folder.
# Fix: FILENAME = "cities_exercise.csv", and open the folder in VS Code (check os.getcwd()).
# Forgetting rows[1:]: ValueError: invalid literal for int() with base 10: 'population'
# (the header row is converted).
