
import unittest
from services import calculate_grade


class TestCalculateGrade(unittest.TestCase):

    def test_normal_marks(self):
        self.assertEqual(calculate_grade(85), "A")
        self.assertEqual(calculate_grade(75), "B")
        self.assertEqual(calculate_grade(65), "C")
        self.assertEqual(calculate_grade(55), "D")
        self.assertEqual(calculate_grade(40), "F")

    def test_boundary_marks(self):
        self.assertEqual(calculate_grade(80), "A")
        self.assertEqual(calculate_grade(70), "B")
        self.assertEqual(calculate_grade(60), "C")
        self.assertEqual(calculate_grade(50), "D")
        self.assertEqual(calculate_grade(0), "F")
        self.assertEqual(calculate_grade(100), "A")

    def test_invalid_marks(self):
        with self.assertRaises(ValueError):
            calculate_grade(-1)

        with self.assertRaises(ValueError):
            calculate_grade(101)

        with self.assertRaises(ValueError):
            calculate_grade("abc")


if __name__ == "__main__":
    unittest.main()
