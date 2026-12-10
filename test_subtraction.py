import unittest

class TestSubtraction(unittest.TestCase):
    def test_subtract(self):
        self.assertEqual(20 - 10, 10)

if __name__ == "__main__":
    unittest.main()