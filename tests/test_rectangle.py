import unittest
import rectangle


class RectangleTestCase(unittest.TestCase):
    def test_zero_mul(self):
        res = rectangle.area(10, 0)
        self.assertEqual(res, 0)

    def test_square_mul(self):
        res = rectangle.area(10, 10)
        self.assertEqual(res, 100)

    def test_perimeter(self):
        res = rectangle.perimeter(10, 5)
        self.assertEqual(res, 30)

    def test_zero_perimeter(self):
        res = rectangle.perimeter(0, 0)
        self.assertEqual(res, 0)

    def test_not_supported_type_perimeter(self):
        with self.assertRaises(Exception):
            res = rectangle.perimeter("", "")

    def test_negative_perimeter(self):
        res = rectangle.perimeter(-1, -1)
        self.assertRaises(Exception)

    def test_not_supported_type_area(self):
        with self.assertRaises(Exception):
            res = rectangle.area("", "")

    def test_negative_area(self):
        with self.assertRaises(Exception):
            res = rectangle.area(-1, -1)

if __name__ == '__main__':
    unittest.main()
