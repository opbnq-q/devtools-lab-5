
import unittest
from rectangle import square


class TestRectangleSquare(unittest.TestCase):
    def test_positive_integers(self):
        self.assertEqual(square(3, 4), 12)
        self.assertEqual(square(5, 5), 25)

    def test_zero_values(self):
        self.assertEqual(square(0, 5), 0)
        self.assertEqual(square(5, 0), 0)
        self.assertEqual(square(0, 0), 0)

    def test_floats(self):
        self.assertAlmostEqual(square(2.5, 4.0), 10.0)
        self.assertAlmostEqual(square(1.1, 2.2), 2.42)

    def test_negative_numbers(self):
        self.assertEqual(square(-3, 4), -12)
        self.assertEqual(square(-3, -4), 12)

    def test_invalid_types(self):
        with self.assertRaises(TypeError):
            square("3", "4")
        with self.assertRaises(TypeError):
            square(None, 5)



