
import unittest

from services import calculate_grade


class GradeTests(unittest.TestCase):

    def test_normal_values(self):

        self.assertEqual(calculate_grade(95), "A")
        self.assertEqual(calculate_grade(85), "B")
        self.assertEqual(calculate_grade(75), "C")
        self.assertEqual(calculate_grade(65), "D")
        self.assertEqual(calculate_grade(45), "F")


    def test_boundary_values(self):

        self.assertEqual(calculate_grade(100), "A")
        self.assertEqual(calculate_grade(90), "A")
        self.assertEqual(calculate_grade(80), "B")
        self.assertEqual(calculate_grade(70), "C")
        self.assertEqual(calculate_grade(60), "D")
        self.assertEqual(calculate_grade(0), "F")


    def test_invalid_values(self):

        invalid_values = [-1, 101, "hello", None, True]

        for value in invalid_values:

            with self.subTest(value=value):

                with self.assertRaises(ValueError):

                    calculate_grade(value)


if __name__ == "__main__":

    unittest.main()
