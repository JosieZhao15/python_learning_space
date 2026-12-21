"""
Reading CSV Files:

    import csv

    with open('example.csv', 'r', encoding='utf8') as file:
        csv_reader = csv.reader(file)
        for row in csv_reader:
            print(row)

Writing to CSV Files:

    import csv
    
    data_to_write = [
        ['Name', 'Age', 'Grade'],
        ['Alice', 25, 'A'],
        ['Bob', 22, 'B'],
        ['Charlie', 28, 'A+']
    ]

    with open('output.csv', 'w', newline='') as file:
        csv_writer = csv.writer(file)
        csv_writer.writerows(data_to_write)
"""


"""
Task Instructions:
    Download this CSV file of all-time bestselling books data!
    https://docs.google.com/spreadsheets/d/1NfE3AeQR_8JatDuGcSMysFpa5yr72rD79rkxs05Q9fg/edit?gid=0#gid=0
    1 - Open the Bestseller - Sheet1.csv file in "read" mode.
    2 - Use the CSV reader to navigate through the data and find the book with the highest sales, via the sales in millions column.
    3 - Create a new file called bestseller_info.csv with the CSV writer.
    4 - In the new file, use .writerow() to add new CSV data.

"""

import csv
from pathlib import Path

out_path = (
    Path.home()
    / "github_josiezhao15"
    / "python_learning_space"
    / "CodeDex"
    / "python-intermediate"
    / "2-file-io-input-output"
    / "coding_tasks"
    / "Bestseller - Sheet1.csv"
)
out_path.parent.mkdir(parents=True, exist_ok=True)

# 1 read the CSV
with out_path.open('r', encoding='utf-8') as file:
    csv_reader = csv.reader(file)
    for row in csv_reader:
        print(row)


# 2 read the row with highest sales in millions column
with out_path.open('r', encoding='utf-8') as file:
    csv_reader = csv.DictReader(file)
    highest_sales = max(
        csv_reader,
        key=lambda row: float(row["sales in millions"])
        # key= is a keyword argument on max()
        # row is just a variable name you chose (you could call it book or item and it would work the same way)
        # lambda is just a tiny, unnamed def function written on one line. it's the same as def fucntion_name():
        # row[] is indexing the value in that row
    )
    print(highest_sales)


# 3 create a new file called bestseller_info.csv with the CSV writer
data_to_write = [
        ['Name', 'Age', 'Grade'],
        ['Alice', 25, 'A'],
        ['Bob', 22, 'B'],
        ['Charlie', 28, 'A+']
    ]

out_path2 = (
    Path.home()
    / "github_josiezhao15"
    / "python_learning_space"
    / "CodeDex"
    / "python-intermediate"
    / "2-file-io-input-output"
    / "coding_tasks"
    / "09_csv_files_bestseller_info.csv"
)
out_path2.parent.mkdir(parents=True, exist_ok=True)

with out_path2.open('w', encoding='utf-8') as file:
    csv_file = csv.writer(file)
    csv_file.writerows(data_to_write)