"""post_fetch.scaffold: PostInfo -> archive folder skeleton (article and carousel), rerun rules, source-change warning."""
import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import post_fetch as pf  # noqa: E402


def article_post(**kw):
    post = {
        "platform": "X", "post_id": "100", "post_url": "https://x.com/alice/status/100", "handle": "alice", "author": "Alice Ng",
        "date": "2026-12-03", "media_type": "article", "title": "How to garden", "language": "en",
        "stats": {"likes": 5, "views": 90}, "share": {"id": "900", "url": "https://x.com/alice/status/900", "text": "45k bookmarked."},
        "quoted_text": "",
        "sections": [
            {"title": "前言", "lines": ["Intro."], "image": "https://img/cover.jpg"},
            {"title": "Soil first", "lines": ["Soil first", "Dig deep.", "• Rule one"], "image": None},
            {"title": "Water", "lines": ["Water", "Morning."], "image": "https://img/m3.jpg"},
        ],
    }
    post.update(kw)
    return post


def carousel_post():
    return {"platform": "X", "post_id": "200", "post_url": "https://x.com/alice/status/200", "handle": "alice", "author": "Alice Ng",
            "date": "2026-12-03", "media_type": "carousel", "title": "", "language": "zh", "stats": {}, "share": None, "quoted_text": "",
            "sections": [{"title": "第 1 頁", "lines": ["三個重點"], "image": "https://img/p1.jpg"},
                         {"title": "第 2 頁", "lines": [], "image": "https://img/p2.jpg"}]}


class Scaffold(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.dest = Path(tmp.name) / "f"
        self.calls = []

    def run_scaffold(self, post, title="T", share_url="https://x.com/alice/status/900"):
        def get_bytes(u):
            self.calls.append(u)
            return b"jpg"
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            meta = pf.scaffold(self.dest, post, share_url, title, "AI", get_bytes)
        return meta, err.getvalue()

    def read(self, name):
        return (self.dest / name).read_text(encoding="utf-8")

    def test_article_skeleton(self):
        meta, _ = self.run_scaffold(article_post())
        self.assertEqual((meta["media_type"], meta["platform"], meta["video_id"], meta["duration"]), ("article", "X", "100", "3 章（完整）"))
        self.assertEqual(meta["uploader"], "Alice Ng（@alice）")
        self.assertEqual(meta["share_ids"], ["900"])
        self.assertEqual(meta["post_stats"], {"likes": 5, "views": 90})
        self.assertEqual(meta["post_date"], "2026-12-03")
        self.assertEqual((meta["detected_language"], meta["needs_zh_translation"]), ("en", True))
        self.assertEqual([s["start"] for s in meta["slides"]], ["00:00", "00:01", "00:04"])
        self.assertEqual([s["title"] for s in meta["slides"]], ["前言", "Soil first", "Water"])
        self.assertEqual([s.get("frame") for s in meta["slides"]], ["slide_01.jpg", None, "slide_03.jpg"])
        self.assertEqual(sorted(p.name for p in (self.dest / "frames").iterdir()), ["slide_01.jpg", "slide_03.jpg"])
        frames = json.loads(self.read("frames.json"))
        self.assertEqual([(f["file"], f["t"], f["reason"]) for f in frames], [("slide_01.jpg", "00:00", "article-image"), ("slide_03.jpg", "00:04", "article-image")])
        tr = self.read("transcript.md")
        self.assertIn("[00:00] Intro.", tr)
        self.assertIn("[00:03] • Rule one", tr)
        self.assertIn("[00:05] Morning.", tr)
        sup = self.read("supplement.md")
        self.assertIn("45k bookmarked.", sup)
        self.assertIn("https://x.com/alice/status/900", sup)
        self.assertIn("summary.md", [p.name for p in self.dest.iterdir()])

    def test_long_article_uses_hours(self):
        post = article_post(sections=[{"title": "前言", "lines": [f"l{i}" for i in range(3700)], "image": None}])
        self.run_scaffold(post)
        self.assertIn("[1:00:00] l3600", self.read("transcript.md"))
        self.assertIn("[59:59] l3599", self.read("transcript.md"))

    def test_carousel_skeleton_puts_text_on_page_one(self):
        meta, _ = self.run_scaffold(carousel_post())
        self.assertEqual((meta["media_type"], meta["duration"]), ("carousel", "2 頁（完整）"))
        self.assertEqual([s["start"] for s in meta["slides"]], ["00:01", "00:02"])
        self.assertEqual([s["title"] for s in meta["slides"]], ["第 1 頁", "第 2 頁"])
        tr = self.read("transcript.md")
        self.assertIn("[00:01] 三個重點", tr)
        self.assertIn("[00:02] （待抄錄第 2 頁圖上文字）", tr)
        self.assertEqual(json.loads(self.read("frames.json"))[0]["reason"], "carousel-page")
        self.assertNotIn("share_ids", meta)
        self.assertFalse(meta["needs_zh_translation"])

    def test_rerun_keeps_hand_work_refreshes_source_and_warns_on_changed_text(self):
        self.run_scaffold(article_post())
        (self.dest / "transcript.md").write_text("mine\n", encoding="utf-8")
        (self.dest / "supplement.md").write_text("my supp\n", encoding="utf-8")
        meta = json.loads(self.read("meta.json"))
        meta["slides"][0]["title"] = "我寫的前言"
        meta["title"] = "中文標題"
        meta["detected_language"] = "en"
        (self.dest / "meta.json").write_text(json.dumps(meta, ensure_ascii=False), encoding="utf-8")
        self.calls.clear()
        again, err = self.run_scaffold(article_post(stats={"likes": 9}))
        self.assertEqual(self.calls, [])
        self.assertEqual(err, "")
        self.assertEqual((again["title"], again["slides"][0]["title"], again["post_stats"]), ("中文標題", "我寫的前言", {"likes": 9}))
        self.assertEqual((self.read("transcript.md"), self.read("supplement.md")), ("mine\n", "my supp\n"))
        changed = article_post()
        changed["sections"][1]["lines"].append("New paragraph.")
        _, err = self.run_scaffold(changed)
        self.assertIn("WARNING", err)
        self.assertIn("原文", err)

    def test_share_ids_accumulate(self):
        self.run_scaffold(article_post())
        meta, _ = self.run_scaffold(article_post(share={"id": "901", "url": "u", "text": "t"}))
        self.assertEqual(meta["share_ids"], ["900", "901"])
        meta, _ = self.run_scaffold(article_post(share=None))
        self.assertEqual(meta["share_ids"], ["900", "901"])

    def test_quoted_text_goes_to_supplement(self):
        self.run_scaffold(article_post(share=None, quoted_text="The quoted tweet."))
        self.assertIn("The quoted tweet.", self.read("supplement.md"))

    def test_fmt(self):
        self.assertEqual([pf.fmt(s) for s in (0, 61, 3599, 3600, 3725)], ["00:00", "01:01", "59:59", "1:00:00", "1:02:05"])


if __name__ == "__main__":
    unittest.main()
