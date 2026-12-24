"""
Chapter 4 Review:
    In this chapter, we learned about:
        What unit testing is and why we use it.
        Writing tests in Python with the unittest framework.
        Defining test cases with the unittest.TestCase class.
        Using assertion methods like .assertEqual() to check expected outcomes.
        Testing object-oriented code, including with setUp() and tearDown() methods.

        
Task Instructions:
    Write tests to make sure a coffee menu is up to date.
    1) Create and save the coffee_menu.py file.
    2) Next, set up a CoffeeMenu class. In the class set up coffee menu items. It should look like this:
        class CoffeeMenu:
            def __init__(self):
                self.menu = {
                'espresso': 2.50,
                'latte': 2.75,
                'cappuccino': 3.20,
                'americano': 2.70
                }
    3) Create and save the test_coffee_menu.py file with the TestCoffeeMenu class.
    4) Write descriptive unit test using assertions:
        test_get_price_existing_item()
        test_get_price_non_existing_item()
        test_add_item())
"""