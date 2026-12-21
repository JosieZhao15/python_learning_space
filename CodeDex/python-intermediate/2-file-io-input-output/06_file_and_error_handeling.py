"""
In data analysis, we can use Python to work with other files!
File input/output (I/O) handling lets us interact with external files for various purposes, including:
✏️ Saving information to a file by writing to it.
🔍 Reading from a file to use its information.
🔧 Maintaining your computer's file system.
We will dive into the practical aspects of file handling, including common operations, and handling different formats like CSV. 🧑‍💻


Files in Python"
    Methods for files in python:
        - open()
        - .write()
    Code examples:
        - file = open('example.txt', 'w')
          'w' means write mode
        - file.write('Hello, World! 🌎')
    If you run the code above, a new example.txt file with the text is created on your computer!
"""

# creating and writing to a file on my computer in a specific path
from pathlib import Path

out_path = (
    Path.home()
    / "github_josiezhao15"
    / "python_learning_space"
    / "CodeDex"
    / "python-intermediate"
    / "2-file-io-input-output"
    / "coding_tasks"
    / "06_file_and_error_handeling_example.txt"
)
out_path.parent.mkdir(parents=True, exist_ok=True)

with out_path.open("w", encoding="utf-8") as file:
  file.write("Hello, World! 🌎")
"""
    - out_path.parent — Returns the directory containing the file (everything except the final filename).
                        For .../2-file-io-input-output/example.txt, out_path.parent is .../2-file-io-input-output.
    - .mkdir(...) — Creates that directory ("make directory").
    - parents=True — Creates missing intermediate folders along the path too (like mkdir -p in the terminal),
                     rather than failing if an ancestor folder doesn't exist yet.
    - exist_ok=True — Does nothing if the directory already exists, instead of raising FileExistsError.
"""

# file = open('example.txt', 'w') only stores it under python_learning_space folder
file = open('CodeDex/python-intermediate/2-file-io-input-output/coding_tasks/example.txt', 'w')
file.write('Hello, World! 🌎')


"""
Task Instructions:
    Use the open() method to create a new diaries.txt file.
    Fill your new diary with entries or secrets. 🤐
    Each entry should be separated by a new line.
"""

# file = open('CodeDex/python-intermediate/2-file-io-input-output/diaries.text', 'w')
# manual written path works but not best practice


out_path = (
    Path.home()
    / "github_josiezhao15"
    / "python_learning_space"
    / "CodeDex"
    / "python-intermediate"
    / "2-file-io-input-output"
    / "coding_tasks"
    / "06_file_and_error_handeling_diaries.txt"
)
out_path.parent.mkdir(parents=True, exist_ok=True)

with out_path.open('w', encoding='utf-8') as file:
  file.write('Diary 1\nDiary 2')
  file.write('\nDiary 3')