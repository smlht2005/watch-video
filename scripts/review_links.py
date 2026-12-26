#!/usr/bin/env python3
"""Print GitHub links for the user to confirm an archived report before any PR / merge (.claude/skills/watch-archive/references/deliver.md, step 7).

The branch must already be pushed. Links point at the branch, so they work before the PR is merged.

Usage: python3 scripts/review_links.py watch-output/<領域>/<資料夾> [--skip-second-pass] [--reply] [--ref main]

--ref <分支>：連結改指向該分支（合併後用 --ref main 給 main 上的報告連結）。
--reply：印出固定格式的回覆骨架（連結與知識點候選已填好，報告連結永遠第一個；只留「這次做了什麼」與「需要你確認的判斷」兩段給 Claude 填）。

閘門：2026-11-21 起歸檔的影片，meta.json 沒有 second_pass.done 就不印確認連結（先做第二輪逐行校稿，
再 python3 scripts/proofread_check.py <資料夾> --mark-done --fixes N）；更早歸檔的只印警告。
"""
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote

# 固定的輸出順序與標籤（2026-12-01）：報告永遠第一個。以前用檔名排序，檔名改成「標題_日期_平台__ID_report.md」後，
# 報告在清單中的位置隨標題首字而變（數字／英文／中文排序不同），回覆時被 sed／head 截掉就沒了報告連結。
FIXED_ORDER = (
    ("報告（report.md）", lambda n: n.endswith("_report.md")),
    ("報告（report.docx）", lambda n: n.endswith("_report.docx")),
    ("摘要（summary.md）", lambda n: n == "summary.md"),
    ("校正記錄（meta.json 的 known_asr_errors）", lambda n: n == "meta.json"),
    ("中譯（transcript.zh.md）", lambda n: n == "transcript.zh.md"),
    ("補充資料（supplement.md）", lambda n: n == "supplement.md"),
    ("SOP（md）", lambda n: n.endswith("_操作SOP.md")),
    ("SOP（docx）", lambda n: n.endswith("_操作SOP.docx")),
    ("SOP 原稿（sop.md）", lambda n: n == "sop.md"),
    ("思維導圖（mindmap.md）", lambda n: n == "mindmap.md"),
    ("思維導圖（mindmap.png）", lambda n: n == "mindmap.png"),
    ("總結圖表（png）", lambda n: n == "chart.png" or n.endswith("_總結圖.png")),
    ("知識點候選（knowledge.md）", lambda n: n == "knowledge.md"),
    ("概念連結（links.md）", lambda n: n == "links.md"),
)


def labelled_files(names) -> list:
    """[(label, filename)] in FIXED_ORDER; a file matching no rule is dropped, the report row is always first when present."""
    names = sorted(names)  # a list, so a generator argument is not exhausted by the first rule
    out = []
    for label, match in FIXED_ORDER:
        out += [(label, n) for n in names if match(n)]
    return out


def repo_slug(remote_url: str) -> str:
    """owner/repo from an https/ssh remote, including the local-proxy form http://.../git/owner/repo."""
    m = re.search(r"[:/]([^/:]+/[^/]+?)(?:\.git)?/?$", remote_url.strip())
    if not m:
        raise ValueError(f"cannot read owner/repo from remote '{remote_url}'")
    return m.group(1)


def build_links(slug: str, branch: str, folder: str, files) -> list:
    """files: filenames (label = the name) or (label, filename) pairs."""
    base = f"https://github.com/{slug}"
    b = quote(branch, safe="/")
    out = [("資料夾", f"{base}/tree/{b}/{quote(folder)}")]
    for f in files:
        label, name = f if isinstance(f, tuple) else (f, f)
        out.append((label, f"{base}/blob/{b}/{quote(folder + '/' + name)}"))
    if branch != "main":  # 指向 main（合併後）時沒有差異可看
        out.append(("與 main 的差異（開 PR 前看這個）", f"{base}/compare/main...{b}"))
    return out


def wait_confirm_lines(folder: Path) -> list:
    """Lines about waitConfirm/ (local only, gitignored): the index.md path, a warning if it is missing, nothing if no folder."""
    wc = folder.resolve() / "waitConfirm"
    if not wc.is_dir():
        return []
    index = wc / "index.md"
    if not index.is_file():
        return [f"WARNING: {wc} 沒有 index.md（上次剪音檔可能中斷），請重跑 clip_check.py --wait-confirm"]
    return [f"待確認音檔（本機）: {index}", "  GitHub 上看不到這些音檔，要在本機打開 index.md 點 ▶ 重聽"]


def candidate_lines(folder: Path) -> list:
    """列出 knowledge.md「## 候選」區的知識點標題（編號），供使用者用編號確認。"""
    f = folder / "knowledge.md"
    if not f.exists():
        return []
    out, in_cand = [], False
    for line in f.read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            in_cand = line.strip() == "## 候選"
        elif in_cand and line.startswith("### "):
            out.append(f"  {len(out) + 1}. {line[4:].strip()}")
    return ["知識點候選（請用編號回覆：確認 1,3／刪 2／改 4）："] + out if out else []


