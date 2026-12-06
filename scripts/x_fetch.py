#!/usr/bin/env python3
"""Fetch an X (Twitter) post as a PostInfo dict: X Article, image tweet, plain-text tweet, quote tweet.

Source: the public fxtwitter API (https://api.fxtwitter.com/<user>/status/<id>); no login, no cookies, no official
API. Verified 2026-12-05 on an X Article: tweet.article holds title, cover_media, content.blocks (Draft.js:
unstyled / header-two / blockquote / list items / atomic) with content.entityMap -> mediaId -> media_entities.

PostInfo (shared with post_fetch.scaffold):
  platform, post_id, post_url, handle, author, date (YYYY-MM-DD, UTC), media_type ("article" | "carousel"),
  title (article title, else ""), sections [{title, lines, image}], language ("zh" | "ja" | "en"), stats,
  share ({id, url, text} of the tweet the user linked, when the content was in the tweet it quotes; else None),
  quoted_text (text of a quoted plain tweet that was not resolved; else "").

{} means "the post has a video": the caller uses the video pipeline. Errors raise XError whose message starts with
the kind: "network:" (retry later), "gone:" (deleted, private or 404), "changed:" (API shape changed / not a post).

Usage: python3 scripts/x_fetch.py <x.com status url>   # prints the PostInfo without images' bytes
"""
import datetime as dt
import json
import re
import sys
import urllib.error
import urllib.request
from urllib.parse import urlparse

import post_fetch

UA = {"User-Agent": "watch-archive/1.0"}
API = "https://api.fxtwitter.com"
HOSTS = ("x.com", "twitter.com", "fxtwitter.com", "vxtwitter.com", "fixupx.com")
STATUS_RE = re.compile(r"^/(?:([\w]+)|i/web|i)/status(?:es)?/(\d+)")
HEADER_TYPES = ("header-one", "header-two")
BULLET_TYPES = ("blockquote", "unordered-list-item", "ordered-list-item")
STAT_KEYS = ("likes", "retweets", "replies", "quotes", "bookmarks", "views")


class XError(post_fetch.PostError):
    """Fetch failure; the message starts with network: / gone: / changed:."""


def is_x(url: str) -> bool:
    u = urlparse(url)
    host = u.netloc.lower().split(":")[0]
    return any(host == h or host.endswith("." + h) for h in HOSTS) and bool(STATUS_RE.match(u.path))


def parse_url(url: str):
    """(user or 'i', status id)."""
    m = STATUS_RE.match(urlparse(url).path)
    if not m:
        raise XError(f"changed: not an X status url: {url}")
    return m.group(1) or "i", m.group(2)


def api_url(user: str, tid: str) -> str:
    return f"{API}/{user}/status/{tid}"


def http_get_json(url: str, opener=urllib.request.urlopen, timeout: int = 30) -> dict:
    try:
        with opener(urllib.request.Request(url, headers=UA), timeout=timeout) as r:
            body = r.read()
    except urllib.error.HTTPError as e:
        if e.code in (401, 403, 404, 410):
            raise XError(f"gone: tweet deleted, private or not found (HTTP {e.code})") from e
        raise XError(f"network: HTTP {e.code}") from e
    except Exception as e:  # noqa: BLE001
        raise XError(f"network: {type(e).__name__}: {e}") from e
    try:
        return json.loads(body.decode("utf-8"))
    except ValueError as e:
        raise XError("changed: fxtwitter did not return JSON") from e


def language(text: str) -> str:
    """Rough script ratio: 'zh' (Han), 'ja' (kana present), else 'en' (Latin; other Latin languages too)."""
    kana = len(re.findall(r"[぀-ヿ]", text))
    han = len(re.findall(r"[一-鿿]", text))
    latin = len(re.findall(r"[A-Za-z]", text))
    if kana > 5 and kana >= han * 0.1:
        return "ja"
    return "zh" if han and han >= latin / 3 else "en"


def text_lines(text: str):
    return [ln.strip() for ln in (text or "").splitlines() if ln.strip()]


def is_video(t: dict) -> bool:
    media = t.get("media") or {}
    return bool(media.get("videos")) or any(m.get("type") in ("video", "gif") for m in media.get("all") or [])


def photos(t: dict):
    media = t.get("media") or {}
    out = [p.get("url") for p in media.get("photos") or [] if p.get("url")]
    out += [m.get("url") for m in media.get("all") or [] if m.get("type") == "photo" and m.get("url") and m.get("url") not in out]
    return out


def has_content(t: dict) -> bool:
    return bool(t.get("article") or photos(t) or is_video(t))


