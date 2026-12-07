"""static_post_hint: a video with no speech (empty or only Whisper silence hallucinations) and a still picture
gets a hint to archive it as a 1-page carousel instead."""
import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import watch_archive as wa  # noqa: E402


class StaticHint(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.d = Path(tmp.name)
        (self.d / "frames").mkdir()

    def frames(self, *colors):
        from PIL import Image, ImageDraw
        saved = []
        for i, c in enumerate(colors, 1):
            img = Image.new("RGB", (64, 112), "white")
            ImageDraw.Draw(img).rectangle((10, 10, 50, 100), fill=c)
            img.save(self.d / "frames" / f"frame_{i:04d}.jpg")
            saved.append({"file": f"frame_{i:04d}.jpg", "t": f"00:{i:02d}", "reason": "uniform"})
        (self.d / "frames.json").write_text(json.dumps(saved), encoding="utf-8")

    def transcript(self, *lines):
        body = "\n".join(f"[00:{i:02d}] {t}" for i, t in enumerate(lines))
        (self.d / "transcript.md").write_text(f"# t\n\n```\n{body}\n```\n", encoding="utf-8")

    def test_hallucination_only_and_one_frame_gives_hint(self):
        self.frames("black")
        self.transcript("Thank you for watching.")
        hint = wa.static_post_hint(self.d)
        self.assertIn("carousel", hint)
        self.assertIn("Thank you for watching.", hint)

    def test_empty_transcript_and_identical_frames_gives_hint(self):
        self.frames("black", "black", "black")
        self.transcript()
        self.assertIn("carousel", wa.static_post_hint(self.d))

    def test_chinese_hallucinations_count_as_no_speech(self):
        self.frames("black")
        self.transcript("請不吝點贊 訂閱 轉發 打賞支持明鏡與點點欄目", "字幕由Amara.org社區提供")
        self.assertTrue(wa.static_post_hint(self.d))

    def test_speech_means_no_hint(self):
        self.frames("black")
        self.transcript("今天教大家三個拍照的技巧，第一個是光圈")
        self.assertEqual(wa.static_post_hint(self.d), "")

    def test_changing_picture_means_no_hint(self):
        self.frames("black", "red", "blue")
        self.transcript("Thank you for watching.")
        self.assertEqual(wa.static_post_hint(self.d), "")

    def test_missing_files_mean_no_hint(self):
        self.assertEqual(wa.static_post_hint(self.d), "")


if __name__ == "__main__":
    unittest.main()
