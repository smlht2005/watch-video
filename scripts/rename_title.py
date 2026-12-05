#!/usr/bin/env python3
"""改標題：把外語（或沒有意義的佔位）標題換成中文標題，連同資料夾名、報告檔名與 Obsidian 筆記一起改。

不重跑 watch_archive.py（重跑會重新下載、清空 frames/、覆蓋逐字稿）；只改標題與檔名。預設只列出「舊標題 → 新標題」
對照表（dry-run）；確認後加 --apply 才執行。

Usage:
  python3 scripts/rename_title.py --video <資料夾或影片ID> --title "新的中文標題" [--apply]
  python3 scripts/rename_title.py --map titles.json [--apply]      # {"<資料夾或影片ID>": "<新中文標題>", ...}

規則：新標題必須含中文、用繁體；專有名詞可保留英文。原標題存進 meta.json 的 original_title（報告表頭多一行「原標題」，
Obsidian 影片筆記的 aliases 保留它，舊的 [[原標題]] 連結仍找得到）。

做的事（--apply）：改 meta.json 的 title／title_override／original_title（保留結尾換行，不動其他欄位）、資料夾改名
（<標題>_<日期>_<平台>__<影片ID>，標題最多 40 字、標點改連字號）、本機 media/ 的影片檔同步改名、重建報告（舊檔名的報告與
操作 SOP 自動清掉）、重建 watch-output/index.md、重匯 Obsidian（影片筆記檔名跟著改，舊檔由 manifest 清掉），最後掃
vault 的 [[連結]] 有沒有壞掉。知識點筆記以知識點標題命名，不受影響。
不會自動 commit、也不會開 PR。
"""
import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_report as br  # noqa: E402
import move_category as mc  # noqa: E402
import obsidian_export as oe  # noqa: E402
import watch_archive as wa  # noqa: E402

CJK = re.compile(r"[一-鿿]")


def check_title(title: str):
    """Why `title` is not acceptable as a Chinese title, or None."""
    t = (title or "").strip()
    if not t:
        return "標題是空的"
    if not CJK.search(t):
        return "標題必須含中文"
    if wa.to_traditional(t) != t:
        return "標題要用繁體中文"
    if re.search(r'[\\/:*?"<>|]', t):
        return "標題不能含 \\ / : * ? \" < > |"
    return None


def resolve_folder(key: str) -> Path:
    """A video folder from a path, a folder name, or a video ID."""
    for cand in (Path(key), wa.OUT_ROOT / key):
        if (cand / "meta.json").is_file():
            return cand.resolve()
    hits = [d for d in wa.find_dirs(key) if (d / "meta.json").is_file()]
    if len(hits) == 1:
        return hits[0].resolve()
    sys.exit(f"找不到影片資料夾（給資料夾路徑或影片 ID）：{key}" if not hits else f"不只一個資料夾對到：{key}")


def new_folder(folder: Path, title: str) -> Path:
    _, date, platform, vid = br.parse_folder_name(folder.name)
    return folder.parent / br.make_folder_name(date, platform, wa.clean_title(title), vid)


def plan_of(pairs):
    """[(folder, meta, trailing newline, old title, new title, new folder)] for the pairs that really change; exits on a bad title or a name clash."""
    out, errors = [], []
    for key, title in pairs:
        folder = resolve_folder(key)
        meta, nl = mc.read_meta(folder)
        title = title.strip()
        why = check_title(title)
        if why:
            errors.append(f"{folder.name[:40]}：{why}（{title!r}）")
            continue
        if title == meta.get("title"):
            print(f"略過（標題已經是這個）：{folder.name[:50]}")
            continue
        dest = new_folder(folder, title)
        if dest != folder and dest.exists():
            errors.append(f"{folder.name[:40]}：目標資料夾已存在：{dest.name}")
            continue
        out.append((folder, meta, nl, meta.get("title", ""), title, dest))
    if errors:
        sys.exit("未改任何東西，請先修正：\n  " + "\n  ".join(errors))
    names = [d for *_, d in out]
    if len(set(names)) != len(names):
        sys.exit("未改任何東西：有兩支影片的新資料夾名稱相同，請換標題")
    return out


