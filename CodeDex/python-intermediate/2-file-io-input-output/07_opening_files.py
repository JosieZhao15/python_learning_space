"""
All Methods:
    open()
    .write()
    lines = ['This is a line.\n', 'This is the next line.\n']
    .writelines(lines)
    .read()
    .readlines()
    .close()

Opening Function:
    file = open(file_path, mode)

    It takes 2 arguments
        - The file_path, such as 'filename.txt'.
        - The mode for how to use the file.
    
    'r' for reading a file. 📖 - ❗❗❗ can overwrite any existing file content
    'w' for writing to a file. ✍🏼
    'a' for writing from the end of a file. 📝

Writing to Files:
    file.write('text')
    A string is passed to the write() method, and written to the file.

    for multi-lines:
        \n
        .writelines()

    examples:
        file.write('This is a line.\n')
        file.write('This is the next line.\n')
        lines = ['This is a line.\n', 'This is the next line.\n']
        file.writelines(lines)

Reading Files:
    .read()
    .readlines()

    code examples:
        file = open('filename.txt', 'r')
        content = file.read()
        print('Using read():')
        print(content)

    The .readline() method lets you read a file one line at a time:
        line1 = file.readline()  # Read the first line
        print(line1, end='')     # Printing the first line

        line2 = file.readline()  # Read the second line
        print(line2, end='')     # Printing the second line

    To print each line on a single line without adding a '\n' newline character at the end,
    we use the end='' option in the print() function.

    The .readlines() method lets you read all lines in a list:
        lines = file.readlines()
        for line in lines:
            print(line, end='')

Closing Files:
    # Opens file to read
    file = open('filename.txt', 'r')

    # Closes file
    file.close()

    Always call .close() after reading or writing to the file to ensure everything is saved.
    You can also use a with block to open a file, handle it, and close it automatically:

        with open('filename', 'r') as f:
            # handle file here

    No .close() method necessary!
"""

from pathlib import Path

liked_songs = {
  'Bad Habits': 'Ed Sheeran',
  'I\'m Just Ken': 'Ryan Gosling',
  'Mastermind': 'Taylor Swift',
  'Uptown Funk': 'Mark Ronson ft. Bruno Mars',
  'Ghost': 'Justin Bieber'
}
out_path = (
    Path.home()
    / "github_josiezhao15"
    / "python_learning_space"
    / "CodeDex"
    / "python-intermediate"
    / "2-file-io-input-output"
    / "coding_tasks"
    / "07_opening_files_task_likedsongs.txt"
)
out_path.parent.mkdir(parents=True, exist_ok=True)

def write_liked_songs_to_file(liked_songs, file_name):
  with out_path.open('a', encoding='utf-8') as file:
    for title, artist in liked_songs.items():
       file.writelines(f'{title} by {artist}\n')

write_liked_songs_to_file(liked_songs, '07_opening_files_task_likedsongs.text')