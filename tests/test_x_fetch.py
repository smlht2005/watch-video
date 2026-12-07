"""x_fetch: fxtwitter JSON -> PostInfo (article / image tweet / text tweet / quote), video detection, error kinds.

Fixtures are small hand-written JSON shaped like api.fxtwitter.com responses (no third-party article copied)."""
import io
import json
import sys
import unittest
import urllib.error
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import x_fetch as xf  # noqa: E402

IMG = "https://pbs.twimg.com/media/"


def author():
    return {"name": "Alice Ng", "screen_name": "alice"}


def block(kind, text, key=None, ent=None):
    return {"type": kind, "text": text, "key": key or text[:5], "entityRanges": [] if ent is None else [{"key": ent, "offset": 0, "length": 1}]}


def article_tweet():
    return {
        "id": "100", "url": "https://x.com/alice/status/100", "text": "", "author": author(),
        "created_timestamp": 1796320092, "likes": 5, "retweets": 2, "replies": 1, "views": 90, "bookmarks": 3, "quotes": 0,
        "article": {
            "title": "How to garden",
            "cover_media": {"media_info": {"original_img_url": IMG + "cover.jpg"}},
            "content": {
                "blocks": [
                    block("unstyled", "Intro line one."),
                    block("unstyled", ""),
                    block("header-two", "Soil first"),
                    block("unstyled", "Dig deep."),
                    block("atomic", " ", key="a1", ent=0),
                    block("blockquote", "Rule one\nRule two"),
                    block("atomic", " ", key="a2", ent=1),
                    block("header-two", "Water"),
                    block("unordered-list-item", "Morning"),
                    block("unstyled", "---"),
                    block("atomic", " ", key="a3", ent=2),
                ],
                "entityMap": [
                    {"key": "0", "value": {"type": "MEDIA", "data": {"mediaItems": [{"mediaId": "m1"}]}}},
                    {"key": "1", "value": {"type": "MEDIA", "data": {"mediaItems": [{"mediaId": "m2"}]}}},
                    {"key": "2", "value": {"type": "MEDIA", "data": {"mediaItems": [{"mediaId": "m3"}]}}},
                ],
            },
            "media_entities": [{"media_id": f"m{i}", "media_info": {"original_img_url": f"{IMG}m{i}.jpg"}} for i in (1, 2, 3)],
        },
    }


def photo_tweet():
    return {"id": "200", "url": "https://x.com/alice/status/200", "text": "三個重點\n第二行", "author": author(),
            "created_timestamp": 1796320092, "likes": 1,
            "media": {"photos": [{"url": IMG + "p1.jpg"}, {"url": IMG + "p2.jpg"}]}}


def text_tweet():
    return {"id": "300", "url": "https://x.com/alice/status/300", "text": "Short thought.\n\nSecond paragraph.", "author": author(),
            "created_timestamp": 1796320092}


def respond(tweet):
    return {"code": 200, "message": "OK", "tweet": tweet}


def getter(by_id):
    calls = []

    def get(url):
        calls.append(url)
        tid = url.rstrip("/").split("/")[-1]
        if tid not in by_id:
            raise xf.XError("gone: tweet not found or private (404)")
        return by_id[tid]
    get.calls = calls
    return get


class Urls(unittest.TestCase):
    def test_is_x_and_parse(self):
        for u in ("https://x.com/alice/status/100?s=19", "https://twitter.com/alice/status/100", "https://mobile.x.com/alice/status/100/photo/1"):
            self.assertTrue(xf.is_x(u), u)
            self.assertEqual(xf.parse_url(u), ("alice", "100"))
        self.assertFalse(xf.is_x("https://x.com/alice"))
        self.assertFalse(xf.is_x("https://www.threads.com/@a/post/b"))
        self.assertEqual(xf.api_url("alice", "100"), "https://api.fxtwitter.com/alice/status/100")


