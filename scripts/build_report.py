#!/usr/bin/env python3
"""Build a readable report (<stem>_report.md; + <stem>_report.docx with --docx) from an archived watch folder.

Reads  : meta.json, summary.md, transcript.md, frames.json, frames/*.jpg,
         transcript.zh.md (optional: Traditional Chinese translation of a foreign-language transcript,
         same "[mm:ss] text" lines; shown under the original text of each section),
         supplement.md (optional, hand-written, never overwritten by watch_archive: information the video
         does not show, e.g. the full text of a screen capture that was cut off, post captions, links),
         mindmap.md (optional, hand-written outline; generated from meta.json slides when missing, see mindmap.py)
Reads  : <標題>_總結圖.png (optional summary chart, shown right after the summary)
Writes : mindmap.png         (mind map drawn from mindmap.md; shown before the frame-by-frame section)
         <stem>_report.md   (frames interleaved with the transcript)
         <stem>_report.docx (same content as a Word document)

Usage: python3 scripts/build_report.py watch-output/<folder>
"""
import json
import re
import unicodedata
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

import mindmap

CJK_FONT = "Microsoft JhengHei"
SEG_RE = re.compile(r"^\[(\d+:\d+(?::\d+)?)\]\s*(.*)$")


_OLD_NAME_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})_([^_]+)_(.*)$")  # <date>_<platform>_<title> (legacy order)
_NEW_NAME_RE = re.compile(r"^(.*)_(\d{4}-\d{2}-\d{2})_([^_]+)$")  # <title>_<date>_<platform>


def parse_folder_name(name: str) -> tuple:
    """(title, date, platform, video-id) from a folder name or file stem; accepts both
    <title>_<date>_<platform>__<id> (current) and <date>_<platform>_<title>__<id> (legacy)."""
    head, _, vid = name.rpartition("__")
    if not head:
        head, vid = name, ""
    if (m := _NEW_NAME_RE.match(head)):
        return m.group(1), m.group(2), m.group(3), vid
    if (m := _OLD_NAME_RE.match(head)):
        return m.group(3), m.group(1), m.group(2), vid
    return head, "", "", vid


def make_folder_name(date: str, platform: str, title: str, vid: str) -> str:
    """<title>_<date>_<platform>__<video-id>"""
    return f"{title}_{date}_{platform}__{vid}"


def file_stem(dest: Path) -> str:
    """<title (<=20 chars)>_<date>_<platform>__<video-id>, derived from the folder name."""
    title, date, platform, vid = parse_folder_name(dest.name)
    return make_folder_name(date, platform, title[:20].rstrip('-'), vid)


def to_sec(ts: str) -> int:
    n = [int(x) for x in ts.split(":")]
    while len(n) < 3:
        n.insert(0, 0)
    return n[0] * 3600 + n[1] * 60 + n[2]


def read_segs(path: Path):
    segs = []
    for line in path.read_text(encoding="utf-8").splitlines():
        m = SEG_RE.match(line.strip())
        if m:
            segs.append((m.group(1), m.group(2)))
    return segs


def load(dest: Path):
    meta = json.loads((dest / "meta.json").read_text(encoding="utf-8"))
    summary = (dest / "summary.md").read_text(encoding="utf-8")
    segs = read_segs(dest / "transcript.md")
    zpath = dest / "transcript.zh.md"
    meta["_zh"] = read_segs(zpath) if zpath.exists() else []
    fpath = dest / "frames.json"
    frames = json.loads(fpath.read_text(encoding="utf-8")) if fpath.exists() else []
    return meta, summary, segs, frames


def join_text(parts):
    """Join transcript fragments: spaces for Latin-script text, Chinese commas otherwise."""
    parts = [p.strip() for p in parts if p and p.strip()]
    if not parts:
        return ""
    body = "".join(parts)
    if sum(c.isascii() for c in body) > 0.6 * len(body):
        text = " ".join(parts)
        return text if text[-1] in ".?!" else text + "."
    text = "".join(p if p[-1] in "，。？！；：、" else p + "，" for p in parts)
    return text.rstrip("，") + ("" if text.rstrip("，")[-1] in "。？！" else "。")


