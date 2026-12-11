"""
A function is a reusable block of code that performs a specific task. To execute this block of code, you just need to write the function's name, followed by a pair of parenthesis ( ).

Whether the task is five or twenty lines of code, you can throw it in a function and use it later anywhere in your program. It takes a little more effort initially but will save you a lot of time in the long term.

Plot twist! In this course, we have been using functions all along. 🧩

Built-in functions are 68 functions that come with the Python interpreter available for use.

Here are some that you might recognize:

print()
input()
len()
We've used them before, but didn't get into how they work behind the scenes.

And that's okay! This is the beautiful part about built-in functions. Like a car, you don't need to know what's underneath the hood to operate it.

Let's look at some built-in Python functions!
"""

"""
Task

First, check out the complete list of Python's built-in functions.
https://docs.python.org/3/builtins/functions.html

Pick two built-in functions that we haven't covered yet.

Try using them in the dry.py program and print the results!

Need help? Read the documentation 🤓, Google them 🔎, or ask Lumi 🧚!
"""

class Chores:
  def __init__(self, task_name, task_owner, task_deadline, task_destination):
    self.task_name = task_name
    self.task_owner = task_owner
    self.task_deadline = task_deadline
    self.task_destination = task_destination

c1 = Chores("chore1", "J", "Wednesday", "Safeway")
c2 = Chores("chore2", "H", "Sunday", "Trader Joe\'s")

print(hasattr(c1, "task_name"))
print(vars(c1))


from datetime import datetime

now = datetime.now()
print([name for name in dir(now) if not name.startswith("_")])