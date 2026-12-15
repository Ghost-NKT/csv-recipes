import unittest
from recipe import solve

class Mapping(unittest.TestCase):
    def test_trim_and_dedupe(self):
        self.assertEqual(solve("SKU,UnitPrice\n 001 ,4.25\n001,4.25\n"), [{"item_id":"001","price":"4.25"}])

    def test_reordered_quoted(self):
        self.assertEqual(solve('UnitPrice,SKU\n0,"AB,CD"\n'), [{"item_id":"AB,CD","price":"0"}])

    def test_header_only(self):
        self.assertEqual(solve("SKU,UnitPrice\n"), [])

    def test_invalid(self):
        for value in ("SKU\nA\n","SKU,SKU,UnitPrice\nA,B,C\n","SKU,UnitPrice\nX\n"):
            with self.assertRaises(ValueError):
                solve(value)
