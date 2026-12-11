"""
Task Instructions
Moore’s Law states that the number of transistors on a computer chip doubles around every 2 years.

That means growth isn’t linear – it’s exponential.
"""

transistors = int(25000000000)
years = int(10)

transistors = transistors * (2 ** (years // 2))
print(int(transistors))