def carousel_lines(parts):
    """Image-post pages keep the original layout: one transcript line = one paragraph, bullet ('• ') or nested
    bullet ('○ '); nothing is joined or re-punctuated (the pages were transcribed paragraph by paragraph)."""
    L, in_list = [], False
    for p in (x.strip() for x in parts):
        if not p:
            continue
        if p.startswith("○ "):
            item = "  - " + p[2:].strip()
        elif p.startswith("• "):
            item = "- " + p[2:].strip()
        else:
            item = None
        if item is not None:
            L.append(item)
            in_list = True
        else:
            if in_list:
                L.append("")
            L += [p, ""]
            in_list = False
    if in_list:
        L.append("")
    return L


LENGTH_LABEL = {"carousel": "頁數", "article": "章節數"}  # header row naming meta.duration
POST_TYPES = ("carousel", "article")  # image post / text article: no real timeline, one line = one paragraph


def text_lines(meta, segs, lo, hi):
    """Original text for [lo, hi) seconds, plus its translation from transcript.zh.md if present."""
    L = []
    if meta.get("media_type") in POST_TYPES:  # one line = one paragraph / bullet, the translation too
        L += carousel_lines(t for ts, t in segs if lo <= to_sec(ts) < hi)
        zh = carousel_lines(t for ts, t in meta.get("_zh", []) if lo <= to_sec(ts) < hi)
        return L + (["**中譯：**", ""] + zh if zh else [])
    if meta.get("media_type") == "carousel":
        L += carousel_lines(t for ts, t in segs if lo <= to_sec(ts) < hi)
    else:
        text = join_text(t for ts, t in segs if lo <= to_sec(ts) < hi)
        if text:
            L += [text, ""]
    zh = "".join(t.strip() for ts, t in meta.get("_zh", []) if lo <= to_sec(ts) < hi)
    if zh:
        L += [f"**中譯：** {zh}", ""]
    return L


def sections(segs, frames):
    """Group transcript segments under the frame whose time window contains them."""
    if not frames:
        return [(None, segs)]
    frames = sorted(frames, key=lambda f: to_sec(f["t"]))
    out = [(f, []) for f in frames]
    for ts, text in segs:
        s = to_sec(ts)
        idx = 0
        for i, f in enumerate(frames):  # first frame among those sharing the latest start time
            if to_sec(f["t"]) <= s and to_sec(f["t"]) > to_sec(frames[idx]["t"]) or i == 0:
                idx = i
        out[idx][1].append((ts, text))
    return out


def strip_h1(md: str) -> str:
    return re.sub(r"\A# .*\n+", "", md)


EXERCISE_NOTICE = "> ⚠️ 動作與效果為講者主張，未查證；有傷病或疼痛者請先諮詢醫師或物理治療師。"  # video_type exercise
DEFAULT_SECTION_LABEL = "主題"  # most videos (interviews, talks, demos) have no slides; "投影片" only when set in meta


def section_label(meta, n: int) -> str:
    """Heading label of the n-th (1-based) section: '第 N 頁' for an image post, else '<label> N' where the label
    is meta.section_label (e.g. "投影片" for a slide-deck recording) or 主題."""
    if meta.get("media_type") == "carousel":
        return f"第 {n} 頁"
    if meta.get("media_type") == "article":
        return f"章節 {n}"
    label = meta.get("section_label")
    label = label.strip() if isinstance(label, str) and label.strip() else DEFAULT_SECTION_LABEL
    return f"{label} {n}"


KIND_LABELS = {"intro": "開場", "outro": "結語"}  # slides[].kind: an unnumbered opening / closing section


def slide_blocks(meta, segs):
    """One block per slide: one frame, optional note and cues (fixed fields, e.g. 起始姿勢), then the transcript
    spoken while it is on screen. A slide with kind intro/outro is headed 開場／結語 and not numbered; the others
    are numbered from 1 (an image post keeps its page numbers)."""
    slides = sorted(meta["slides"], key=lambda x: to_sec(x["start"]))
    carousel = meta.get("media_type") in POST_TYPES  # page N at 00:0N / an article's k-th line at k s: no real timeline
    end = "" if carousel else meta.get("duration", "").split(" ")[0]
    L, num = [], 0
    for n, sl in enumerate(slides):
        nxt = slides[n + 1]["start"] if n + 1 < len(slides) else end
        lo, hi = to_sec(sl["start"]), (to_sec(nxt) if nxt else 10 ** 9)
        title = f"：{sl['title']}" if sl.get("title") else ""
        span = "" if carousel else f"（{sl['start']}–{nxt}）"
        kind = None if carousel else KIND_LABELS.get(sl.get("kind"))
        if kind is None:
            num += 1
        label = kind or section_label(meta, n + 1 if carousel else num)
        L += [f"### {label}{title}{span}", ""] + ([f"![{sl['start']}](frames/{sl['frame']})", ""] if sl.get("frame") else [])  # audio-only: no frame
        if sl.get("note"):
            L += [f"**重點：** {sl['note']}", ""]
        if isinstance(sl.get("cues"), dict) and sl["cues"]:
            L += [f"- **{k}：** {v}" for k, v in sl["cues"].items()] + [""]
        if sl.get("keywords"):
            L += ["**標籤：** " + " ".join(f"#{k}" for k in sl["keywords"]), ""]
        L += text_lines(meta, segs, lo, hi)
    return L


