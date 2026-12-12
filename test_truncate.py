import unittest
from truncate import norm, truncate


class TruncateTest(unittest.TestCase):
    def test_prefix_and_norm(self):
        rows = truncate([[3.0, 4.0, 9.0]], 2)
        self.assertEqual(rows, [[3.0, 4.0]])
        self.assertEqual(norm(rows[0]), 5.0)

    def test_rejects_short_row(self):
        with self.assertRaises(ValueError):
            truncate([[1.0]], 2)


if __name__ == "__main__":
    unittest.main()