def apply_one(folder: Path, meta: dict, nl: bool, old: str, new: str, dest: Path) -> Path:
    old_stem = br.file_stem(folder)
    meta["original_title"] = meta.get("original_title") or old
    meta["title"] = meta["title_override"] = new
    mc.write_meta(folder, meta, nl)
    if dest != folder:
        folder.rename(dest)
    new_stem = br.file_stem(dest)
    media = dest / "media"
    if old_stem != new_stem and media.is_dir():  # 本機影片檔（gitignore）也跟著改名，--keep-media 才找得到
        for p in media.glob(f"{old_stem}_video.*"):
            p.rename(media / f"{new_stem}_video{p.suffix}")
    br.build(dest)  # 舊檔名的報告與操作 SOP 由 build() 清掉；已有 docx 才一併更新
    return dest


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--video", help="影片資料夾（路徑、資料夾名或影片 ID）")
    ap.add_argument("--title", help="新的中文標題（與 --video 一起用）")
    ap.add_argument("--map", help='JSON 檔：{"<資料夾或影片ID>": "<新中文標題>"}，一次改多支')
    ap.add_argument("--apply", action="store_true", help="真的執行（沒加就只列出對照表）")
    ap.add_argument("--vault", default=None, help="自己的 vault（同 obsidian_export.py）；預設是 repo 內的 obsidian-vault/")
    args = ap.parse_args(argv)
    if bool(args.map) == bool(args.video):
        sys.exit("give either --video <folder> --title <新標題> or --map <file.json>")
    if args.map:
        data = json.loads(Path(args.map).read_text(encoding="utf-8"))
        pairs = list(data.items())
    else:
        if not args.title:
            sys.exit("--video 要搭配 --title")
        pairs = [(args.video, args.title)]
    plan = plan_of(pairs)
    if not plan:
        sys.exit("沒有需要改的影片")

    print(f"改標題：{'(dry-run，加 --apply 才執行)' if not args.apply else '執行中'}")
    for i, (folder, meta, nl, old, new, dest) in enumerate(plan, 1):
        print(f"  {i}. {old}\n     → {new}")
        print(f"     資料夾：{folder.name[:60]}\n          → {dest.name[:60]}")
        k = mc.confirmed_points(folder)
        if k:
            print(f"     （已確認知識點 {k} 則，筆記以知識點標題命名，不受影響）")
    print(f"  共 {len(plan)} 支影片")
    if not args.apply:
        return

    vault = Path(args.vault) / "watch-archive" if args.vault else oe.DEFAULT_VAULT
    before = set(mc.broken_links(vault)) if vault.exists() else set()
    dests = [apply_one(*item) for item in plan]
    try:
        wa.update_index()
        for d in dests:
            oe.export(d, vault, False)
        oe.write_index(vault)
    except Exception as exc:  # 資料夾已改名、後續步驟失敗：給復原指令
        print(f"ERROR：資料夾已改名，但後續步驟失敗：{exc}", file=sys.stderr)
        print("復原：git checkout -- . && git clean -fd watch-output obsidian-vault；或修好原因後對各資料夾重跑 "
              "python3 scripts/obsidian_export.py <資料夾>，並檢查 watch-output/index.md", file=sys.stderr)
        sys.exit(1)
    bad = [b for b in mc.broken_links(vault) if b not in before]
    print(f"完成：改了 {len(plan)} 支影片的標題與檔名；改標題造成的新壞連結 {len(bad)} 條")
    for path, link in bad[:20]:
        print(f"  壞連結：{path} → [[{link}]]")
    print("未 commit、未開 PR；請檢查 git diff 後再 commit。")


if __name__ == "__main__":
    main()