def frame_blocks(meta, segs, frames):
    secs = [(f, it) for f, it in sections(segs, frames) if f is None or it]  # skip frames with no speech
    end = meta.get("duration", "").split(" ")[0]
    L = []
    for n, (frame, items) in enumerate(secs):
        nxt = secs[n + 1][0]["t"] if frame and n + 1 < len(secs) else end
        if frame:
            L += [f"### 畫面 {frame['t']}–{nxt}", "", f"![{frame['t']}](frames/{frame['file']})", ""]
            tags = meta.get("section_keywords", {}).get(frame["t"], [])
            if tags:
                L += ["**標籤：** " + " ".join(f"#{k}" for k in tags), ""]
        lo = to_sec(frame["t"]) if frame and n else 0
        hi = to_sec(nxt) if frame and nxt else 10 ** 9
        L += text_lines(meta, segs, lo, hi)
    return L


IMG_RE = re.compile(r"^!\[[^\]]*\]\(([^)]+)\)$")


def gallery(meta, segs, frames):
    """〈圖文對照〉section shared by the report and the Obsidian video note.

    Returns (lines, images): the Markdown lines, starting with the '## 圖文對照…' heading, and the relative image
    paths (frames/…) they link, in order. Slides give one block per slide; without slides, one per frame with speech.
    """
    lines = ["## 圖文對照（畫面 + 逐字稿" + ("＋中譯）" if meta.get("_zh") else "）"), ""]
    lines += slide_blocks(meta, segs) if meta.get("slides") else frame_blocks(meta, segs, frames)
    images = [m.group(1) for m in map(IMG_RE.match, lines) if m]
    return lines, images


FENCE_OPEN = re.compile(r"^\s*(`{3,}|~{3,})")


def fence_close(marker: str, line: str) -> bool:
    """A closing fence is a bare run of the same character, at least as long as the opening one (so ```python never closes)."""
    m = re.fullmatch(r"\s*(`{3,}|~{3,})\s*", line)
    return bool(m) and m.group(1)[0] == marker[0] and len(m.group(1)) >= len(marker)


def close_open_fence(md: str) -> str:
    """Append a closing fence if the markdown ends inside one, so a stray ``` cannot swallow the rest of the report."""
    fence = None
    for line in md.splitlines():
        if fence:
            if fence_close(fence, line):
                fence = None
        elif (m := FENCE_OPEN.match(line)):
            fence = m.group(1)
    return md + "\n" + fence if fence else md


FRAME_REF = re.compile(r"!\[([^\]]*)\]\(frame@(\d+:\d+(?::\d+)?)\)")


def resolve_frame_ref(line: str, frames: list) -> str:
    """Replace ![alt](frame@MM:SS) with the frames/ file closest in time (frames/ is renumbered on every run, so
    hand-written files refer to a time, not a file name). With no frames, leave a text note instead of a broken image."""
    def repl(m):
        cands = [(abs(to_sec(f["t"]) - to_sec(m.group(2))), f["file"]) for f in frames if f.get("file") and f.get("t")]
        if not cands:
            return f"（缺截圖：{m.group(2)}）"
        return f"![{m.group(1)}](frames/{min(cands)[1]})"
    return FRAME_REF.sub(repl, line)


