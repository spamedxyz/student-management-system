import unittest

class TestCIDemo(unittest.TestCase):
    def test_intentional_failure(self):
        self.assertEqual("A", "F")

if __name__ == "__main__":
    unittest.main()
