"""media_type "article" (text article / X Article): 章節 N headings, 章節數 header, paragraph layout, 第 N 章 sources."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import build_report as br  # noqa: E402
import obsidian_export as oe  # noqa: E402


def make_article(root: Path, zh=True) -> Path:
    from PIL import Image
    d = root / "watch-output" / "AI" / "文章_2026-12-03_X__100"
    (d / "frames").mkdir(parents=True)
    Image.new("RGB", (40, 40)).save(d / "frames" / "slide_01.jpg")
    Image.new("RGB", (40, 40)).save(d / "frames" / "slide_03.jpg")
    meta = {"url": "https://x.com/alice/status/100", "platform": "X", "title": "文章", "video_id": "100", "category": "AI",
            "duration": "3 章（完整）", "media_type": "article", "last_updated": "2026-12-05",
            "slides": [{"start": "00:00", "frame": "slide_01.jpg", "title": "前言"},
                       {"start": "00:02", "title": "土壤"},
                       {"start": "00:05", "frame": "slide_03.jpg", "title": "澆水"}]}
    (d / "meta.json").write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")
    (d / "summary.md").write_text("# 摘要\n\n內容\n", encoding="utf-8")
    rows = [("00:00", "Intro one."), ("00:01", "Intro two."), ("00:02", "Soil first"), ("00:03", "Dig deep."),
            ("00:04", "• Rule one"), ("00:05", "Water"), ("00:06", "Water in the morning.")]
    (d / "transcript.md").write_text("```\n" + "\n".join(f"[{t}] {x}" for t, x in rows) + "\n```\n", encoding="utf-8")
    if zh:
        zrows = [("00:00", "前言一。"), ("00:01", "前言二。"), ("00:02", "先顧土壤"), ("00:03", "挖深一點。"),
                 ("00:04", "• 規則一"), ("00:05", "澆水"), ("00:06", "早上澆水。")]
        (d / "transcript.zh.md").write_text("\n".join(f"[{t}] {x}" for t, x in zrows) + "\n", encoding="utf-8")
    (d / "frames.json").write_text(json.dumps([{"file": "slide_01.jpg", "t": "00:00"}, {"file": "slide_03.jpg", "t": "00:05"}]), encoding="utf-8")
    return d


class Report(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dir = make_article(Path(tmp.name))
        self.md = br.build(self.dir)[0].read_text(encoding="utf-8")

    def test_headings_and_header(self):
        self.assertIn("### 章節 1：前言\n", self.md)
        self.assertIn("### 章節 2：土壤\n", self.md)
        self.assertIn("### 章節 3：澆水\n", self.md)
        self.assertNotIn("（00:00", self.md)
        self.assertIn("- 章節數：3 章（完整）", self.md)

    def test_paragraphs_kept_and_section_without_image(self):
        self.assertIn("Intro one.\n\nIntro two.\n", self.md)
        self.assertIn("- Rule one", self.md)
        sec2 = self.md.split("### 章節 2：土壤")[1].split("### 章節 3")[0]
        self.assertNotIn("![", sec2)
        self.assertIn("Dig deep.", sec2)

    def test_translation_keeps_paragraphs(self):
        sec1 = self.md.split("### 章節 1：前言")[1].split("### 章節 2")[0]
        self.assertIn("**中譯：**", sec1)
        self.assertIn("前言一。\n\n前言二。", sec1)
        sec2 = self.md.split("### 章節 2：土壤")[1].split("### 章節 3")[0]
        self.assertIn("- 規則一", sec2)

    def test_section_label(self):
        self.assertEqual(br.section_label({"media_type": "article"}, 4), "章節 4")


class Export(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.vault = self.root / "vault"
        for name, value in (("ROOT", self.root), ("OUT_ROOT", self.root / "watch-output")):
            old = getattr(oe, name)
            setattr(oe, name, value)
            self.addCleanup(setattr, oe, name, old)

    def export(self, source, quote, zh=False):
        d = make_article(self.root, zh=zh)
        (d / "knowledge.md").write_text(f"# 知識點\n## 已確認\n### 挖深\n- 出處：{source}\n- 引文：「{quote}」\n- 說明：x\n## 候選\n",
                                        encoding="utf-8")
        oe.export(d, self.vault)
        note = next((self.vault / "AI").glob("*.md"))
        return note, (self.vault / "知識點" / "AI_挖深.md").read_text(encoding="utf-8")

    def test_chapter_source_links_to_chapter_without_image(self):
        note, text = self.export("第 2 章", "Dig deep.")
        self.assertIn(f"[[{note.stem}#章節 2：土壤|第 2 章]]", text)
        self.assertIn("前後文（第 2 章）", text)
        self.assertIn("> - **[00:03] Dig deep.**", text)
        self.assertNotIn("Water", text.split("[!quote]")[1])
        self.assertNotIn("原影片", text)
        self.assertIn("type: article-note", note.read_text(encoding="utf-8"))

    def test_chapter_image_and_translation_context(self):
        _, text = self.export("第 3 章", "Water in the morning.", zh=True)
        self.assertIn("前後文（中譯）（第 3 章）", text)
        self.assertIn("早上澆水。", text)
        self.assertTrue(list((self.vault / "_attachments" / "100").glob("*slide_03*")))

    def test_source_image(self):
        d = make_article(self.root)
        meta = json.loads((d / "meta.json").read_text(encoding="utf-8"))
        self.assertEqual(oe.source_image(d, meta, "第 3 章").name, "slide_03.jpg")
        self.assertIsNone(oe.source_image(d, meta, "第 2 章"))


if __name__ == "__main__":
    unittest.main()
