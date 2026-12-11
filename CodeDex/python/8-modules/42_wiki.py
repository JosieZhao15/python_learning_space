"""
Task

First, make sure pip is installed by running pip3 in a terminal. If not, follow the steps to do so here.

Next, install a package called wikipedia.

pip3 install wikipedia
Next, create a new file called wiki.py.

Then, use the wikipedia package's documentation to search for a phrase of your choice.

A few examples could be:

"Philosophy of life"
"Python (programming language)"
"Galaxy"
Try running this program in the terminal with:

python3 wiki.py
Got it working locally? Congrats! Click "Submit answer" to continue. ヾ( ˃ᴗ˂ )◞ • *✰

Let us know in Discord if you still need help!
"""

import wikipedia

searches = wikipedia.search('Philosophy of life', 10, False)
print(searches)