def include_lines(path: Path, heading: str, frames=None):
    """Body of a hand-written side file (supplement.md, sop.md) for the report, under '## <heading>'.

    The file's leading '# …' title is dropped; '#'/'##' headings -> '###' heading; '###' and deeper -> bold line
    (the docx converter handles at most three heading levels). Fenced blocks (``` or ~~~) are kept verbatim with
    their original markers, so a ~~~ block may contain ```; an unclosed fence is closed at the end, and md_to_docx
    renders fences as indented monospace. Outside fences, ![alt](frame@MM:SS) is resolved against `frames` (when
    given). Returns [] when the file is missing or has no content besides its title.
    """
    if not path.exists():
        return []
    out, fence, has_body, started = [], None, False, False
    for line in path.read_text(encoding="utf-8").splitlines():
        m_fence = FENCE_OPEN.match(line)
        if fence:
            if fence_close(fence, line):
                out.append(fence)
                fence = None
            else:
                out.append(line)
        elif m_fence:
            fence, has_body, started = m_fence.group(1), True, True
            out.append(fence)
        elif (m := re.match(r"^(#{1,6})\s+(.*)$", line)):
            level, text = len(m.group(1)), m.group(2).strip()
            if level == 1 and not started:  # the file's own title; the section heading replaces it
                started = True
                continue
            started = has_body = True
            out.append(f"**{text}**" if level >= 3 else f"### {text}")
        else:
            if line.strip():
                started = has_body = True
            out.append(resolve_frame_ref(line, frames) if frames is not None else line)
    if fence:
        out.append(fence)
    if not has_body:
        return []
    return [f"## {heading}", ""] + out + [""]


APPENDIX_HEADING = "附錄：補充資料（影片未呈現的資訊）"  # supplement.md, at the end of the report (after the gallery)


def supplement_lines(dest: Path):
    return include_lines(dest / "supplement.md", APPENDIX_HEADING)


def sop_lines(dest: Path, frames: list):
    return include_lines(dest / "sop.md", "操作 SOP（依影片整理，照著做）", frames)


PLACEHOLDER_TITLE_RE = re.compile(r"^Video by |^videoplayback|\.(mp4|mov|mkv|avi|webm)\s*$", re.I)  # titles that carry no meaning


def github_slug(heading: str) -> str:
    """The anchor GitHub gives a heading: lower-case, punctuation and symbols (ASCII and full-width) dropped except
    '-' and '_', each space turned into '-' (so ' + ' becomes '--')."""
    out = []
    for ch in heading.strip().lower():
        if ch == " ":
            out.append("-")
        elif ch in "-_" or unicodedata.category(ch)[0] not in "PSZC":
            out.append(ch)
    return "".join(out)


CHART_SUFFIX = "_總結圖.png"  # optional one-page summary chart (rendered from <影片標題>_總結圖.html by render_chart.js)
LEGACY_CHART = "chart.png"  # charts rendered before the per-video name


def chart_name(dest: Path) -> str:
    """<title (<=20 chars)>_總結圖.png, so charts from different videos do not share one file name."""
    return parse_folder_name(dest.name)[0][:20].rstrip("-") + CHART_SUFFIX


def find_chart(dest: Path) -> str:
    """The folder's chart file name ('' if none); a renamed title keeps its older *_總結圖.png until re-rendered."""
    names = [chart_name(dest), *sorted(p.name for p in dest.glob("*" + CHART_SUFFIX)), LEGACY_CHART]
    return next((n for n in names if (dest / n).is_file()), "")
INDEX_LABELS = (("摘要與名詞說明", "摘要"), ("總結圖表", "總結圖表"), ("思維導圖", "思維導圖"), ("圖文對照", "圖文對照"), (APPENDIX_HEADING, "附錄：補充資料"))


def section_index(lines: list) -> str:
    """One line linking to the report's main sections that exist (摘要｜思維導圖｜圖文對照｜附錄：補充資料), so a long
    report on a phone can jump straight to the appendix. In the Word copy it is plain text."""
    heads = [l[3:].strip() for l in lines if l.startswith("## ")]
    items = []
    for prefix, label in INDEX_LABELS:
        head = next((h for h in heads if h.startswith(prefix)), None)
        if head:
            items.append(f"[{label}](#{github_slug(head)})")
    return "｜".join(items)


