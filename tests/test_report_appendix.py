"""Report layout: supplement.md as an appendix at the end, no link-only section, section index under the header.
Seam: build_report.build(folder) -> the report Markdown (and docx)."""
import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import build_report as br  # noqa: E402

APPENDIX = "## 附錄：補充資料（影片未呈現的資訊）"


def make(root: Path, supplement=True, sop=False, asr=True, slides=True) -> Path:
    from PIL import Image
    d = root / "watch-output" / "AI" / "測試_2026-12-07_YouTube__abc"
    (d / "frames").mkdir(parents=True)
    Image.new("RGB", (40, 30)).save(d / "frames" / "frame_0001.jpg")
    meta = {"url": "https://youtu.be/abc", "platform": "YouTube", "title": "測試影片", "duration": "01:00 (60.0s)",
            "slides": [{"start": "00:00", "frame": "frame_0001.jpg", "title": "開場"}] if slides else []}
    if asr:
        meta["known_asr_errors"] = [{"time": "00:05", "heard": "雲端", "expected": "Claude", "status": "confirmed"}]
    if sop:
        meta["sop_mode"] = "on"
        (d / "sop.md").write_text("# SOP\n\n## 一、安裝\n1. 按下「安裝」\n", encoding="utf-8")
    (d / "meta.json").write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")
    (d / "summary.md").write_text("# 摘要\n\n內容（詳見附錄 S1）\n", encoding="utf-8")
    (d / "transcript.md").write_text("```\n[00:00] 你好\n[00:05] 雲端很好用\n```\n", encoding="utf-8")
    (d / "frames.json").write_text(json.dumps([{"file": "frame_0001.jpg", "t": "00:00"}]), encoding="utf-8")
    if supplement:
        (d / "supplement.md").write_text("# 補充資料\n\n## S1｜貼文說明\n- 原文\n### 原文\n```\n# 不是標題\n```\n", encoding="utf-8")
    return d


