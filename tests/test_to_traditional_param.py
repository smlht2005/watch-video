"""to_traditional keeps 參數 (OpenCC s2twp would turn 参数/參數 into 引數)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import watch_archive as wa  # noqa: E402


class Param(unittest.TestCase):
    def test_simplified_and_traditional_param_stay_param(self):
        self.assertEqual(wa.to_traditional("每个参数的用法"), "每個參數的用法")
        self.assertEqual(wa.to_traditional("每個參數的用法"), "每個參數的用法")

    def test_other_text_still_converted(self):
        self.assertEqual(wa.to_traditional("软件 参数 内存"), "軟體 參數 記憶體")

    def test_type_and_object_stay_everyday_words(self):
        self.assertEqual(wa.to_traditional("另一种类型的对象"), "另一種類型的對象")

    def test_bushi_is_not_turned_into_the_bu_variant(self):
        self.assertEqual(wa.to_traditional("布施行善"), "布施行善")
        self.assertEqual(wa.to_traditional("修布施的功德"), "修布施的功德")


if __name__ == "__main__":
    unittest.main()
