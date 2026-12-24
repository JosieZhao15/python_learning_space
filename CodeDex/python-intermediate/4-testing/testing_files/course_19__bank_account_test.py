import unittest
import course_19__bank_account as bank_account

initial_balance = bank_account.first_deposit
print(f'Initial Balance: {initial_balance}')

class TestBankAccount(unittest.TestCase):

    def setUp(self):
        self.amount = bank_account.account

    def tearDown(self):
        return print('Clean after tests')

    def test_initial_balance(self):
        self.assertEqual(initial_balance, 100)

    def test_deposit_positive_amount(self):
        balance = self.amount.deposit(50)
        expected_balance = initial_balance + 50
        self.assertEqual(balance, expected_balance)

    def test_deposit_zero_amount(self):
        with self.assertRaises(ValueError):
            self.amount.deposit(0)


if __name__ == '__main__':
    unittest.main()