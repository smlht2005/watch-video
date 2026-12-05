"""改標題：rename_title.py（外語／佔位標題 → 中文標題）、original_title 的保存與呈現。"""
import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import build_report  # noqa: E402
import obsidian_export  # noqa: E402
import rename_title as rt  # noqa: E402
import watch_archive as wa  # noqa: E402

OLD = "Padmasana is not painful"
FOLDER = "Padmasana-is-not-painful_2026-11-03_Facebook__19wM8h9Hdy"


class Fixture(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.out = self.root / "watch-output"
        p = mock.patch.object(wa, "OUT_ROOT", self.out)
        p.start()
        self.addCleanup(p.stop)
        self.folder = self.out / "養生健身" / "瑜伽" / FOLDER
        (self.folder / "media").mkdir(parents=True)
        self.meta = {"title": OLD, "title_override": "", "title_raw": "raw", "url": "u", "platform": "Facebook",
                     "known_asr_errors": [{"time": "00:01"}], "slides": [{"start": "00:00", "title": "手寫"}]}
        (self.folder / "meta.json").write_text(json.dumps(self.meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        stem = build_report.file_stem(self.folder)
        (self.folder / "media" / f"{stem}_video.mp4").write_bytes(b"x")
        self.vault = self.root / "vault"
        (self.vault / "watch-archive").mkdir(parents=True)

    def run_cli(self, *argv, apply=False):
        out, err = io.StringIO(), io.StringIO()
        mocks = {"build": mock.patch.object(build_report, "build"), "index": mock.patch.object(wa, "update_index"),
                 "export": mock.patch.object(obsidian_export, "export"), "vindex": mock.patch.object(obsidian_export, "write_index")}
        started = {k: m.start() for k, m in mocks.items()}
        for m in mocks.values():
            self.addCleanup(m.stop)
        try:
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                rt.main([*argv, "--vault", str(self.vault)] + (["--apply"] if apply else []))
            code = 0
        except SystemExit as e:
            code = e.code
        return code, out.getvalue(), err.getvalue(), started

    def new_dir(self, title="蓮花坐不痛的做法"):
        return self.folder.parent / build_report.make_folder_name("2026-11-03", "Facebook", wa.clean_title(title), "19wM8h9Hdy")

    def read_meta(self, d):
        return json.loads((d / "meta.json").read_text(encoding="utf-8"))


class CheckTitle(unittest.TestCase):
    def test_accepts_chinese_with_english_proper_nouns(self):
        self.assertIsNone(rt.check_title("Codex 安裝教學（免註冊）"))
        self.assertIsNone(rt.check_title("Kubernetes 入門：Kind 完整新手指南"))

    def test_rejects_non_chinese_empty_simplified_and_unsafe(self):
        for bad in ("", "  ", "Video by someone", "蓮花坐不痛的做法/上", "这个视频讲了什么"):
            self.assertIsNotNone(rt.check_title(bad), bad)


class DryRun(Fixture):
    def test_lists_the_table_and_changes_nothing(self):
        code, out, _, m = self.run_cli("--video", "19wM8h9Hdy", "--title", "蓮花坐不痛的做法")
        self.assertEqual(code, 0)
        self.assertIn(OLD, out)
        self.assertIn("蓮花坐不痛的做法", out)
        self.assertTrue(self.folder.is_dir())
        self.assertFalse(self.new_dir().exists())
        self.assertEqual(self.read_meta(self.folder)["title"], OLD)
        m["build"].assert_not_called()
        m["export"].assert_not_called()


class Apply(Fixture):
    def test_renames_folder_meta_media_and_rebuilds(self):
        old_stem = build_report.file_stem(self.folder)
        code, out, _, m = self.run_cli("--video", str(self.folder), "--title", "蓮花坐不痛的做法", apply=True)
        self.assertEqual(code, 0, out)
        d = self.new_dir()
        self.assertTrue(d.is_dir())
        self.assertFalse(self.folder.exists())
        meta = self.read_meta(d)
        self.assertEqual((meta["title"], meta["title_override"], meta["original_title"]), ("蓮花坐不痛的做法", "蓮花坐不痛的做法", OLD))
        self.assertEqual(meta["known_asr_errors"], self.meta["known_asr_errors"])  # 手寫欄位不動
        self.assertEqual(meta["slides"], self.meta["slides"])
        self.assertTrue((d / "meta.json").read_text(encoding="utf-8").endswith("\n"))
        new_stem = build_report.file_stem(d)
        self.assertTrue((d / "media" / f"{new_stem}_video.mp4").exists())
        self.assertFalse((d / "media" / f"{old_stem}_video.mp4").exists())
        m["build"].assert_called_once_with(d)
        m["index"].assert_called_once()
        self.assertEqual(m["export"].call_args[0][0], d)

    def test_original_title_survives_a_second_rename(self):
        self.run_cli("--video", "19wM8h9Hdy", "--title", "蓮花坐不痛的做法", apply=True)
        self.run_cli("--video", "19wM8h9Hdy", "--title", "蓮花坐怎麼做才不痛", apply=True)
        d = self.new_dir("蓮花坐怎麼做才不痛")
        self.assertEqual(self.read_meta(d)["original_title"], OLD)

    def test_map_renames_several_by_video_id(self):
        other = self.out / "AI" / "Video-by-x_2026-10-13_Instagram__DeJhY7P"
        other.mkdir(parents=True)
        (other / "meta.json").write_text(json.dumps({"title": "Video by x", "platform": "Instagram"}), encoding="utf-8")
        mp = self.root / "m.json"
        mp.write_text(json.dumps({"19wM8h9Hdy": "蓮花坐不痛的做法", "DeJhY7P": "AI 工具示範"}, ensure_ascii=False), encoding="utf-8")
        code, out, _, _ = self.run_cli("--map", str(mp), apply=True)
        self.assertEqual(code, 0, out)
        self.assertTrue(self.new_dir().is_dir())
        self.assertTrue((self.out / "AI" / "AI-工具示範_2026-10-13_Instagram__DeJhY7P").is_dir())


class Refusals(Fixture):
    def assert_untouched(self):
        self.assertTrue(self.folder.is_dir())
        self.assertEqual(self.read_meta(self.folder)["title"], OLD)

    def test_non_chinese_title_is_refused_before_anything_changes(self):
        code, _, _, m = self.run_cli("--video", "19wM8h9Hdy", "--title", "Lotus pose guide", apply=True)
        self.assertNotEqual(code, 0)
        self.assert_untouched()
        m["build"].assert_not_called()

    def test_name_clash_is_refused(self):
        self.new_dir().mkdir(parents=True)
        code, _, _, _ = self.run_cli("--video", "19wM8h9Hdy", "--title", "蓮花坐不痛的做法", apply=True)
        self.assertNotEqual(code, 0)
        self.assert_untouched()

    def test_one_bad_title_in_a_map_changes_none(self):
        other = self.out / "AI" / "Video-by-x_2026-10-13_Instagram__DeJhY7P"
        other.mkdir(parents=True)
        (other / "meta.json").write_text(json.dumps({"title": "Video by x", "platform": "Instagram"}), encoding="utf-8")
        mp = self.root / "m.json"
        mp.write_text(json.dumps({"19wM8h9Hdy": "蓮花坐不痛的做法", "DeJhY7P": "still english"}, ensure_ascii=False), encoding="utf-8")
        code, _, _, _ = self.run_cli("--map", str(mp), apply=True)
        self.assertNotEqual(code, 0)
        self.assert_untouched()
        self.assertTrue(other.is_dir())

    def test_unknown_video_and_same_title(self):
        self.assertNotEqual(self.run_cli("--video", "nope", "--title", "蓮花坐")[0], 0)
        self.assertNotEqual(self.run_cli("--video", "19wM8h9Hdy", "--title", OLD)[0], 0)  # 同標題：沒有要改的


class OriginalTitle(unittest.TestCase):
    def test_kept_when_a_chinese_title_replaces_a_foreign_one(self):
        self.assertEqual(wa.original_title_for("蓮花坐", "Padmasana", ""), "Padmasana")

    def test_not_set_when_nothing_was_replaced_or_the_original_was_chinese(self):
        self.assertEqual(wa.original_title_for("Padmasana", "Padmasana", ""), "")
        self.assertEqual(wa.original_title_for("短標題", "很長的中文標題全文", ""), "")

    def test_remembered_value_wins(self):
        self.assertEqual(wa.original_title_for("新", "Other", "First"), "First")

    def test_placeholder_original_title_is_marked_as_self_written(self):
        for ph in ("Video by good_job_ai", "videoplayback (2).mp4"):
            meta = {"title": "中文標題", "url": "u", "platform": "Drive", "original_title": ph}
            with tempfile.TemporaryDirectory() as t:
                md = build_report.build_md(Path(t), meta, "# 摘要", [], [])
            self.assertIn(f"- 原標題：{ph}（佔位標題，新標題為依內容自擬）", md)
        meta = {"title": "中文標題", "url": "u", "platform": "X", "original_title": "Ryan Carter - A webinar"}
        with tempfile.TemporaryDirectory() as t:
            self.assertNotIn("自擬", build_report.build_md(Path(t), meta, "# 摘要", [], []))

    def test_report_header_and_obsidian_alias(self):
        meta = {"title": "蓮花坐不痛的做法", "url": "u", "platform": "Facebook", "original_title": OLD}
        with tempfile.TemporaryDirectory() as t:
            md = build_report.build_md(Path(t), meta, "# 摘要\n\n內容", [], [])
            lines = md.splitlines()
            self.assertEqual(lines[2][:5], "- 來源：")
            self.assertEqual(lines[3], f"- 原標題：{OLD}")
            self.assertNotIn("原標題", build_report.build_md(Path(t), dict(meta, original_title=""), "# 摘要", [], []))
        with tempfile.TemporaryDirectory() as t:
            dest, vault = Path(t) / "x" / "v_2026-12-02_Facebook__abc", Path(t) / "vault"
            dest.mkdir(parents=True)
            (dest / "meta.json").write_text(json.dumps(dict(meta, video_id="abc", category="AI"), ensure_ascii=False), encoding="utf-8")
            note = obsidian_export.export(dest, vault)[0].read_text(encoding="utf-8")
            front = note.split("---")[1]
            self.assertIn(f'  - "{meta["title"]}"', front)
            self.assertIn(f'  - "{OLD}"', front)


if __name__ == "__main__":
    unittest.main()
