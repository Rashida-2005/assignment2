import unittest
from datetime import datetime

from utils import (
    sum_numbers,
    create_user,
    filter_adults,
    find_in_list,
    parse_json,
    approximate_division
)

TEST_DATE = datetime(2023, 10, 27, 10, 0, 0)

def mock_create_user(name, age):
    return {
        "name": name,
        "age": age,
        "created_at": TEST_DATE
    }

import utils
utils.create_user = mock_create_user


class TestUtils(unittest.TestCase):
    
    def test_sum_numbers_exact_value(self):
        self.assertEqual(sum_numbers(5, 5), 10)
        
    def test_sum_numbers_incorrect_value_failing(self):
        with self.assertRaises(AssertionError):
            self.assertEqual(sum_numbers(5, 5), 11)

    def test_create_user_object_equality(self):
        expected_user = {
            "name": "Zoe",
            "age": 25,
            "created_at": TEST_DATE
        }
        self.assertDictEqual(mock_create_user("Zoe", 25), expected_user)

    def test_create_user_object_difference_failing(self):
        different_user = {
            "name": "Zoe",
            "age": 26,
            "created_at": TEST_DATE
        }
        with self.assertRaises(AssertionError):
            self.assertDictEqual(mock_create_user("Zoe", 25), different_user)

    def test_sum_numbers_identity(self):
        self.assertIs(sum_numbers(1, 1), 2)

    def test_negation_not_equal(self):
        self.assertNotEqual(sum_numbers(1, 1), 4)
        
    def test_negation_not_equal_failing(self):
        with self.assertRaises(AssertionError):
            self.assertNotEqual(sum_numbers(1, 1), 2)

    def test_negation_not_in_list(self):
        self.assertNotIn(99, [1, 2, 3])

    def test_negation_not_in_list_failing(self):
        with self.assertRaises(AssertionError):
            self.assertNotIn('a', "banana")

    def test_truthiness_is_none(self):
        self.assertIsNone(None)
        
    def test_truthiness_is_none_failing(self):
        with self.assertRaises(AssertionError):
            self.assertIsNone(0)

    def test_truthiness_is_not_none(self):
        self.assertIsNotNone("A non-None string")
        
    def test_truthiness_is_not_none_failing(self):
        with self.assertRaises(AssertionError):
            self.assertIsNotNone(None)

    def test_truthiness_true(self):
        self.assertTrue(find_in_list([10, 20], 20))
        
    def test_truthiness_false(self):
        self.assertFalse(find_in_list([10, 20], 30))

    def test_truthiness_true_failing(self):
        with self.assertRaises(AssertionError):
            self.assertTrue(find_in_list([1, 2], 3))

    def test_number_greater_than(self):
        self.assertGreater(sum_numbers(10, 1), 10)
        
    def test_number_greater_than_failing(self):
        with self.assertRaises(AssertionError):
            self.assertGreater(sum_numbers(5, 5), 10)

    def test_number_less_than_or_equal(self):
        self.assertLessEqual(approximate_division(10, 2), 5)
        
    def test_number_less_than_or_equal_failing(self):
        with self.assertRaises(AssertionError):
            self.assertLessEqual(approximate_division(12, 2), 5)

    def test_number_approximate_equal(self):
        self.assertAlmostEqual(approximate_division(10, 3), 3.33333333, places=8)

    def test_string_match_regex(self):
        self.assertRegex("The quick brown fox", r"brown")
        
    def test_string_match_regex_failing(self):
        with self.assertRaises(AssertionError):
            self.assertRegex("The quick brown fox", r"zebra")

    def test_string_not_match_regex(self):
        self.assertNotRegex("The quick brown fox", r"[0-9]")
        
    def test_string_not_match_regex_failing(self):
        with self.assertRaises(AssertionError):
            self.assertNotRegex("The quick brown fox 123", r"[0-9]")

    def test_iterable_contains(self):
        users = ["Liam", "Olivia", "Noah"]
        self.assertIn("Olivia", users)
        
    def test_iterable_not_contains(self):
        users = ["Liam", "Olivia", "Noah"]
        self.assertNotIn("Mia", users)
        
    def test_iterable_contains_failing(self):
        with self.assertRaises(AssertionError):
            self.assertIn("Kai", ["A", "B", "C"])

    def test_filter_adults_list_content(self):
        input_users = [
            {"name": "Chloe", "age": 20},
            {"name": "Leo", "age": 15},
            {"name": "Ava", "age": 30}
        ]
        expected_adults = [
            {"name": "Chloe", "age": 20},
            {"name": "Ava", "age": 30}
        ]
        self.assertListEqual(filter_adults(input_users), expected_adults)

    def test_parse_json_throws_exception(self):
        with self.assertRaises(ValueError):
            parse_json("")
            
    def test_parse_json_throws_exception_message(self):
        with self.assertRaisesRegex(ValueError, r"No JSON string provided"):
            parse_json("")
            
    def test_parse_json_no_exception_failing(self):
        with self.assertRaises(AssertionError):
            with self.assertRaises(ValueError):
                parse_json('{"key": "value"}')


if __name__ == '__main__':
    unittest.main()