class Appendix(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def build(self, **kw):
        return br.build(make(self.root, **kw))[0].read_text(encoding="utf-8")

    def test_appendix_after_gallery_before_asr_errors(self):
        md = self.build()
        self.assertIn(APPENDIX, md)
        self.assertLess(md.index("## 圖文對照"), md.index(APPENDIX))
        self.assertLess(md.index(APPENDIX), md.index("## 已知轉錄錯誤"))
        self.assertLess(md.index("## 思維導圖"), md.index("## 圖文對照"))
        between = md[md.index("## 摘要與名詞說明"):md.index("## 思維導圖")]
        self.assertNotIn("S1｜貼文說明", between)

    def test_appendix_is_last_without_asr_errors(self):
        md = self.build(asr=False)
        last_h2 = re.findall(r"^## .*$", md, re.M)[-1]
        self.assertEqual(last_h2, APPENDIX)

    def test_summary_chart_after_summary_only_when_present(self):
        from PIL import Image
        d = make(self.root)
        self.assertNotIn("## 總結圖表", br.build(d)[0].read_text(encoding="utf-8"))
        Image.new("RGB", (30, 60)).save(d / "chart.png")
        md = br.build(d)[0].read_text(encoding="utf-8")
        self.assertLess(md.index("## 摘要與名詞說明"), md.index("## 總結圖表"))
        self.assertLess(md.index("## 總結圖表"), md.index("## 思維導圖"))
        self.assertIn("![總結圖表](chart.png)", md)
        self.assertIn("[總結圖表](#總結圖表)", md)

    def test_summary_chart_named_after_video_is_used_over_legacy(self):
        from PIL import Image
        d = make(self.root)
        name = br.chart_name(d)
        self.assertTrue(name.endswith("_總結圖.png"))
        for n in ("chart.png", name):
            Image.new("RGB", (30, 60)).save(d / n)
        self.assertIn(f"![總結圖表]({name})", br.build(d)[0].read_text(encoding="utf-8"))

    def test_no_link_only_section(self):
        md = self.build()
        self.assertNotIn("## 補充資料連結", md)
        self.assertNotIn("內容已收錄", md)
        mind = md[md.index("## 思維導圖"):md.index("## 圖文對照")]
        self.assertIn("[mindmap.md](mindmap.md)", mind)  # the map links stay in their own section

    def test_supplement_headings_still_demoted_and_fence_kept(self):
        md = self.build()
        app = md[md.index(APPENDIX):]
        self.assertIn("### S1｜貼文說明", app)
        self.assertIn("**原文**", app)
        self.assertIn("```\n# 不是標題\n```", app)

    def test_sop_stays_after_summary(self):
        md = self.build(sop=True)
        self.assertLess(md.index("## 摘要與名詞說明"), md.index("## 操作 SOP"))
        self.assertLess(md.index("## 操作 SOP"), md.index("## 思維導圖"))
        self.assertLess(md.index("## 圖文對照"), md.index(APPENDIX))

    def test_no_supplement_no_appendix(self):
        md = self.build(supplement=False)
        self.assertNotIn("## 附錄", md)

    def test_docx_appendix_after_gallery(self):
        from docx import Document
        d = make(self.root)
        outs = br.build(d, docx=True)
        doc = Document(next(p for p in outs if p.suffix == ".docx"))
        heads = [p.text for p in doc.paragraphs if p.style.name.startswith("Heading")]
        gal = next(i for i, h in enumerate(heads) if h.startswith("圖文對照"))
        app = next(i for i, h in enumerate(heads) if h.startswith("附錄：補充資料"))
        self.assertLess(gal, app)
        self.assertFalse(any(h == "補充資料連結" for h in heads))


class Index(unittest.TestCase):
    """One line under the header linking to 摘要｜思維導圖｜圖文對照｜附錄：補充資料 (GitHub heading anchors)."""

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def index_line(self, md):
        return next(l for l in md.splitlines() if l.startswith("[摘要]("))

    def test_slug_follows_github_rules(self):
        self.assertEqual(br.github_slug("摘要與名詞說明"), "摘要與名詞說明")
        self.assertEqual(br.github_slug("附錄：補充資料（影片未呈現的資訊）"), "附錄補充資料影片未呈現的資訊")
        self.assertEqual(br.github_slug("圖文對照（畫面 + 逐字稿＋中譯）"), "圖文對照畫面--逐字稿中譯")
        self.assertEqual(br.github_slug("Claude Code 專案結構：10 個檔案"), "claude-code-專案結構10-個檔案")

    def test_index_links_every_section_by_its_heading(self):
        md = br.build(make(self.root))[0].read_text(encoding="utf-8")
        line = self.index_line(md)
        labels = re.findall(r"\[([^\]]+)\]\(#([^)]+)\)", line)
        self.assertEqual([l for l, _ in labels], ["摘要", "思維導圖", "圖文對照", "附錄：補充資料"])
        heads = [h[3:] for h in re.findall(r"^## .*$", md, re.M)]
        slugs = {br.github_slug(h) for h in heads}
        for _, anchor in labels:
            self.assertIn(anchor, slugs)
        self.assertLess(md.index(line), md.index("## 摘要與名詞說明"))
        self.assertLess(md.index("- 更新日期"), md.index(line))

    def test_index_lists_only_existing_sections(self):
        md = br.build(make(self.root, supplement=False))[0].read_text(encoding="utf-8")
        self.assertNotIn("附錄", self.index_line(md))

    def test_index_without_mind_map(self):
        md = br.build_md(make(self.root), {"url": "u", "platform": "p", "title": "t", "slides": []},
                         "# 摘要\n\n內容\n", [], [], map_png=None)
        line = self.index_line(md)
        self.assertNotIn("思維導圖", line)
        self.assertIn("附錄：補充資料", line)

    def test_docx_index_is_plain_text(self):
        from docx import Document
        outs = br.build(make(self.root), docx=True)
        doc = Document(next(p for p in outs if p.suffix == ".docx"))
        par = next(p for p in doc.paragraphs if p.text.startswith("摘要｜"))
        self.assertEqual(par._p.xpath(".//w:hyperlink"), [])
        self.assertIn("附錄：補充資料", par.text)


if __name__ == "__main__":
    unittest.main()