class Article(unittest.TestCase):
    def setUp(self):
        self.post = xf.fetch("https://x.com/alice/status/100", get=getter({"100": respond(article_tweet())}))

    def test_identity_and_stats(self):
        p = self.post
        self.assertEqual((p["platform"], p["post_id"], p["handle"], p["author"], p["media_type"], p["title"]),
                         ("X", "100", "alice", "Alice Ng", "article", "How to garden"))
        self.assertEqual(p["post_url"], "https://x.com/alice/status/100")
        self.assertEqual(p["stats"]["likes"], 5)
        self.assertEqual(p["date"], "2026-12-03")
        self.assertEqual(p["language"], "en")
        self.assertIsNone(p["share"])

    def test_sections_lines_and_images(self):
        s = self.post["sections"]
        self.assertEqual([x["title"] for x in s], ["前言", "Soil first", "Water"])
        self.assertEqual(s[0]["lines"], ["Intro line one."])  # empty blocks dropped
        self.assertEqual(s[1]["lines"], ["Soil first", "Dig deep.", "• Rule one", "• Rule two"])  # heading is the first line
        self.assertEqual(s[2]["lines"], ["Water", "• Morning", "（檔頭分隔線）"])
        self.assertEqual(s[1]["image"], IMG + "m1.jpg")  # first image of the section only
        self.assertEqual(s[2]["image"], IMG + "m3.jpg")
        self.assertEqual(s[0]["image"], IMG + "cover.jpg")  # cover only because section 1 has no image of its own

    def test_cover_not_used_when_first_section_has_an_image(self):
        t = article_tweet()
        blocks = t["article"]["content"]["blocks"]
        blocks.insert(1, block("atomic", " ", key="a0", ent=1))
        p = xf.fetch("https://x.com/alice/status/100", get=getter({"100": respond(t)}))
        self.assertEqual(p["sections"][0]["image"], IMG + "m2.jpg")

    def test_no_preface_when_article_opens_with_a_header(self):
        t = article_tweet()
        t["article"]["content"]["blocks"] = t["article"]["content"]["blocks"][2:]
        p = xf.fetch("https://x.com/alice/status/100", get=getter({"100": respond(t)}))
        self.assertEqual(p["sections"][0]["title"], "Soil first")
        self.assertEqual(p["sections"][0]["image"], IMG + "m1.jpg")

    def test_entity_map_as_dict(self):
        t = article_tweet()
        t["article"]["content"]["entityMap"] = {e["key"]: e["value"] for e in t["article"]["content"]["entityMap"]}
        p = xf.fetch("https://x.com/alice/status/100", get=getter({"100": respond(t)}))
        self.assertEqual(p["sections"][1]["image"], IMG + "m1.jpg")