def build_md(dest: Path, meta, summary, segs, frames, map_png=None) -> str:
    L = [f"# {meta['title']}", ""]
    L += [f"- 來源：{meta['url']}",
          f"- 平台 / 上傳者：{meta['platform']} / {meta.get('uploader', '')}",
          f"- {LENGTH_LABEL.get(meta.get('media_type'), '長度')}：{meta.get('duration', '')}",
          f"- 逐字稿來源：{meta.get('transcript_source', '')}",
          f"- 更新日期：{meta.get('last_updated', '')}"]
    if meta.get("original_title"):
        note = "（佔位標題，新標題為依內容自擬）" if PLACEHOLDER_TITLE_RE.search(meta["original_title"]) else ""
        L.insert(3, f"- 原標題：{meta['original_title']}{note}")  # right after 來源: the foreign / placeholder title the Chinese one replaced
    if meta.get("keywords"):
        L.append("- **關鍵字：** " + " ".join(f"#{k}" for k in meta["keywords"]))
    L.append("")
    if meta.get("video_type") == "exercise":
        L += [EXERCISE_NOTICE, ""]
    L += ["## 摘要與名詞說明", "", close_open_fence(strip_h1(summary).strip()), ""]
    if (chart := find_chart(dest)):
        L += ["## 總結圖表", "", f"![總結圖表]({chart})", "",
              f"- 原圖：[{chart}]({chart})；圖表為整理者依影片歸納，用語不一定是影片原話；影片中的主張未查證。", ""]
    if meta.get("sop_mode") != "off":
        L += sop_lines(dest, frames)
    sup = supplement_lines(dest)
    has_map = bool(map_png)
    if has_map:
        L += ["## 思維導圖", "", "![思維導圖](mindmap.png)", "",
              "- 原圖：[mindmap.png](mindmap.png)；文字大綱：[mindmap.md](mindmap.md)（與本報告同資料夾）", ""]
    L += gallery(meta, segs, frames)[0]
    L += sup  # appendix: what the video does not show (post text, links, cut-off screen text), read after the content
    if meta.get("known_asr_errors"):
        L += ["## 已知轉錄錯誤", "", "| 時間 | 聽成 | 應為 |", "|---|---|---|"]
        for e in meta["known_asr_errors"]:
            L.append(f"| {e['time']} | {e['heard']} | {e['expected']} |")
        L.append("")
    index = section_index(L)
    if index:
        at = L.index("", 2)  # the blank line that ends the header list (L[1] is the one after the title)
        L[at:at] = ["", index]
    return "\n".join(L)


def sop_md(dest: Path, meta, frames):
    """Standalone SOP document (no transcript): title, source, then the SOP chapters one heading level up."""
    if meta.get("sop_mode") == "off":
        return None
    lines = sop_lines(dest, frames)
    if not lines:
        return None
    body = ["## " + l[4:] if l.startswith("### ") else l for l in lines[2:]]
    head = [f"# {meta['title']}：操作 SOP", "",
            f"- 來源：{meta['url']}（步驟後標註影片時間）",
            f"- 更新日期：{meta.get('last_updated', '')}",
            "- 說明：本文由影片整理；影片中的價格、硬體需求與效果為講者主張，未查證。", ""]
    return "\n".join(head + body)


def sop_name(meta) -> str:
    """Readable file stem for the SOP outputs: '<video title>_操作SOP' (characters Windows forbids removed)."""
    safe = re.sub(r'[\\/:*?"<>|]', "", meta["title"]).strip()[:60].strip() or "video"
    return f"{safe}_操作SOP"


