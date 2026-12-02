"""動作類影片自動判定：exercise_categories → video_type／section_label／SOP。"""
import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import watch_archive as wa  # noqa: E402


class ExerciseCategories(unittest.TestCase):
    def test_repo_lists_yangsheng_and_swimming(self):
        self.assertEqual(wa.load_exercise_categories(), ["養生健身", "游泳"])

    def test_missing_key_or_file_is_an_empty_list(self):
        with tempfile.TemporaryDirectory() as t:
            with mock.patch.dict(os.environ, {"WATCH_GLOSSARY_DIR": t}):
                self.assertEqual(wa.load_exercise_categories(), [])
                (Path(t) / "categories.json").write_text(json.dumps({"categories": ["AI"]}), encoding="utf-8")
                self.assertEqual(wa.load_exercise_categories(), [])
                self.assertEqual(wa.resolve_video_type("養生健身", ""), "")


class ResolveVideoType(unittest.TestCase):
    EX = ["養生健身", "游泳"]

    def test_exercise_categories_and_their_children(self):
        for c in ("養生健身", "養生健身/伸展肌力", "養生健身/呼吸", "養生健身/登山", "游泳", "游泳/自由式"):
            self.assertEqual(wa.resolve_video_type(c, "", self.EX), "exercise", c)

    def test_other_categories_and_lookalikes(self):
        for c in ("身心生活", "AI", "養生健身X", "游泳池/x", "", "未分類"):
            self.assertEqual(wa.resolve_video_type(c, "", self.EX), "", c)

    def test_remembered_value_wins(self):
        for v in ("lecture", "tutorial", "general", "exercise"):
            self.assertEqual(wa.resolve_video_type("養生健身/伸展肌力", v, self.EX), v)
        self.assertEqual(wa.resolve_video_type("AI", "exercise", self.EX), "exercise")


class SectionLabel(unittest.TestCase):
    def test_exercise_gets_dong_zuo_unless_already_set(self):
        self.assertEqual(wa.resolve_section_label("exercise", ""), "動作")
        self.assertEqual(wa.resolve_section_label("exercise", "投影片"), "投影片")
        self.assertEqual(wa.resolve_section_label("", ""), "")
        self.assertEqual(wa.resolve_section_label("lecture", "投影片"), "投影片")


class SopForExercise(unittest.TestCase):
    def test_exercise_defaults_to_off(self):
        self.assertEqual(wa.resolve_sop_mode(False, False, "", "exercise"), "off")
        self.assertEqual(wa.resolve_sop_mode(False, False, "auto", "exercise"), "off")

    def test_flags_and_remembered_on_still_win(self):
        self.assertEqual(wa.resolve_sop_mode(True, False, "", "exercise"), "on")
        self.assertEqual(wa.resolve_sop_mode(False, False, "on", "exercise"), "on")

    def test_others_unchanged(self):
        self.assertEqual(wa.resolve_sop_mode(False, False, "", ""), "auto")
        self.assertEqual(wa.resolve_sop_mode(False, False, "", "tutorial"), "auto")


if __name__ == "__main__":
    unittest.main()
