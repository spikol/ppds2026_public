# ------------------------------------------ Modules needed
"""Exercise for handling naughty and nice kids CSV data. Add the needed modules"""
import csv
import re

# ------------------------------------------  Part1 read in the file
def read_file(filename):
    """Read the CSV file and return all rows as a list of lists, excluding comments and empty rows."""
    nn_list = []
    with open(filename, "r", encoding="utf-8-sig") as file:
        for row in csv.reader(file):
            if not row or (re.findall(r"[%!@#]",row[0])):
                continue
            nn_list.append(row)

    """Write the filtered rows to an output CSV file, so we can check the results."""
    with open("out.csv", "w", newline="", encoding="utf-8") as file:
     writer = csv.writer(file)
     writer.writerows(nn_list)

    return nn_list


# ------------------------------------------  Part 2 transpose 
def transpose_list(flipped_list):
    """Transpose the given 2D list (rows become columns and vice versa)."""
    
    flipped=[]

    for c in range(len(flipped_list[0])):
        new_row=[]
        for r in range(len(flipped_list)):
            new_row.append(flipped_list[r][c])
        flipped.append(new_row)
    return flipped

# ------------------------------------------ Part 3 Add up the nice and naughty for each city

def add_up(flipped_list, kid):
    """Add up the values in the specified column (kid) for all rows except the header."""
    total=0
    for row in range(1,len(flipped_list)):
       total +=int((flipped_list[row][kid]))
    return total


# ------------------------------------------  Main program parts

def main():
    """Main program to read, transpose, and summarize naughty and nice kids."""
    nn_list = read_file("naught_nice.csv")
    flipped_list = transpose_list(nn_list)

    print(f" the good kids for this year are 🎅 = {add_up(flipped_list, 3)}")
    print(f" the bad kids for this year are  😈  = {add_up(flipped_list, 4)}")

if __name__ == "__main__":
    main()




