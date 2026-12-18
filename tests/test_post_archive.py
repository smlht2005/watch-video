"""watch_archive.archive_post: X post URL -> shared post skeleton + report (article / carousel), share_ids lookup."""
import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parent))
import watch_archive as wa  # noqa: E402
import x_fetch as xf  # noqa: E402
import test_x_fetch as fx  # noqa: E402

URL = "https://x.com/alice/status/900"


def promo():
    return {"id": "900", "url": URL, "text": "45k bookmarked.", "author": fx.author(), "created_timestamp": 1796500000,
            "quote": fx.article_tweet()}


class ArchivePost(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for name, value in (("OUT_ROOT", self.root / "watch-output"), ("ROOT", self.root)):
            old = getattr(wa, name)
            setattr(wa, name, value)
            self.addCleanup(setattr, wa, name, old)
        cat = self.root / "glossary"
        cat.mkdir()
        (cat / "categories.json").write_text(json.dumps({"categories": ["AI", "AI/Agent", "未分類"]}), encoding="utf-8")
        self.addCleanup(setattr, wa, "glossary_dir", wa.glossary_dir)
        wa.glossary_dir = lambda: cat

    def run_post(self, tweets, url=URL, title="如何種花", category="AI/Agent"):
        from PIL import Image
        buf = io.BytesIO()
        Image.new("RGB", (8, 8)).save(buf, "JPEG")
        out, err = io.StringIO(), io.StringIO()
        fetch = lambda u: xf.fetch(u, get=fx.getter(tweets))  # noqa: E731
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            ok = wa.archive_post(url, category, title, fetch=fetch, get_bytes=lambda u: buf.getvalue())
        return ok, out.getvalue(), err.getvalue()

    def folder(self, vid="100"):
        return next((self.root / "watch-output" / "AI" / "Agent").glob(f"*__{vid}"))

    def test_promo_link_archives_the_quoted_article(self):
        ok, out, _ = self.run_post({"900": fx.respond(promo())})
        self.assertTrue(ok)
        d = self.folder()
        self.assertIn("_X__100", d.name)
        meta = json.loads((d / "meta.json").read_text(encoding="utf-8"))
        self.assertEqual((meta["media_type"], meta["video_id"], meta["share_ids"], meta["share_url"]), ("article", "100", ["900"], URL))
        self.assertEqual((meta["title"], meta["title_override"], meta["original_title"], meta["title_raw"]),
                         ("如何種花", "如何種花", "How to garden", "How to garden"))
        self.assertTrue(meta["needs_zh_translation"])
        self.assertTrue(list(d.glob("*_report.md")))
        self.assertIn("transcript.zh.md", out)
        self.assertIn("knowledge.md", out)

    def test_rerun_keeps_folder_and_accumulates_share_ids(self):
        self.run_post({"900": fx.respond(promo())})
        other = promo()
        other.update(id="901", url="https://x.com/alice/status/901")
        self.run_post({"901": fx.respond(other)}, url="https://x.com/alice/status/901", title="")
        dirs = list((self.root / "watch-output").rglob("meta.json"))
        self.assertEqual(len(dirs), 1)
        meta = json.loads(dirs[0].read_text(encoding="utf-8"))
        self.assertEqual((meta["share_ids"], meta["title"]), (["900", "901"], "如何種花"))

    def test_link_already_recorded_as_a_share_is_not_archived_again(self):
        self.run_post({"900": fx.respond(promo())})
        alone = promo()
        del alone["quote"]  # quote no longer visible: the promo tweet resolves to itself
        ok, _, err = self.run_post({"900": fx.respond(alone)}, title="")
        self.assertTrue(ok)
        self.assertIn("share_ids", err)
        self.assertEqual(len(list((self.root / "watch-output").rglob("meta.json"))), 1)

    def test_photo_tweet_is_a_carousel_without_title_arg(self):
        ok, out, _ = self.run_post({"200": fx.respond(fx.photo_tweet())}, url="https://x.com/alice/status/200", title="")
        self.assertTrue(ok)
        meta = json.loads((self.folder("200") / "meta.json").read_text(encoding="utf-8"))
        self.assertEqual((meta["media_type"], meta["title"], meta["duration"]), ("carousel", "三個重點", "2 頁（完整）"))
        self.assertNotIn("original_title", meta)
        self.assertIn("抄錄", out)

    def test_video_tweet_and_fetch_failure_fall_back(self):
        video = fx.photo_tweet()
        video["media"] = {"videos": [{"url": "v"}]}
        self.assertFalse(self.run_post({"200": fx.respond(video)}, url="https://x.com/alice/status/200")[0])
        ok, _, err = self.run_post({}, url="https://x.com/alice/status/404")
        self.assertFalse(ok)
        self.assertIn("gone", err)
        self.assertFalse((self.root / "watch-output").exists() and any((self.root / "watch-output").rglob("meta.json")))

    def test_main_routes_x_status_urls(self):
        with mock.patch.object(wa, "archive_post", return_value=True) as post, \
             mock.patch.object(sys, "argv", ["watch_archive.py", URL, "--category", "AI", "--title", "中文"]):
            wa.main()
        self.assertEqual(post.call_args.args[:3], (URL, "AI", "中文"))


if __name__ == "__main__":
    unittest.main()
