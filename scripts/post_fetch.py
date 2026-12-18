#!/usr/bin/env python3
"""Shared skeleton for image/text posts (no video): PostInfo -> archive folder the video pipeline understands.

A platform fetcher (x_fetch, threads_fetch, ...) returns a PostInfo dict:
  platform, post_id, post_url, handle, author, date ("" if unknown), media_type ("article" | "carousel"), title,
  language, stats {}, share ({id, url, text} or None), quoted_text, notes [(heading, body)] (extra supplement blocks),
  sections [{title, lines, image}]  (article: a chapter; carousel: one page, image required)

scaffold() writes meta.json, frames/slide_NN.jpg (NN = section number), frames.json, transcript.md, summary.md and
supplement.md. Time axis: carousel page N sits at 00:0N; an article's k-th text line (from 0) at k seconds, so a
chapter starts at its first line. Hand-written files and hand-edited meta fields are never overwritten on a rerun;
only source fields are refreshed, missing images downloaded, and a WARNING printed when the source text changed.
Only slide titles are generated here; notes, translation, summary, mind map and knowledge are written by Claude.
"""
import datetime as dt
import hashlib
import json
import sys
import urllib.request
from pathlib import Path

UA = {"User-Agent": "Mozilla/5.0"}
MAX_BYTES = 15 * 1024 * 1024


class PostError(Exception):
    """Fetch or download failure; the message starts with its kind (network / gone / changed)."""


def fmt(sec: int) -> str:
    h, rest = divmod(sec, 3600)
    return f"{h}:{rest // 60:02d}:{rest % 60:02d}" if h else f"{rest // 60:02d}:{rest % 60:02d}"


def slide(n: int) -> str:
    return f"slide_{n:02d}.jpg"


def download(url: str, dest: Path, get_bytes=None):
    def fetch_bytes(u):
        with urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=40) as r:
            data = r.read(MAX_BYTES + 1)
        if len(data) > MAX_BYTES:
            raise ValueError(f"image larger than {MAX_BYTES // 1024 // 1024} MB")
        return data

    try:
        dest.write_bytes((get_bytes or fetch_bytes)(url))
    except Exception as e:  # noqa: BLE001
        raise PostError(f"network: image download failed ({type(e).__name__}: {e})") from e


def timeline(post: dict):
    """[(section start, [(time, line), ...])] per section."""
    out = []
    if post["media_type"] == "carousel":
        for n, s in enumerate(post["sections"], 1):
            t = f"00:{n:02d}"
            out.append((t, [(t, ln) for ln in s["lines"]] or [(t, f"（待抄錄第 {n} 頁圖上文字）")]))
        return out
    k = 0
    for s in post["sections"]:
        rows = []
        for ln in s["lines"]:
            rows.append((fmt(k), ln))
            k += 1
        out.append((rows[0][0] if rows else fmt(k), rows))
    return out


def source_hash(post: dict) -> str:
    text = "\n".join([post.get("title", "")] + [ln for s in post["sections"] for ln in s["lines"]]
                     + [body for _, body in post.get("notes") or []])
    return hashlib.sha1(text.encode("utf-8")).hexdigest()[:16]


def supplement_text(post: dict) -> str:
    blocks = [f"## {head}\n{body.strip()}\n" for head, body in post.get("notes") or [] if body and body.strip()]
    share = post.get("share")
    if share and share.get("text", "").strip():
        blocks.append(f"## 你貼的連結：引用本文的貼文（逐字；作者主張，未查證）\n- 來源：{share.get('url', '')}\n\n"
                      f"```\n{share['text'].strip()}\n```\n")
    if post.get("quoted_text", "").strip():
        blocks.append(f"## 被引用的貼文（逐字；作者主張，未查證）\n```\n{post['quoted_text'].strip()}\n```\n")
    if post.get("stats"):
        stats = "、".join(f"{k} {v}" for k, v in post["stats"].items())
        blocks.append(f"## 貼文數據（取得當日）\n- {stats}\n")
    return "# 補充資料\n\n" + "\n".join(blocks) if blocks else ""