def build_kb(dest: Path, meta, frames):
    """Portable knowledge-base bundle for Obsidian/Notion: kb/<title>.md (YAML frontmatter) + kb/attachments/.

    Images get stable names from their video time (step-MMSS.jpg) and relative links, so the folder can be copied
    anywhere and survives the renumbering of frames/ on a rerun. Returns the .md path, or None when there is no SOP.
    """
    import shutil
    kb = dest / "kb"
    # kb/ may be opened as an Obsidian vault (.obsidian/, the user's own notes): remove only what we generated
    for old in [*kb.glob("*_操作SOP.md"), *(kb / "attachments").glob("step-*.jpg")]:
        old.unlink(missing_ok=True)
    for d in (kb / "attachments", kb):  # drop the folders only if nothing else lives there
        if d.is_dir() and not any(d.iterdir()):
            d.rmdir()
    body = sop_md(dest, meta, frames)
    if not body:
        return None
    t_of = {f["file"]: f["t"] for f in frames if f.get("file") and f.get("t")}
    (kb / "attachments").mkdir(parents=True, exist_ok=True)

    def repl(m):
        src = dest / "frames" / m.group(2)
        if not src.exists():
            return m.group(0)
        name = "step-" + t_of.get(m.group(2), m.group(2).rsplit(".", 1)[0]).replace(":", "") + ".jpg"
        shutil.copyfile(src, kb / "attachments" / name)
        return f"![{m.group(1)}](attachments/{name})"

    body = re.sub(r"!\[([^\]]*)\]\(frames/([^)]+)\)", repl, body)
    tags = ["sop", "tutorial"]
    for k in meta.get("keywords", []):  # Obsidian tag: letters/digits/_/-//, not purely numeric
        tag = re.sub(r"[^\w/-]+", "-", k.strip()).strip("-/")
        if tag and not tag.isdigit() and tag not in tags:
            tags.append(tag)
    q = lambda v: json.dumps(str(v), ensure_ascii=False)  # a JSON string is a valid YAML scalar: no escaping surprises
    front = ["---", f"title: {q(meta['title'] + '：操作 SOP')}", "type: sop", f"source: {q(meta['url'])}",
             f"platform: {q(meta.get('platform', ''))}", f"video_id: {q(meta.get('video_id', ''))}",
             f"date: {q(meta.get('last_updated', ''))}", "tags:"] + [f"  - {q(t)}" for t in tags] + ["---", ""]
    out = kb / f"{sop_name(meta)}.md"
    out.write_text("\n".join(front) + body + "\n", encoding="utf-8")
    return out


# ---------- Markdown -> docx (small subset: headings, tables, bullets, > notices, images, **bold**, `code`) ----------

def set_font(run, size=None, bold=None, mono=False):
    name = "Consolas" if mono else CJK_FONT
    run.font.name = name
    rpr = run._element.get_or_add_rPr()
    rpr.rFonts.set(qn("w:eastAsia"), CJK_FONT)
    if size:
        run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold


URL_RE = re.compile(r"https?://[A-Za-z0-9._~:/?#@!$&'*+,;=%-]+")


def add_hyperlink(par, url, size, label=None):
    """Append a real clickable hyperlink run to a python-docx paragraph."""
    rid = par.part.relate_to(url, "http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink", is_external=True)
    link = OxmlElement("w:hyperlink")
    link.set(qn("r:id"), rid)
    run = OxmlElement("w:r")
    rpr = OxmlElement("w:rPr")
    for tag, attrs in (("w:rStyle", {"w:val": "Hyperlink"}), ("w:color", {"w:val": "0563C1"}), ("w:u", {"w:val": "single"}),
                       ("w:sz", {"w:val": str(int(size * 2))})):
        el = OxmlElement(tag)
        for k, v in attrs.items():
            el.set(qn(k), v)
        rpr.append(el)
    run.append(rpr)
    text = OxmlElement("w:t")
    text.text = label or url
    run.append(text)
    link.append(run)
    par._p.append(link)


def add_inline(par, text, size=10.5, local=frozenset()):
    """**bold**, `code`, URLs and [label](target) links; a target named in `local` (a file next to the docx, e.g.
    mindmap.md) becomes a relative hyperlink, any other non-URL target stays plain text."""
    for tok in re.split(r"(\[[^\]]+\]\((?:[^()\s]|\([^()\s]*\))+\)|\*\*[^*]+\*\*|`[^`]+`|https?://[A-Za-z0-9._~:/?#@!$&'*+,;=%-]+)", text):
        if not tok:
            continue
        if (lm := re.fullmatch(r"\[([^\]]+)\]\(((?:[^()\s]|\([^()\s]*\))+)\)", tok)):
            label, target = lm.groups()
            if URL_RE.fullmatch(target) or target in local:  # a local file opens next to the docx
                add_hyperlink(par, target, size, label)
            elif target.startswith("#"):  # an in-page anchor (the section index): plain text in Word
                set_font(par.add_run(label), size)
            else:
                set_font(par.add_run(label), size, mono=True)
        elif URL_RE.fullmatch(tok):
            add_hyperlink(par, tok, size)
        elif tok.startswith("**"):
            set_font(par.add_run(tok[2:-2]), size, bold=True)
        elif tok.startswith("`"):
            set_font(par.add_run(tok[1:-1]), size - 1, mono=True)
        else:
            set_font(par.add_run(tok), size)


