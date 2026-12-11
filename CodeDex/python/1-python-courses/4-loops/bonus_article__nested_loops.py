"""
Nested Loops
# What Are Nested Loops?
Just like we can nest if/else statements, we can also nest loops!

A nested loop is a loop inside another loop. For example:
"""

for i in range(1, 6):
  for j in range(1, 6):
    print(i * j)

# Here, we have an outer for loop with an inner for loop. In order to cycle through one iteration of the outer loop, we have to iterate through the entire nested loop.

# Example
# Imagine we're at the gym doing bicep curls. Our workout consists of 3 sets:

for set in range(1, 4):
  print(f'Bicep curls set {set}')

"""
This would output:

Bicep curls set 1
Bicep curls set 2
Bicep curls set 3
"""

# Now, let's say each of the 3 sets has 6 reps. We can add a nested loop:

for set in range(1, 4):
  print(f'Bicep curls set {set}')

  for rep in range(1, 7):
    print(f'Rep {rep} 💪')

  print('~ ~ ~ ~')

"""
The outer loop handles the 3 sets, while the inner loop counts the 6 reps in each set.

So, what does it print?

Bicep curls set 1
Rep 1 💪
Rep 2 💪
Rep 3 💪
Rep 4 💪
Rep 5 💪
Rep 6 💪
~ ~ ~ ~
Bicep curls set 2
Rep 1 💪
Rep 2 💪
Rep 3 💪
Rep 4 💪
Rep 5 💪
Rep 6 💪
~ ~ ~ ~
Bicep curls set 3
Rep 1 💪
Rep 2 💪
Rep 3 💪
Rep 4 💪
Rep 5 💪
Rep 6 💪
~ ~ ~ ~

That's 3 sets of 6 reps, or 18 bicep curls total! 🥵

Notice the pattern?

The outer loop starts with set at 1.
The inner loop runs all 6 reps and the squiggly lines.
The outer loop moves to set at 2.
The inner loop runs all 6 reps again.
The outer loop starts with set at 3.
The inner loop runs all 6 reps again.
# Bonus: What's the Output? 🧠
Now that we've learned about nested loops, let's revisit the first code block at the top of this article.

Grab a pen and paper. Can you figure out what this code will print?
"""

for i in range(1, 6):
  for j in range(1, 6):
    print(i * j)

"""
Word of advice: Don't try to solve everything in your head! Create a small table to track the values of i, j, and i * j on each iteration. Remember, the inner loop runs to completion before the outer loop moves to its next iteration. Work through the table one row at a time, and you'll never lose track of where you are.

When you're ready, copy and paste this into our Python code editor and run it to check your answer!
"""