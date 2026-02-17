# Files, Exceptions, and Errors in Python
"""Write a Python program that:
1. Opens and reads a text file named sample.txt.
2. Prints its content line by line.
3. Handles errors gracefully if the file does not exist."""

# ---------------- FILE HANDLING + EXCEPTION HANDLING PROGRAM ----------------

# Importing Path library (not required here but useful for file path handling)
from pathlib import Path  


# STEP 1: Create a file and write data into it
# 'wt' means:
# w → write mode (creates file if not exists, overwrites if exists)
# t → text mode
with open("sample.txt",'wt') as fh:
    # Writing first line into the file
    fh.write(f"Line 1 : This is sample file text \n")
    
    # Writing second line into the file
    fh.write(f"Line 2 : This contain miltiple lines") 


# STEP 2: Reading the file using exception handling
try:
    # Opening file in read mode
    with open("sample.txt", "r") as file:
        print("Reading file content:")
        
        # Loop reads file line by line
        for line in file:
            # end="" prevents extra blank lines while printing
            print(line,end = "")

# STEP 3: If file does not exist, this block runs instead of crashing program
except FileNotFoundError:
    print("Error: The file 'sample.txt' does not exist.")


    