def crop_dark_borders(im, threshold=16, min_trim=0.05):
    """Trim near-black letterbox / pillarbox bars (e.g. a notebook recorded in the middle of a wide frame).

    Only bars wider than min_trim of the image are cut, so normal dark-edged frames stay as they are. The saved frame
    files are not changed; this only affects the picture inserted into the docx.
    """
    gray = im.convert("L")
    w, h = gray.size
    px = gray.load()
    step_y, step_x = max(1, h // 60), max(1, w // 60)

    def col_dark(x):
        return max(px[x, y] for y in range(0, h, step_y)) <= threshold

    def row_dark(y):
        return max(px[x, y] for x in range(0, w, step_x)) <= threshold

    left = next((x for x in range(w) if not col_dark(x)), 0)
    right = next((x for x in range(w - 1, -1, -1) if not col_dark(x)), w - 1) + 1
    top = next((y for y in range(h) if not row_dark(y)), 0)
    bottom = next((y for y in range(h - 1, -1, -1) if not row_dark(y)), h - 1) + 1
    if right <= left or bottom <= top:
        return im  # an all-dark frame: leave it alone
    left = left if left >= w * min_trim else 0
    right = right if w - right >= w * min_trim else w
    top = top if top >= h * min_trim else 0
    bottom = bottom if h - bottom >= h * min_trim else h
    return im.crop((left, top, right, bottom)) if (left, top, right, bottom) != (0, 0, w, h) else im


def add_diagram(doc, pil, max_w_cm=16, page_h_cm=22, min_px_per_cm=60, max_shrink=1.4):
    """A text-heavy diagram (PNG, no JPEG ringing): full text width without upscaling past min_px_per_cm. A map at most
    max_shrink times a page tall is shrunk onto one page; a taller one is cut into page-high pieces at blank rows
    instead of being shrunk until its text is unreadable."""
    import io
    w, h = pil.size
    width_cm = min(max_w_cm, w / min_px_per_cm)
    if h * width_cm / w <= page_h_cm * max_shrink:
        width_cm = min(width_cm, page_h_cm * w / h)
    step = int(page_h_cm * w / width_cm)
    gray = pil.convert("L")
    top = 0
    while top < h:
        cut = min(h, top + step)
        if cut < h:  # move the cut up to a blank row so no text line is split
            for y in range(cut, max(top + step // 2, top + 1), -1):
                if gray.crop((0, y, w, y + 1)).getextrema()[0] >= 250:
                    cut = y
                    break
        buf = io.BytesIO()
        pil.crop((0, top, w, cut)).save(buf, "PNG")
        buf.seek(0)
        doc.add_picture(buf, width=Cm(width_cm))
        doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
        top = cut


def md_to_docx(dest: Path, md: str, out: Path, kw=None, max_img_h=9, diagrams=frozenset(), local=frozenset()):
    """diagrams: image paths (as written in the markdown) laid out by add_diagram; local: link targets that are files
    next to the docx and become relative hyperlinks."""
    doc = Document()
    sec = doc.sections[0]
    sec.left_margin = sec.right_margin = Cm(2)
    for name, size in (("Normal", 10.5), ("Heading 1", 20), ("Heading 2", 15), ("Heading 3", 12)):
        st = doc.styles[name]
        st.font.name = CJK_FONT
        st.element.rPr.rFonts.set(qn("w:eastAsia"), CJK_FONT)
        st.font.size = Pt(size)

    lines = md.splitlines()
    i = 0
    while i < len(lines):
        line = lines[i]
        if (fm := FENCE_OPEN.match(line)):  # fenced block (``` or ~~~): verbatim, indented, monospace
            marker = fm.group(1)
            i += 1
            while i < len(lines) and not fence_close(marker, lines[i]):
                par = doc.add_paragraph()
                par.paragraph_format.left_indent = Cm(0.8)
                par.paragraph_format.space_after = Pt(0)
                set_font(par.add_run(lines[i]), 10, mono=True)
                i += 1
            i += 1
            doc.add_paragraph()
            continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            ncol = max(len(r) for r in rows)
            t = doc.add_table(rows=len(rows), cols=ncol)
            t.style = "Table Grid"
            for r, row in enumerate(rows):
                for c in range(ncol):
                    cell = t.cell(r, c)
                    cell.text = ""
                    par = cell.paragraphs[0]
                    add_inline(par, row[c] if c < len(row) else "", 9.5, local)
                    if r == 0:
                        for run in par.runs:
                            run.bold = True
            doc.add_paragraph()
            continue
        m = re.match(r"^(#{1,3})\s+(.*)$", line)
        if m:
            doc.add_heading(m.group(2), level=len(m.group(1)))
        elif (im := re.match(r"^!\[[^\]]*\]\(([^)]+)\)$", line.strip())):
            img = dest / im.group(1)
            if img.is_file():
                from PIL import Image
                import io
                if im.group(1) in diagrams:
                    add_diagram(doc, Image.open(img).convert("RGB"))
                    i += 1
                    continue
                pil = crop_dark_borders(Image.open(img).convert("RGB"))
                w, h = pil.size
                # portrait (vertical) videos: cap height at 7 cm; landscape/screen recordings: up to max_img_h cm tall, 16 cm wide
                width_cm = min(12, 7 * w / h) if h > w else min(16, max_img_h * w / h)
                buf = io.BytesIO()  # re-encode: some ffmpeg JPEGs lack a JFIF header that python-docx requires
                pil.save(buf, "JPEG", quality=90)
                buf.seek(0)
                doc.add_picture(buf, width=Cm(width_cm))
                doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
        elif line.startswith("> "):  # a one-line notice (e.g. the exercise safety notice): plain paragraph, no marker
            add_inline(doc.add_paragraph(), line[2:].strip(), local=local)
        elif line.lstrip().startswith("- "):  # also indented sub-items under a numbered step
            add_inline(doc.add_paragraph(style="List Bullet"), line.lstrip()[2:], local=local)
        elif line.strip():
            add_inline(doc.add_paragraph(), line.strip(), local=local)
        i += 1
    if kw:
        doc.core_properties.keywords = ", ".join(kw)
    doc.save(str(out))


def build(dest: Path, docx=None):
    """Write <stem>_report.md (and the SOP .md + kb/ when there is an SOP), plus the Word copies when asked.

    docx: True = write them; False = no Word copies (existing ones are removed); None (default) = keep what the
    folder already has: the Word copies are rebuilt only if a *_report.docx is already there, so a committed docx
    never silently disappears and never goes stale."""
    if docx is None:
        docx = any(dest.glob("*_report.docx"))
    meta, summary, segs, frames = load(dest)
    try:  # the map is optional: a font or drawing failure must not cost the whole report
        map_png = mindmap.ensure(dest, meta)
    except Exception as e:  # noqa: BLE001
        print(f"WARNING: mind map skipped ({type(e).__name__}: {e})", file=sys.stderr)
        map_png = None
    md = build_md(dest, meta, summary, segs, frames, map_png)
    stem = file_stem(dest)
    for old in ("report.md", "report.docx", *dest.glob("*_report.*"), *dest.glob("*_sop.*"), *dest.glob("*_操作SOP.*")):  # drop stale / legacy names
        (old if isinstance(old, Path) else dest / old).unlink(missing_ok=True)  # glob() already includes dest
    out_md, out_docx = dest / f"{stem}_report.md", dest / f"{stem}_report.docx"
    out_md.write_text(md, encoding="utf-8")
    local = frozenset(p.name for p in dest.iterdir() if p.is_file())
    outs = [out_md]
    if docx:
        md_to_docx(dest, md, out_docx, meta.get("keywords"), diagrams=frozenset({"mindmap.png", find_chart(dest) or LEGACY_CHART}), local=local)
        outs.append(out_docx)
    standalone = sop_md(dest, meta, frames)
    if standalone:
        s_md, s_docx = dest / f"{sop_name(meta)}.md", dest / f"{sop_name(meta)}.docx"
        s_md.write_text(standalone, encoding="utf-8")
        outs.append(s_md)
        if docx:
            md_to_docx(dest, standalone, s_docx, meta.get("keywords"), max_img_h=6.5, local=local)  # many step shots: keep them compact
            outs.append(s_docx)
    build_kb(dest, meta, frames)  # also clears a stale kb/ when there is no SOP
    return tuple(outs)


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser(description="Rebuild the report of one archived folder.")
    ap.add_argument("folder")
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--docx", dest="docx", action="store_true", default=None,
                   help="also write the Word copies (*_report.docx, *_操作SOP.docx); default: only if the folder already has them")
    g.add_argument("--no-docx", dest="docx", action="store_false", help="remove the Word copies and write Markdown only")
    args = ap.parse_args()
    for p in build(Path(args.folder), docx=args.docx):
        print("wrote", p)
