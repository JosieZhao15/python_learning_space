"""
Task Instructions:

We're gonna use this data to make a CSV file!

1) Next, create a "try-except" statement. For the try block:
    Try opening a packing_list.csv file in 'r' "read" mode.
    Create a reader object for the CSV file.
    Loop through and print() each row in the object .
2) For the except block:
    Specify the FileNotFoundError.
    Print "Packing list file not found. Creating a new one."
    Open a new packing_list.csv file in 'w' "write" mode.
    Create a writer object of the CSV file.
    Use the object's .writerows() method to process the data variable.
At this point, go ahead and save your .py file and run your program once.
"""

import csv
from pathlib import Path

data = [
  ['Item', 'Quantity'],
  ['Blender', 2],
  ['Posters', 30],
  ['Shoes', 2]
]

out_path = (
    Path.home()
    / "github_josiezhao15"
        / "python_learning_space"
        / "CodeDex"
        / "python-intermediate"
        / "2-file-io-input-output"
        / "coding_tasks"
        / "10_packing_list.csv"
)
out_path.parent.mkdir(parents=True, exist_ok=True)

try:
    with out_path.open('r', encoding='utf-8') as file:
        csv_reader = csv.reader(file)
        for row in csv_reader:
            print(row)
except FileNotFoundError:
    print("Packing list file not found. Creating a new one.")
    with out_path.open('w', encoding='utf-8') as file:
        csv_writer = csv.writer(file)
        csv_writer.writerows(data)

# task is asking, 1) read, if csv is not there 2) print error message, write and create a csv