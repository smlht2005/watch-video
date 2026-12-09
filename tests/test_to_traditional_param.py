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


if __name__ == "__main__":
    unittest.main()
