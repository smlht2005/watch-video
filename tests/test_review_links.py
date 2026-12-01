"""waitConfirm lines of scripts/review_links.py. Run: python3 -m unittest discover -s tests -v"""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import review_links as rl  # noqa: E402


class WaitConfirmLines(unittest.TestCase):
    def test_no_folder_prints_nothing(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(rl.wait_confirm_lines(Path(tmp)), [])

    def test_index_gives_absolute_local_path_and_github_note(self):
        with tempfile.TemporaryDirectory() as tmp:
            wc = Path(tmp) / "waitConfirm"
            wc.mkdir()
            (wc / "index.md").write_text("x", encoding="utf-8")
            lines = rl.wait_confirm_lines(Path(tmp))
            index = (wc / "index.md").resolve()
        self.assertEqual(lines[0], f"待確認音檔（本機）: {index}")
        self.assertTrue(Path(lines[0].split(": ", 1)[1]).is_absolute())
        self.assertNotIn("file://", lines[0])
        self.assertIn("GitHub 上看不到", lines[1])

    def test_folder_without_index_warns_and_gives_no_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            (Path(tmp) / "waitConfirm").mkdir()
            lines = rl.wait_confirm_lines(Path(tmp))
        self.assertEqual(len(lines), 1)
        self.assertTrue(lines[0].startswith("WARNING:"))
        self.assertNotIn("待確認音檔（本機）", lines[0])


class Gitignore(unittest.TestCase):
    def test_wait_confirm_files_are_ignored(self):
        root = Path(__file__).resolve().parent.parent
        for name in ("index.md", "01_00-05_x.mp3", "01_00-05_x.jpg"):
            path = f"watch-output/佛學/某影片/waitConfirm/{name}"
            run = subprocess.run(["git", "check-ignore", "-q", path], cwd=root)
            self.assertEqual(run.returncode, 0, f"{path} should be gitignored")


class FixedOrder(unittest.TestCase):
    """報告連結永遠第一個（2026-12-01 修正：以前依檔名排序，標題首字不同，報告的位置每次都不一樣，被 sed／head 截掉就消失）。"""

    OTHERS = ["knowledge.md", "mindmap.md", "mindmap.png", "summary.md", "meta.json", "transcript.md"]

    def labels(self, names):
        return [label for label, _ in rl.labelled_files(iter(names))]  # an iterator on purpose

    def test_report_is_first_whatever_the_title_starts_with(self):
        for title in ("0050-每月買", "Padmasana-is-not", "放量上漲容易回調", "a-lowercase", "~odd"):
            names = self.OTHERS + [f"{title}_2026-11-26_TikTok__123_report.md"]
            self.assertEqual(self.labels(names)[0], "報告（report.md）", title)

    def test_fixed_labels_and_order(self):
        names = self.OTHERS + ["中文標題_2026-11-26_TikTok__1_report.md", "中文標題_2026-11-26_TikTok__1_report.docx", "transcript.zh.md", "supplement.md"]
        self.assertEqual(self.labels(names), [
            "報告（report.md）", "報告（report.docx）", "摘要（summary.md）", "校正記錄（meta.json 的 known_asr_errors）", "中譯（transcript.zh.md）", "補充資料（supplement.md）",
            "思維導圖（mindmap.md）", "思維導圖（mindmap.png）", "知識點候選（knowledge.md）"])

    def test_unrelated_files_are_dropped(self):
        self.assertEqual(self.labels(["transcript.md", "transcript.raw.md", "frames.json"]), [])

    def test_build_links_accepts_label_pairs(self):
        links = rl.build_links("o/r", "br", "dir", [("報告（report.md）", "x_report.md")])
        self.assertEqual(links[1][0], "報告（report.md）")
        self.assertTrue(links[1][1].endswith("/dir/x_report.md"))


class ReplyBlock(unittest.TestCase):
    def test_fixed_sections_in_fixed_order_and_report_first(self):
        links = rl.build_links("o/r", "br", "dir", [("報告（report.md）", "x_report.md"), ("摘要（summary.md）", "summary.md")])
        out = rl.reply_block(links, [], ["知識點候選（請用編號回覆）：", "  1. A"], "br")
        heads = [l for l in out.splitlines() if l.startswith("## ")]
        self.assertEqual(heads, ["## 這次做了什麼", "## 連結", "## 知識點候選", "## 存疑校正（known_asr_errors；連結見上方「校正記錄」）", "## 需要你確認的判斷", "## 目前狀態"])
        self.assertLess(out.index("[報告（report.md）]"), out.index("[摘要（summary.md）]"))
        self.assertIn("  1. A", out)
        self.assertIn("不開 PR、不 merge", out)

    def test_no_candidates_says_so(self):
        self.assertIn("（無候選", rl.reply_block([("資料夾", "u")], [], [], "br"))

class RefAndCompare(unittest.TestCase):
    def test_no_compare_link_when_pointing_at_main(self):
        self.assertFalse(any("compare" in url for _, url in rl.build_links("o/r", "main", "dir", [])))

    def test_compare_link_kept_for_a_feature_branch(self):
        self.assertTrue(any(url.endswith("compare/main...br") for _, url in rl.build_links("o/r", "br", "dir", [])))


class SuspectedLines(unittest.TestCase):
    def test_lists_only_suspected(self):
        import json, tempfile
        with tempfile.TemporaryDirectory() as tmp:
            Path(tmp, "meta.json").write_text(json.dumps({"known_asr_errors": [
                {"time": "00:05", "heard": "甲", "expected": "乙", "status": "confirmed", "note": "x"},
                {"time": "01:16", "heard": "丙", "expected": "丁", "status": "suspected", "note": "字幕未核對"}]}), encoding="utf-8")
            self.assertEqual(rl.suspected_lines(Path(tmp)), ["  - 01:16｜丙 → 丁｜字幕未核對"])

    def test_missing_or_bad_meta_is_empty(self):
        import tempfile
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(rl.suspected_lines(Path(tmp)), [])

    def test_reply_block_shows_suspected_or_none(self):
        self.assertIn("（無存疑項目）", rl.reply_block([("資料夾", "u")], [], [], "br"))
        self.assertIn("  - 01:16｜丙 → 丁", rl.reply_block([("資料夾", "u")], [], [], "br", ["  - 01:16｜丙 → 丁｜x"]))


if __name__ == "__main__":
    unittest.main()
