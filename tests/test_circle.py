import unittest
import circle


class CircleTestCase(unittest.TestCase):
    def test_area(self):
        res = circle.area(3)
        self.assertAlmostEqual(res, 28.274333882308138)

    def test_zero_area(self):
        res = circle.area(0)
        self.assertEqual(res, 0)

    def test_perimeter(self):
        res = circle.perimeter(3)
        self.assertAlmostEqual(res, 18.84955592153876)

    def test_zero_perimeter(self):
        res = circle.perimeter(0)
        self.assertEqual(res, 0)

    def test_not_supported_type_perimeter(self):
        with self.assertRaises(Exception):
            res = circle.perimeter("")

    def test_negative_perimeter(self):
        res = circle.perimeter(-1)
        self.assertRaises(Exception)

    def test_not_supported_type_area(self):
        with self.assertRaises(Exception):
            res = circle.area("")

    def test_negative_area(self):
        with self.assertRaises(Exception):
            res = circle.area(-1)


if __name__ == '__main__':
    unittest.main()
