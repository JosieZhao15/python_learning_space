"""
File Functions:
    try:
    finally:
    with as file:
    .seek()
    .truncate()

File Operations:
    try-fiinally statement

    code example:
        try:
            file = open('example.txt', 'r')
            # Perform operations on the file
        finally:
            file.close()  # Ensures file close even if an exception occurs
    
    The try block with the code that we attempt to run.
    The finally block that always closes the file to finish the statement.

    Python also allows us to interact with files through operations by moving the file cursor and truncating files.

        file_path = 'example.txt'

        try:
            file = open(file_path, 'r')
            # Perform operations on the file
        finally:
            file.close()
            # Reading from a file using read() method
        with open('example.txt', 'r') as file:
            content = file.read()
            print(content)

            
File Cursor:
    .seek()
    .truncate()

    The file cursor is necessary for reading or modifying specific parts of the file.
    Methods like .seek() move the cursor to a desired location within the file.

        # Moving the file cursor using seek()
        with open('example.txt', 'r') as file:
            file.seek(10)  # Move to the 10th byte
            content = file.read()
    
    # Truncating a file
        with open('example.txt', 'a') as file:
            file.truncate(20)  # Limit the file size to 20 bytes
"""


"""
Task Instructions:
    Let's use .seek() and .truncate() to simulate unsending a message within a text file.
    create a new sent_message.txt file and write a secret message to it:
    Read the message and use .seek() to move the cursor to the beginning (0):
    Note: r+ in the open() function is used to indicate both reading and writing are allowed in the file.
    Use .truncate() to reset the content to the length of the unsend message.
    Save the new message to the file.
    Print your messages!
"""

from pathlib import Path

out_path = (
    Path.home()
    / "github_josiezhao15"
    / "python_learning_space"
    / "CodeDex"
    / "python-intermediate"
    / "2-file-io-input-output"
    / "coding_tasks"
    / "08_file_operations_sent_messages.txt"
)
out_path.parent.mkdir(parents=True, exist_ok=True)


message = 'This is the original message.'
unsent_message = 'This message has been unsent.'


with out_path.open('w', encoding='utf-8') as file:
    file.write(message)

with out_path.open('r+', encoding='utf-8') as file:
    original_message = file.read()
    print(f'Original Message: {original_message}')
    
    file.seek(0) # move cursor to bit 0 location
    file.write(unsent_message) # write unsent message from cursor locaiton
    file.truncate(len(unsent_message))
    # delete remaining bits leftover from sent message if it's longer than unsent message

with out_path.open('r', encoding='utf-8') as file:
    # startover with a new file function, cause cursor is at last bit location in the last file function
    # now reading entire file from starting point
    now_message_in_file = file.read()
    print(f'Unsent Message: {now_message_in_file}')