class Tweets(unittest.TestCase):
    def test_photo_tweet_is_a_carousel_with_text_on_page_one(self):
        p = xf.fetch("https://x.com/alice/status/200", get=getter({"200": respond(photo_tweet())}))
        self.assertEqual(p["media_type"], "carousel")
        self.assertEqual([s["image"] for s in p["sections"]], [IMG + "p1.jpg", IMG + "p2.jpg"])
        self.assertEqual([s["title"] for s in p["sections"]], ["第 1 頁", "第 2 頁"])
        self.assertEqual(p["sections"][0]["lines"], ["三個重點", "第二行"])
        self.assertEqual(p["sections"][1]["lines"], [])
        self.assertEqual(p["language"], "zh")
        self.assertEqual(p["title"], "")

    def test_text_tweet_is_one_article_section(self):
        p = xf.fetch("https://x.com/alice/status/300", get=getter({"300": respond(text_tweet())}))
        self.assertEqual(p["media_type"], "article")
        self.assertEqual(len(p["sections"]), 1)
        self.assertEqual(p["sections"][0]["lines"], ["Short thought.", "Second paragraph."])
        self.assertIsNone(p["sections"][0]["image"])

    def test_video_tweet_returns_nothing(self):
        t = photo_tweet()
        t["media"] = {"videos": [{"url": "https://video.twimg.com/a.mp4"}]}
        self.assertEqual(xf.fetch("https://x.com/alice/status/200", get=getter({"200": respond(t)})), {})
        t["media"] = {"all": [{"type": "gif", "url": "x"}]}
        self.assertEqual(xf.fetch("https://x.com/alice/status/200", get=getter({"200": respond(t)})), {})

    def test_quote_with_the_content_is_resolved_and_outer_tweet_kept_as_share(self):
        outer = {"id": "900", "url": "https://x.com/alice/status/900", "text": "45k people bookmarked this.", "author": author(),
                 "created_timestamp": 1796500000, "quote": article_tweet()}
        p = xf.fetch("https://x.com/alice/status/900", get=getter({"900": respond(outer)}))
        self.assertEqual((p["post_id"], p["media_type"]), ("100", "article"))
        self.assertEqual(p["share"]["id"], "900")
        self.assertEqual(p["share"]["url"], "https://x.com/alice/status/900")
        self.assertIn("45k", p["share"]["text"])

    def test_quote_of_a_plain_tweet_stays_on_the_outer_tweet(self):
        outer = {"id": "901", "url": "https://x.com/alice/status/901", "text": "My take.", "author": author(),
                 "created_timestamp": 1796500000, "quote": text_tweet()}
        p = xf.fetch("https://x.com/alice/status/901", get=getter({"901": respond(outer)}))
        self.assertEqual(p["post_id"], "901")
        self.assertIsNone(p["share"])
        self.assertIn("Short thought.", p["quoted_text"])


class Errors(unittest.TestCase):
    def test_gone(self):
        with self.assertRaises(xf.XError) as cm:
            xf.fetch("https://x.com/alice/status/1", get=getter({}))
        self.assertTrue(str(cm.exception).startswith("gone"))

    def test_changed_when_no_tweet_or_no_blocks(self):
        with self.assertRaisesRegex(xf.XError, "^changed"):
            xf.fetch("https://x.com/alice/status/100", get=getter({"100": {"code": 200}}))
        t = article_tweet()
        del t["article"]["content"]
        with self.assertRaisesRegex(xf.XError, "^changed"):
            xf.fetch("https://x.com/alice/status/100", get=getter({"100": respond(t)}))

    def test_not_a_status_url(self):
        with self.assertRaisesRegex(xf.XError, "^changed|^unsupported"):
            xf.fetch("https://x.com/alice", get=getter({}))

    def test_http_get_json_classifies(self):
        def opener(code=None, exc=None, body=b""):
            def op(req, timeout=0):
                if exc:
                    raise exc
                if code:
                    raise urllib.error.HTTPError(req.full_url, code, "x", {}, io.BytesIO(b""))
                return io.BytesIO(body)
            return op
        with self.assertRaisesRegex(xf.XError, "^gone"):
            xf.http_get_json("https://api.fxtwitter.com/a/status/1", opener=opener(code=404))
        with self.assertRaisesRegex(xf.XError, "^gone"):
            xf.http_get_json("https://api.fxtwitter.com/a/status/1", opener=opener(code=401))
        with self.assertRaisesRegex(xf.XError, "^network"):
            xf.http_get_json("https://api.fxtwitter.com/a/status/1", opener=opener(code=503))
        with self.assertRaisesRegex(xf.XError, "^network"):
            xf.http_get_json("https://api.fxtwitter.com/a/status/1", opener=opener(exc=TimeoutError("slow")))
        with self.assertRaisesRegex(xf.XError, "^changed"):
            xf.http_get_json("https://api.fxtwitter.com/a/status/1", opener=opener(body=b"<html>"))
        self.assertEqual(xf.http_get_json("https://api.fxtwitter.com/a/status/1", opener=opener(body=json.dumps({"a": 1}).encode())), {"a": 1})


if __name__ == "__main__":
    unittest.main()
