import unittest
import course_20__coffee_menu as menu

class TestCoffeeMenu(unittest.TestCase):

    def setUp(self):
        self.coffee_menu = menu.CoffeeMenu()

    def tearDown(self):
        return print('Clean after tests')

    def test_get_price_existing_item(self):
        price = self.coffee_menu.get_price('espresso')
        self.assertEqual(price, 2.50)

    def test_get_price_non_existing_item(self):
        with self.assertRaises(KeyError):
            self.coffee_menu.get_price('milk')

    def test_add_item(self):
        self.coffee_menu.add_item('hot chocolate', 2)
        self.assertEqual(self.coffee_menu.menu['hot chocolate'], 2)

if __name__ == '__main__':
    unittest.main()