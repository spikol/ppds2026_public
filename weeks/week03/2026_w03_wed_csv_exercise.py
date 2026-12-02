"""CSV exercise (week 3, Wednesday). About 15 minutes. Work in pairs.

HOW TO START
1. Put this file and cities_exercise.csv in the SAME folder.
2. In VS Code: File -> Open Folder, and choose that folder.
3. Open cities_exercise.csv and look at it. What comes before the data?
4. Run this file (the play button) after every part, and compare your
   output with the "Expected" comment.

HOW TO WORK
- Search for "your code here" or "replace False": these are the places you change.
- Everything else is already written. Read it first, it shows the pattern.
- Every value you read from a CSV file is TEXT.
- Until part 1 works you will get an error in part 2. That is normal: read the error.
"""
import csv

FILENAME = "cities_exercise.csv"


# ======================================================================
# PART 1: Read the file
# Goal: a list of rows. Skip the comment row and the empty row, keep the header.
#
# csv.reader gives you one row at a time, as a list of strings:
#   comment row -> ['% made-up city data, population in thousands']
#   empty row   -> []
#   header row  -> ['city', 'region', 'population']
#
# Step 1: replace False in the `if` with a test for "the row is empty OR starts with %".
#         Empty row:      not row
#         Comment row:    row[0].strip().startswith("%")
#         Put `or` between them, and put the empty test FIRST.
# ======================================================================
def read_rows(filename):
    """Return the rows of the CSV file as a list of lists, without comments and empty rows."""
    rows = []
    with open(filename, "r", encoding="utf-8-sig") as file:
        reader = csv.reader(file)
        for row in reader:
            if False:                    # replace False (step 1)
                continue                 # jump to the next row: nothing is added
            rows.append(row)
    return rows


rows = read_rows(FILENAME)
print(rows)
# Expected: 7 rows, the first is ['city', 'region', 'population']
print(len(rows))
# Expected: 7


# ======================================================================
# PART 2: Convert
# Goal: a list of tuples (city, region, population), with the population as an int.
#
# rows[1:] skips the header (it starts at row 1, not row 0).
# Every row is a list like ['Copenhagen', 'Capital', '654'].
#
# Step 1: replace the "your code here" so population is an int.
# ======================================================================
cities = []
for row in rows[1:]:
    city = row[0]
    region = row[1]
    population = row[2]                  # your code here: convert to int
    cities.append((city, region, population))

print(cities[0])
# Expected: ('Copenhagen', 'Capital', 654)


# ======================================================================
# PART 3: Filter and add up
# Goal 3a: the total population of the cities in the region "South".
# Goal 3b: the name of the biggest city.
#
# 3a works like a shopping total: start at 0, add when the city matches.
# 3b: remember the biggest population so far (and its city), replace both
#     when you find a bigger one.
#
# Step 1: replace False with a test that region is "South".   (== compares)
# Step 2: replace False with a test that population is bigger than biggest_population.
# ======================================================================
south_total = 0
biggest_city = ""
biggest_population = 0
for city, region, population in cities:
    if False:                            # replace False (step 1)
        south_total += population
    if False:                            # replace False (step 2)
        biggest_population = population
        biggest_city = city

print(south_total)
# Expected: 253
print(biggest_city)
# Expected: Copenhagen


# ======================================================================
# PART 4: Write
# Goal: write the cities with a population ABOVE 100 to big_cities.csv.
# First a header row, then one row per city: city name and population.
#
# "w" makes a new file (it erases an old one). newline="" avoids blank lines on Windows.
#
# Step 1: replace False with a test that population is above 100.
# Step 2: replace the "your code here" with writer.writerow([...]) for city and population.
# ======================================================================
with open("big_cities.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow(["city", "population"])
    for city, region, population in cities:
        if False:                        # replace False (step 1)
            pass                         # your code here (step 2): write the row

with open("big_cities.csv", "r", encoding="utf-8") as file:
    print(file.read())
# Expected:
# city,population
# Copenhagen,654
# Aarhus,285
# Odense,181
# Aalborg,119


# ======================================================================
# PART 5 (if you have time): Break it on purpose
# Change FILENAME at the top to "city_exercise.csv" and run.
# 1. Which error do you get, and which line does it point to?
# 2. Fix it again.
# 3. What happens in part 2 if you forget [1:] in rows[1:]? Try it and read the error.
# ======================================================================
