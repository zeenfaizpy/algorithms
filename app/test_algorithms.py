import unittest

from .algorithms import first_algorithm


class TestFirstAlgorithm(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(first_algorithm([]), [])

    def test_single_num(self):
        self.assertEqual(first_algorithm([7]), [7])

    def test_multiple_nums(self):
        self.assertEqual(first_algorithm([3, 1, 4, 1, 5, 9]), [1, 1, 3, 4, 5, 9])


if __name__ == "__main__":
    unittest.main()