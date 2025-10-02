import unittest

from app.algorithms import first_algorithm, second_algorithm


class TestFirstAlgorithm(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(first_algorithm([]), [])

    def test_single_num(self):
        self.assertEqual(first_algorithm([7]), [7])

    def test_multiple_nums(self):
        self.assertEqual(first_algorithm([3, 1, 4, 1, 5, 9]), [1, 1, 3, 4, 5, 9])
    
    def test_multiple_another_nums(self):
        self.assertEqual(first_algorithm([7, 3, 9, 11, 12]), [3, 7, 9, 11, 12])


class TestSecondAlgorithm(unittest.TestCase):
    def test_zero_and_one_and_two(self):
        self.assertEqual(second_algorithm(0), [])
        self.assertEqual(second_algorithm(1), [0])
        self.assertEqual(second_algorithm(2), [0, 1])

    def test_others(self):
        self.assertEqual(second_algorithm(4), [0, 1, 1, 2])
        self.assertEqual(second_algorithm(8), [0, 1, 1, 2, 3, 5, 8, 13])


if __name__ == "__main__":
    unittest.main()