def entity_images(article: dict) -> dict:
    """entityMap key (str) -> image url."""
    by_media = {str(m.get("media_id")): (m.get("media_info") or {}).get("original_img_url")
                for m in article.get("media_entities") or []}
    emap = article["content"].get("entityMap") or {}
    pairs = emap.items() if isinstance(emap, dict) else ((e.get("key"), e.get("value")) for e in emap)
    out = {}
    for key, value in pairs:
        items = ((value or {}).get("data") or {}).get("mediaItems") or []
        url = by_media.get(str(items[0].get("mediaId"))) if items else None
        if url:
            out[str(key)] = url
    return out


def article_sections(article: dict):
    try:
        blocks = article["content"]["blocks"]
    except (KeyError, TypeError) as e:
        raise XError("changed: article has no content.blocks") from e
    images = entity_images(article)
    sections, cur = [], None

    def start(title):
        nonlocal cur
        cur = {"title": title, "lines": [], "image": None}
        sections.append(cur)

    for b in blocks:
        kind, text = b.get("type", "unstyled"), (b.get("text") or "").strip()
        if kind == "atomic":
            url = next((images.get(str(r.get("key"))) for r in b.get("entityRanges") or [] if images.get(str(r.get("key")))), None)
            if url:
                if cur is None:
                    start("前言")
                cur["image"] = cur["image"] or url
            continue
        if not text:
            continue
        if kind in HEADER_TYPES:
            start(text)
            cur["lines"].append(text)
            continue
        if cur is None:
            start("前言")
        if kind in BULLET_TYPES:
            cur["lines"] += [f"• {ln}" for ln in text_lines(text)]
        elif text == "---":
            cur["lines"].append("（檔頭分隔線）")
        else:
            cur["lines"] += text_lines(text)
    sections = [s for s in sections if s["lines"] or s["image"]]
    if not sections:
        raise XError("changed: article has no text")
    cover = ((article.get("cover_media") or {}).get("media_info") or {}).get("original_img_url")
    if cover and not sections[0]["image"]:
        sections[0]["image"] = cover
    return sections


def to_post(t: dict) -> dict:
    a = t.get("author") or {}
    ts = t.get("created_timestamp")
    date = dt.datetime.fromtimestamp(ts, dt.timezone.utc).date().isoformat() if ts else dt.date.today().isoformat()
    base = {"platform": "X", "post_id": str(t["id"]), "post_url": t.get("url") or f"https://x.com/{a.get('screen_name', 'i')}/status/{t['id']}",
            "handle": a.get("screen_name", ""), "author": a.get("name", ""), "date": date,
            "stats": {k: t[k] for k in STAT_KEYS if t.get(k) is not None}, "share": None, "quoted_text": ""}
    if t.get("article"):
        art = t["article"]
        sections = article_sections(art)
        title = (art.get("title") or "").strip()
        body = title + "\n" + "\n".join(ln for s in sections for ln in s["lines"])
        return {**base, "media_type": "article", "title": title, "sections": sections, "language": language(body)}
    lines = text_lines(t.get("text", ""))
    pics = photos(t)
    if pics:
        sections = [{"title": f"第 {n} 頁", "lines": lines if n == 1 else [], "image": u} for n, u in enumerate(pics, 1)]
        return {**base, "media_type": "carousel", "title": "", "sections": sections, "language": language(t.get("text", ""))}
    if not lines:
        raise XError("changed: tweet has no text, images or article")
    return {**base, "media_type": "article", "title": "", "sections": [{"title": "全文", "lines": lines, "image": None}],
            "language": language(t.get("text", ""))}


def fetch(url: str, get=http_get_json) -> dict:
    user, tid = parse_url(url)
    data = get(api_url(user, tid))
    t = (data or {}).get("tweet")
    if not isinstance(t, dict) or not t.get("id"):
        raise XError(f"changed: no tweet in the fxtwitter response (code {(data or {}).get('code')})")
    q = t.get("quote") if isinstance(t.get("quote"), dict) else None
    if q and not has_content(t) and has_content(q):  # the link is a promo tweet: archive what it quotes
        if is_video(q):
            return {}
        post = to_post(q)
        post["share"] = {"id": str(t["id"]), "url": t.get("url", url), "text": t.get("text", "")}
        return post
    if is_video(t):
        return {}
    post = to_post(t)
    if q:
        post["quoted_text"] = q.get("text", "")
    return post


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: x_fetch.py <x.com status url>")
    try:
        post = fetch(sys.argv[1])
    except XError as e:
        sys.exit(f"x fetch failed: {e}")
    if not post:
        sys.exit("post has a video: use watch_archive.py")
    print(json.dumps(post, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
