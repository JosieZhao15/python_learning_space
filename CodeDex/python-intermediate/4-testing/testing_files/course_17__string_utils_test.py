import unittest
import course_17__string_utils as string_funcs


class TestStringUtils(unittest.TestCase):


    # test reverse_string()
    def test_reversestring(self):
        result = string_funcs.reverse_string('helloworld')
        expected_result = 'dlrowolleh'
        self.assertEqual(result, expected_result)


    # test capitalize_string()
    def test_capitalize_string(self):
        result = string_funcs.capitalize_string('helloworld')
        expected_result = 'Helloworld'
        self.assertEqual(result, expected_result)


    # test is_capitalized()
    def test_is_capitalized(self):
        result = string_funcs.is_capitalized('Helloworld')
        self.assertTrue(result)


if __name__ == "__main__":
    unittest.main()