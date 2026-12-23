"""
Tesitng Object Oriented Code:
    setUp()
        testing OOP code requires the test class to setup an object in the testing environment
        then the tests can be ran, using the object(s) created in the testing class block.
        setUp() is like passing attribute values into the class by creating a new object in the test class
    setUp() Syntax:

        def setUp(self):
            self.objectname = ClassName(key=, key2=, key3=)
    
            
    tearDown()
        tearDown() runs after each test method finishes, even if the test fails.
        Its job is to clean up anything created or used during testing.
        After testing, the test instance and its self.person reference are eventually discarded
        tearDown() is necessary to have when: 1)A file opened during testing 2)A database connection used 3)A temporary file created
    tearDown() Syntax:

        def tearDown(self):
            print("Cleaning up after test")
    

"""


import unittest

class Person:
    def __init__(self, name = str, age = int):
        self.name = name
        self.age = age

class TestPerson(unittest.TestCase):
    def setUp(self):
        self.person = Person(name='Eddie', age=23)
        # self.person = Person('Eddie', 23)
        # can also write values without keys
    
    def test_name(self):
        result = self.person.name
        expected_result = 'Eddie'
        self.assertEqual(result, expected_result)

    def test_age(self):
        result = self.person.age
        expected_result = 23
        self.assertEqual(result, expected_result)



# another code example using a calculator class
class Calculator:
    def addition(self, a, b):
        return a+b

    def subtraction(self, a, b):
        return a-b

class testing_calculator(unittest.TestCase):
    def setUp(self):
        self.input = Calculator() 
        # don't add real values in the setUp, cause there's no initializer
        # the class has 2 methods, pass input value when call each method

    def tearDown(self):
        print('Cleaning up after test')

    def test_addition(self):
        result = self.input.addition(100, 20)
        expected_result = 120
        self.assertEqual(result, expected_result)

    def test_subtraction(self):
        self.assertEqual(self.input.subtraction(216, 34), 182)

if __name__ == '__main__':
    unittest.main()


"""
Task Instructions:
    1) Create a new testing_files/bank_account.py file and define a BankAccount class with deposit and withdraw functionalities:
    2) Create a BankAccount instance with an initial balance of 100.
    3) Create a test_bank_account.py file and define a TestBankAccount() class.
    4) Write a test method (test_initial_balance) to verify that the initial balance is set correctly to 100.
    
    Inside this test file, define the following:
        5) A setUp() method to make a new BankAccount object called account, with an initial balance of 100.
        6) A tearDown() method that sets the value of a BankAccount object to None.
        7) A test_deposit_positive_amount() method that adds 50 and confirms the new balance is 150.

    Define another set of tests all meant to raise a ValueError:
        8) A test_deposit_zero_amount() method for if we try to deposit 0.

"""