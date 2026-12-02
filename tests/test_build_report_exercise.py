"""動作類影片的報告呈現：開場／結語不編號（slides[].kind）、每段固定欄位（slides[].cues）、安全提醒。"""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import build_report  # noqa: E402
import obsidian_export  # noqa: E402


def headings(lines):
    return [l[4:] for l in lines if l.startswith("### ")]


def meta_with(slides, **extra):
    return dict({"title": "t", "url": "u", "platform": "Facebook", "duration": "01:00", "slides": slides}, **extra)


class IntroOutroKind(unittest.TestCase):
    def test_intro_and_outro_are_not_numbered_and_the_rest_count_from_one(self):
        meta = meta_with([
            {"start": "00:00", "frame": "a.jpg", "title": "為什麼要伸展", "kind": "intro"},
            {"start": "00:10", "frame": "b.jpg", "title": "貓牛式"},
            {"start": "00:20", "frame": "c.jpg", "title": "嬰兒式"},
            {"start": "00:50", "frame": "d.jpg", "title": "每天做", "kind": "outro"},
        ], section_label="動作")
        self.assertEqual(headings(build_report.slide_blocks(meta, [])), [
            "開場：為什麼要伸展（00:00–00:10）", "動作 1：貓牛式（00:10–00:20）",
            "動作 2：嬰兒式（00:20–00:50）", "結語：每天做（00:50–01:00）"])

    def test_kind_without_title(self):
        meta = meta_with([{"start": "00:00", "kind": "intro"}, {"start": "00:05", "title": "甲"}])
        self.assertEqual(headings(build_report.slide_blocks(meta, [])), ["開場（00:00–00:05）", "主題 1：甲（00:05–01:00）"])

    def test_without_kind_headings_are_unchanged(self):
        meta = meta_with([{"start": "00:00", "title": "甲"}, {"start": "00:30", "title": "乙"}])
        self.assertEqual(headings(build_report.slide_blocks(meta, [])), ["主題 1：甲（00:00–00:30）", "主題 2：乙（00:30–01:00）"])

    def test_carousel_keeps_page_numbers(self):
        meta = meta_with([{"start": "00:01", "title": "封面", "kind": "intro"}, {"start": "00:02", "title": "內頁"}],
                         media_type="carousel")
        self.assertEqual(headings(build_report.slide_blocks(meta, [])), ["第 1 頁：封面", "第 2 頁：內頁"])

    def test_obsidian_anchor_follows_the_unnumbered_heading(self):
        meta = meta_with([{"start": "00:00", "frame": "a.jpg", "title": "暖身", "kind": "intro"},
                          {"start": "00:10", "frame": "b.jpg", "title": "貓牛式"}], section_label="動作")
        anchors = obsidian_export.section_anchors(meta, [], [])
        self.assertEqual(anchors, [(0, "開場：暖身（00:00–00:10）"), (10, "動作 1：貓牛式（00:10–01:00）")])


class Cues(unittest.TestCase):
    def test_cues_render_in_order_after_the_note(self):
        meta = meta_with([{"start": "00:00", "title": "貓牛式", "note": "活動脊椎。",
                           "cues": {"起始姿勢": "四足跪姿", "動作要領": "吸氣抬頭塌腰", "呼吸": "影片未說明"}}])
        lines = build_report.slide_blocks(meta, [])
        i = lines.index("**重點：** 活動脊椎。")
        self.assertEqual(lines[i + 1:i + 6], ["", "- **起始姿勢：** 四足跪姿", "- **動作要領：** 吸氣抬頭塌腰",
                                              "- **呼吸：** 影片未說明", ""])

    def test_no_cues_no_list(self):
        meta = meta_with([{"start": "00:00", "title": "甲", "note": "說明。"}])
        self.assertFalse([l for l in build_report.slide_blocks(meta, []) if l.startswith("- **")])


class SafetyNotice(unittest.TestCase):
    def build(self, meta):
        with tempfile.TemporaryDirectory() as t:
            return build_report.build_md(Path(t), meta, "# 摘要\n\n內容", [], [])

    def test_exercise_report_has_the_notice_before_the_summary(self):
        md = self.build(meta_with([], video_type="exercise"))
        self.assertIn(build_report.EXERCISE_NOTICE, md)
        self.assertLess(md.index(build_report.EXERCISE_NOTICE), md.index("## 摘要與名詞說明"))

    def test_other_reports_have_no_notice(self):
        self.assertNotIn(build_report.EXERCISE_NOTICE, self.build(meta_with([])))
        self.assertNotIn(build_report.EXERCISE_NOTICE, self.build(meta_with([], video_type="lecture")))

    def test_obsidian_video_note_has_the_notice_only_for_exercise(self):
        for vt, expected in (("exercise", True), ("", False)):
            with tempfile.TemporaryDirectory() as t:
                dest, vault = Path(t) / "健身" / "v_2026-12-02_Facebook__abc", Path(t) / "vault"
                dest.mkdir(parents=True)
                meta = meta_with([], video_type=vt, video_id="abc", category="養生健身/伸展肌力")
                (dest / "meta.json").write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")
                note = obsidian_export.export(dest, vault)[0].read_text(encoding="utf-8")
                self.assertEqual(build_report.EXERCISE_NOTICE in note, expected, vt)
                if expected:
                    self.assertLess(note.index("# t"), note.index(build_report.EXERCISE_NOTICE))


if __name__ == "__main__":
    unittest.main()