GATE_FROM = "2026-11-21"  # 這天起歸檔的影片必須完成第二輪校稿才給確認連結



def suspected_lines(folder: Path) -> list:
    """meta.json known_asr_errors 裡 status 為 suspected 的項目（時間、聽到→應為、說明），供使用者確認；沒有就回空清單。"""
    try:
        items = json.loads((folder / "meta.json").read_text(encoding="utf-8")).get("known_asr_errors") or []
    except (OSError, ValueError):
        return []
    out = []
    for e in items:
        if isinstance(e, dict) and e.get("status") == "suspected":
            out.append(f"  - {e.get('time', '')}｜{e.get('heard', '')} → {e.get('expected', '')}｜{e.get('note', '')}")
    return out

def second_pass_status(folder: Path):
    """回傳 (done, enforced)。"""
    try:
        meta = json.loads((folder / "meta.json").read_text(encoding="utf-8"))
    except Exception as exc:  # 讀不到 meta.json 就不能判斷閘門，不要悄悄放行
        sys.exit(f"ERROR: 讀不到 {folder}/meta.json，無法檢查第二輪校稿閘門：{exc}")
    done = bool((meta.get("second_pass") or {}).get("done"))
    first = meta.get("first_archived") or ""
    enforced = first == "" or first >= GATE_FROM  # 沒有 first_archived 視為新影片，照樣把關
    return done, enforced


REPLY_TEMPLATE = """## 這次做了什麼
<<Claude 填：影片（平台、時長）、領域、逐字稿來源、分段數、校正與第二輪校稿結果；3–6 行>>

## 連結
{links}
{extra}
## 知識點候選
{cands}

## 存疑校正（known_asr_errors；連結見上方「校正記錄」）
{suspected}

## 需要你確認的判斷
<<Claude 填：標題、領域、標「推測」的校正、數字與主張未查證；沒有就寫「無」>>

## 目前狀態
已 push 到 `{branch}`；你確認前不開 PR、不 merge。"""


def reply_block(links, extra, cands, branch, suspected=()) -> str:
    """固定格式的回覆骨架。連結一律是 markdown 清單、報告連結第一個；候選清單原樣（沒有候選時明說）。"""
    rows = [f"- [{label}]({url})" for label, url in links]
    return REPLY_TEMPLATE.format(
        links="\n".join(rows),
        extra=("\n" + "\n".join(extra) + "\n") if extra else "",
        cands="\n".join(cands) if cands else "（無候選；內容過少時說明理由）",
        suspected="\n".join(suspected) if suspected else "（無存疑項目）",
        branch=branch)


def main():
    argv = sys.argv[1:]
    ref = ""
    if "--ref" in argv:
        i = argv.index("--ref")
        ref = argv[i + 1] if i + 1 < len(argv) else ""
        if not ref or ref.startswith("--"):
            sys.exit("--ref 後面要接分支名（例如 --ref main）")
        del argv[i:i + 2]
    args = [a for a in argv if not a.startswith("--")]
    skip = "--skip-second-pass" in argv
    if len(args) != 1:
        sys.exit(__doc__)
    folder = Path(args[0])
    done, enforced = second_pass_status(folder)
    if not done:
        msg = ("第二輪逐行校稿尚未完成（meta.json 沒有 second_pass.done）：先跑 python3 scripts/proofread_check.py "
               f"{args[0]} 看機械提示，用 Read 逐行重讀並修正，再加 --mark-done --fixes N。")
        if enforced and not skip:
            sys.exit("ERROR: " + msg + "（要略過加 --skip-second-pass）")
        print("WARNING: " + msg, file=sys.stderr)
    rel = folder.resolve().relative_to(Path.cwd().resolve()).as_posix()
    files = labelled_files(p.name for p in folder.iterdir() if p.is_file())
    if not any(label.startswith("報告（report.md）") for label, _ in files):
        print("WARNING: 資料夾裡找不到 *_report.md：先跑 python3 scripts/build_report.py " + args[0] + "，不要在沒有報告連結的情況下回覆。", file=sys.stderr)
    run = lambda *a: subprocess.run(a, capture_output=True, text=True, check=True).stdout.strip()
    branch = ref or run("git", "branch", "--show-current")
    links = build_links(repo_slug(run("git", "remote", "get-url", "origin")), branch, rel, files)
    extra = wait_confirm_lines(folder)
    cands = candidate_lines(folder)
    if "--reply" in argv:
        print(reply_block(links, extra, cands, branch, suspected_lines(folder)))
        return
    for label, url in links:
        print(f"{label}: {url}")
    for line in extra:
        print(line)
    for line in cands:
        print(line)

if __name__ == "__main__":
    main()
