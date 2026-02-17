# Write and Append Data to a File
""" Write a Python program that:
1.   Takes user input and writes it to a file named output.txt.
2.   Appends additional data to the same file.
3.   Reads and displays the final content of the file.
"""

# ---------------- WRITE + APPEND + READ FILE PROGRAM ----------------

# This program will:
# 1. Take input from user and write into a file
# 2. Append more data into same file
# 3. Read and display final content


# STEP 1: Take input from user and WRITE into file
out_ap_1 = input("Enter text to write to the file: ")

# "w" mode → write mode
# If file does not exist → created
# If file exists → old content erased
with open("output.txt", "w") as fh:
    fh.write(out_ap_1 + "\n")   # writing user text into file
    print("Data successfully written to output.txt\n")


# STEP 2: Take second input and APPEND into file
out_ap_2 = input("Enter additional text to append: ")

# "a" mode → append mode
# Adds new data at the end without deleting old data
with open("output.txt", "a") as fh:
    fh.write(out_ap_2 + "\n")   # appending user text
    print("Data successfully appended.\n")


# STEP 3: Read and display final file content
print("Final content of output.txt :")

# "r" mode → read mode
with open("output.txt", "r") as fh:
    content = fh.read()   # reads entire file at once
    print(content)        # prints file content



