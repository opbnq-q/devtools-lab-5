import unittest
import triangle


class TriangleTestCase(unittest.TestCase):
    def test_area(self):
        res = triangle.area(4, 5)
        self.assertEqual(res, 10.0)

    def test_zero_area(self):
        res = triangle.area(0, 5)
        self.assertEqual(res, 0.0)

    def test_perimeter(self):
        res = triangle.perimeter(3, 4, 5)
        self.assertEqual(res, 12)

    def test_zero_perimeter(self):
        res = triangle.perimeter(0, 0, 0)
        self.assertEqual(res, 0)

    def test_not_supported_type_perimeter(self):
        with self.assertRaises(Exception):
            res = triangle.perimeter("", "", "")

    def test_negative_perimeter(self):
        res = triangle.perimeter(-1, -1, -1)
        self.assertRaises(Exception)

    def test_not_supported_type_area(self):
        with self.assertRaises(Exception):
            res = triangle.area("", "")

    def test_negative_area(self):
        with self.assertRaises(Exception):
            res = triangle.area(-1, -1)


if __name__ == '__main__':
    unittest.main()
