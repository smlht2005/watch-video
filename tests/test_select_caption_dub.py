"""Caption choice for YouTube videos with an auto-dubbed audio track. Run: python3 -m unittest discover -s tests -v

YouTube can add an English AI dub (``dubbed-auto``) to a Chinese video; its English ASR is then listed as ``en-orig``
even though the original audio is Chinese. Using it archives the dub, not what the speaker said, so when the original
audio track's language disagrees with the ``-orig`` caption, no caption is chosen and Whisper transcribes the original
audio (which the media download already picks).
"""
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / ".claude/skills/watch/scripts"))
import download  # noqa: E402

CAP = [{"ext": "vtt", "url": "https://example.invalid/c"}]


def audio(lang, pref, note):
    return {"format_id": "x", "vcodec": "none", "acodec": "opus", "language": lang,
            "language_preference": pref, "format_note": note}


def info(*, language, formats, auto_keys, subs=None):
    return {"extractor_key": "Youtube", "language": language, "formats": formats,
            "automatic_captions": {k: CAP for k in auto_keys}, "subtitles": subs or {}}


DUBBED_ZH = info(
    language="zh-Hant",
    formats=[audio("zh-Hant", 10, "Chinese (Traditional) original (default), medium"),
             audio("en-US", 5, "English (US) (default), medium"),
             audio("en-US", -1, "English (US), medium")],
    auto_keys=["en-orig", "en", "zh-Hant", "zh-Hans", "ja"],
)


class AutoDub(unittest.TestCase):
    def test_dubbed_chinese_video_skips_english_orig_caption(self):
        self.assertIsNone(download.select_caption(DUBBED_ZH))

    def test_original_audio_language_from_formats_when_info_language_missing(self):
        v = dict(DUBBED_ZH, language=None)
        self.assertIsNone(download.select_caption(v))

    def test_plain_english_video_still_uses_en_orig(self):
        v = info(language="en", formats=[audio("en", 10, "English original (default), medium")],
                 auto_keys=["en-orig", "en", "zh-Hant"])
        self.assertEqual(download.select_caption(v)["key"], "en-orig")

    def test_chinese_video_with_zh_orig_caption_unchanged(self):
        v = info(language="zh-Hant", formats=[audio("zh-Hant", 10, "Chinese original, medium")],
                 auto_keys=["zh-Hant-orig", "zh-Hant", "en"])
        self.assertEqual(download.select_caption(v)["key"], "zh-Hant-orig")

    def test_no_audio_language_evidence_keeps_old_behaviour(self):
        v = info(language=None, formats=[], auto_keys=["en-orig", "en"])
        self.assertEqual(download.select_caption(v)["key"], "en-orig")

    def test_manual_subtitles_still_win(self):
        v = dict(DUBBED_ZH, subtitles={"zh-TW": CAP})
        self.assertEqual(download.select_caption(v)["key"], "zh-TW")

    def test_explicit_language_request_is_honoured(self):
        track = download.select_caption(DUBBED_ZH, "en")
        self.assertIsNotNone(track)
        self.assertEqual(track["language"], "en")

    def test_regional_variants_of_same_language_are_not_a_mismatch(self):
        v = info(language="en-US", formats=[audio("en-US", 10, "English (US) original, medium")],
                 auto_keys=["en-orig", "en"])
        self.assertEqual(download.select_caption(v)["key"], "en-orig")


if __name__ == "__main__":
    unittest.main()
