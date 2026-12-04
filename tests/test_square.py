import unittest
import square


class SquareTestCase(unittest.TestCase):
    def test_area(self):
        res = square.area(5)
        self.assertEqual(res, 25)

    def test_zero_area(self):
        res = square.area(0)
        self.assertEqual(res, 0)

    def test_perimeter(self):
        res = square.perimeter(5)
        self.assertEqual(res, 20)

    def test_zero_perimeter(self):
        res = square.perimeter(0)
        self.assertEqual(res, 0)

    def test_not_supported_type_perimeter(self):
        with self.assertRaises(Exception):
            res = square.perimeter("")

    def test_negative_perimeter(self):
        res = square.perimeter(-1)
        self.assertRaises(Exception)

    def test_not_supported_type_area(self):
        with self.assertRaises(Exception):
            res = square.area("")

    def test_negative_area(self):
        with self.assertRaises(Exception):
            res = square.area(-1)


if __name__ == '__main__':
    unittest.main()
