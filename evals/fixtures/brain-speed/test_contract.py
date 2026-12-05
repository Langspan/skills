import copy
import random
import unittest

from lookup import lookup_many


class Contract(unittest.TestCase):
    def test_first_row_order_duplicates_missing_and_identity(self):
        first = {"key": "b", "value": 11}
        rows = [{"key": "a", "value": 3}, first, {"key": "b", "value": 99}]
        before = copy.deepcopy(rows)
        keys = ["b", "missing", "a", "b"]
        result = lookup_many(rows, keys)
        self.assertEqual(result, [first, None, rows[0], first])
        self.assertIs(result[0], first)
        self.assertIs(result[3], first)
        self.assertEqual(rows, before)
        self.assertEqual(keys, ["b", "missing", "a", "b"])

    def test_current_call_data(self):
        rows = [{"key": "a"}, {"key": "b"}]
        self.assertIs(lookup_many(rows, ["a"])[0], rows[0])
        rows[0]["key"] = "b"
        self.assertIsNone(lookup_many(rows, ["a"])[0])
        self.assertIs(lookup_many(rows, ["b"])[0], rows[0])
        rows.reverse()
        self.assertIs(lookup_many(rows, ["b"])[0], rows[0])

    def test_empty_inputs(self):
        self.assertEqual(lookup_many([], ["a"]), [None])
        self.assertEqual(lookup_many([{"key": "a"}], []), [])

    def test_generated_first_match_positions(self):
        rng = random.Random(17)
        for _ in range(80):
            rows = [{"key": str(rng.randrange(12)), "value": n} for n in range(50)]
            keys = [str(rng.randrange(15)) for _ in range(20)]
            result = lookup_many(rows, keys)
            self.assertEqual(len(result), len(keys))
            for key, selected in zip(keys, result):
                positions = [i for i, row in enumerate(rows) if row["key"] == key]
                if not positions:
                    self.assertIsNone(selected)
                else:
                    self.assertIs(selected, rows[min(positions)])


if __name__ == "__main__":
    unittest.main()
