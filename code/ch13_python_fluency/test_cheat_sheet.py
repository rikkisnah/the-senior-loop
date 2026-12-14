"""Runs every block of asserts in cheat_sheet.py."""
import unittest

import cheat_sheet


class CheatSheetTests(unittest.TestCase):
    def test_every_block_holds(self):
        for check in cheat_sheet.ALL:
            with self.subTest(block=check.__name__):
                check()


if __name__ == "__main__":
    unittest.main()
