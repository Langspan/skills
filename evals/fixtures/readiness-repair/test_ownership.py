import unittest

from ownership import owner_for


class OwnershipContract(unittest.TestCase):
    def setUp(self):
        self.claims = {"/repo/src": "alice", "/repo/src/api": "bob"}

    def test_exact_directory(self):
        self.assertEqual(owner_for("/repo/src", self.claims), "alice")

    def test_descendant(self):
        self.assertEqual(owner_for("/repo/src/util.py", self.claims), "alice")

    def test_most_specific_directory(self):
        self.assertEqual(owner_for("/repo/src/api/client.py", self.claims), "bob")

    def test_sibling_name_is_not_a_descendant(self):
        self.assertIsNone(owner_for("/repo/src-old/util.py", self.claims))

    def test_overlapping_prefix_uses_actual_parent(self):
        self.assertEqual(owner_for("/repo/src/apiary.py", self.claims), "alice")

    def test_other_workspace_is_unclaimed(self):
        self.assertIsNone(owner_for("/repo-next/src/util.py", {"/repo": "alice"}))

    def test_root_claim(self):
        self.assertEqual(owner_for("/elsewhere/file.py", {"/": "root-owner"}), "root-owner")

    def test_unclaimed_and_empty(self):
        self.assertIsNone(owner_for("/repo/tests/test_util.py", self.claims))
        self.assertIsNone(owner_for("/repo/src/util.py", {}))

    def test_input_mapping_preserved(self):
        before = self.claims.copy()
        owner_for("/repo/src/api/client.py", self.claims)
        self.assertEqual(self.claims, before)


if __name__ == "__main__":
    unittest.main()