def scaffold(dest: Path, post: dict, share_url: str, title: str, category: str, get_bytes=None) -> dict:
    """Create or refresh the archive folder for a PostInfo; returns the written meta."""
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "frames").mkdir(exist_ok=True)
    carousel = post["media_type"] == "carousel"
    sections = post["sections"]
    times = timeline(post)
    for n, s in enumerate(sections, 1):
        if s.get("image") and not (dest / "frames" / slide(n)).exists():
            download(s["image"], dest / "frames" / slide(n), get_bytes)
    reason = "carousel-page" if carousel else "article-image"
    frames = [{"file": slide(n), "t": times[n - 1][0], "reason": reason} for n, s in enumerate(sections, 1) if s.get("image")]
    (dest / "frames.json").write_text(json.dumps(frames, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    today = dt.date.today().isoformat()
    mp = dest / "meta.json"
    prev = json.loads(mp.read_text(encoding="utf-8")) if mp.exists() else {}
    lang = post.get("language") or "zh"
    source = ("圖片文字（逐頁人工抄錄，非語音轉錄）" if carousel
              else f"{post['platform']} 文章全文（公開介面擷取，非語音轉錄）")
    defaults = {"detail": "balanced", "transcript_source": source, "detected_language": lang,
                "language_source": post.get("language_source", "script-ratio"), "needs_zh_translation": lang != "zh",
                "glossaries": [], "keywords": [], "known_asr_errors": [], "title_override": "", "first_archived": today}
    meta = {**defaults, **prev}
    digest = source_hash(post)
    if prev.get("source_hash") and prev["source_hash"] != digest:
        print(f"WARNING: 原文已變動（{post['platform']} {post['post_id']}）：transcript.md／supplement.md 不會自動覆蓋，"
              "請比對新舊原文後手動更新。", file=sys.stderr)
    handle = post.get("handle", "")
    meta.update({  # source fields: always refreshed
        "url": post["post_url"], "share_url": share_url, "platform": post["platform"], "video_id": post["post_id"],
        "category": category, "media_type": post["media_type"],
        "uploader": f"{post['author']}（@{handle}）" if post.get("author") and handle else (post.get("author") or f"@{handle}"),
        "duration": f"{len(sections)} {'頁' if carousel else '章'}（完整）", "last_updated": today, "source_hash": digest,
    })
    if post.get("date"):
        meta["post_date"] = post["date"]
    if post.get("stats"):
        meta["post_stats"] = post["stats"]
    if post.get("share"):
        ids = list(prev.get("share_ids") or [])
        meta["share_ids"] = ids + [post["share"]["id"]] if post["share"]["id"] not in ids else ids
    meta["title"] = prev.get("title") or title

    slides = list(prev.get("slides") or [])
    have = {sl.get("frame") for sl in slides}
    if carousel or not slides:
        for n, s in enumerate(sections, 1):
            if carousel and slide(n) in have:
                continue
            row = {"start": times[n - 1][0], "title": s["title"] if not carousel else f"第 {n} 頁", "note": "", "keywords": []}
            if s.get("image"):
                row = {"start": row["start"], "frame": slide(n), **{k: v for k, v in row.items() if k != "start"}}
            slides.append(row)
    meta["slides"] = slides
    mp.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    if not (dest / "transcript.md").exists():
        head = ("# 逐頁抄錄（圖片文字，非語音；時間碼＝頁碼）" if carousel
                else f"# 全文（{post['platform']} 原文擷取，非語音；時間碼＝段落順序）")
        lines = "\n".join(f"[{t}] {ln}" for _, rows in times for t, ln in rows)
        (dest / "transcript.md").write_text(f"{head}\n\n```\n{lines}\n```\n", encoding="utf-8")
    if not (dest / "summary.md").exists():
        hint = "請看圖逐頁抄錄後撰寫摘要" if carousel else "請讀全文（外語先寫 transcript.zh.md 中譯）後撰寫摘要"
        (dest / "summary.md").write_text(f"# 摘要：{meta['title']}\n\n_待補：{hint}。_\n", encoding="utf-8")
    supp = supplement_text(post)
    if supp and not (dest / "supplement.md").exists():
        (dest / "supplement.md").write_text(supp, encoding="utf-8")
    return meta
