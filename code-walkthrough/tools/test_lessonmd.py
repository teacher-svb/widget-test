#!/usr/bin/env python3
"""Tests for tools/lessonmd.py.   Run: python3 -m unittest discover -s tools -p 'test_*.py'"""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from lessonmd import Lesson, LessonError, dump_yaml, parse_yaml  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FENCE = "```"


def md(*parts):
    return "\n".join(parts) + "\n"


SINGLE = md(
    "---",
    "title: Click counter",
    "mode: htmlmixed",
    "audio: audio/{step}.mp3",
    "---",
    "",
    "Intro for GitHub readers.",
    "",
    "# 01-markup",
    "",
    FENCE + "yaml step",
    "title: The markup  # a comment",
    "typing: { fromCue: 1, toCue: 2 }",
    FENCE,
    "",
    FENCE + "html code",
    "<p>hi</p>",
    FENCE,
    "",
    FENCE + "vtt subtitles",
    "1",
    "00:00.000 --> 00:02.000",
    "First.",
    FENCE,
    "",
    "## Explainer",
    "",
    FENCE + "js",
    "# not a heading",
    FENCE,
    "",
    "# 02-talk",
    "",
    "Only talking.",
)

MULTI = md(
    "---",
    "languages: [nl, en]",
    "defaultLanguage: nl",
    "---",
    "# 01-a",
    FENCE + "vtt subtitles",
    "1",
    "00:00.000 --> 00:01.000",
    "Hallo.",
    FENCE,
    "Uitleg.",
    "<!-- lang: en -->",
    FENCE + "vtt subtitles",
    "1",
    "00:00.000 --> 00:01.000",
    "Hello.",
    FENCE,
    "Explanation.",
    "# 01-b",
    FENCE + "vtt subtitles en",
    "1",
    "00:00.000 --> 00:01.000",
    "Only English cues.",
    FENCE,
    "Nederlandse uitleg.",
)


class YamlTest(unittest.TestCase):
    def test_scalars(self):
        y = parse_yaml(md("a: null", "b: ~", "c: true", "d: 12", "e: -1.5", "f: plain text",
                          "g: \"quo\\\"ted: x\"", "h: 'it''s'", "i: C# is fine  # comment",
                          "j: audio/{step}.mp3", "k:"))
        self.assertEqual(y, {"a": None, "b": None, "c": True, "d": 12, "e": -1.5, "f": "plain text",
                             "g": 'quo"ted: x', "h": "it's", "i": "C# is fine", "j": "audio/{step}.mp3",
                             "k": None})

    def test_nesting_and_flow(self):
        y = parse_yaml(md("narration:", "  nl:", "    profile: x", "    lexicon:", "      C++: C plus plus",
                          "      std::move: standaard move", "langs:", "- nl", "- en",
                          "t: { fromCue: 2, en: { toCue: [1, 2] }, s: 'a, b' }"))
        self.assertEqual(y, {"narration": {"nl": {"profile": "x", "lexicon": {
            "C++": "C plus plus", "std::move": "standaard move"}}}, "langs": ["nl", "en"],
            "t": {"fromCue": 2, "en": {"toCue": [1, 2]}, "s": "a, b"}})

    def test_block_scalars(self):
        self.assertEqual(parse_yaml(md("a: |", "  x", "    y", "", "b: 1")), {"a": "x\n  y\n", "b": 1})
        self.assertEqual(parse_yaml(md("a: |-", "  x")), {"a": "x"})
        self.assertEqual(parse_yaml(md("a: |", "  if x:", "  \tgo()")), {"a": "if x:\n\tgo()\n"})
        self.assertEqual(parse_yaml(md("a: |+", "  x", "", "b: 1")), {"a": "x\n\n", "b": 1})

    def test_round_trip(self):
        values = [
            {"title": "Van C# naar C++: opfrissing", "n": 0, "f": 1.5, "z": None, "t": True},
            {"starterCode": "<html>\n  <body>\n</html>\n", "s": "no newline\nat end", "k": "two\n\n"},
            {"title": {"nl": "Een, twee", "en": "[x] {y}"}, "typing": {"fromCue": 1, "en": {"toCue": 3}}},
            {"lex": {"C++": "C plus plus", "a: b": "c", "#x": "-y", "true": "yes", "12": "1.0"}},
            {"l": ["nl", "en"], "long": ["a" * 30, "b" * 30, "c" * 30], "e": [], "m": {}},
            {"odd": " lead", "odd2": "  indented\nfirst line", "tab": "a\tb", "q": "'\"", "empty": ""},
        ]
        for v in values:
            with self.subTest(v=v):
                self.assertEqual(parse_yaml(dump_yaml(v)), v)

    def test_errors_have_line_numbers(self):
        for text, msg in [("a: 1\n  b: 2", "line 2"), ("a: [1, 2", "line 1"), ("a: 1\na: 2", "duplicate"),
                          ("a: >\n  x", "literal"), ("l:\n- k: v", "not supported"), ("a:\n\tb: 1", "line 2: tabs")]:
            with self.subTest(text=text):
                with self.assertRaises(LessonError) as cm:
                    parse_yaml(text)
                self.assertIn(msg, str(cm.exception))


class LessonTest(unittest.TestCase):
    def test_single_language(self):
        lesson = Lesson(SINGLE)
        self.assertEqual(lesson.meta["title"], "Click counter")
        self.assertEqual([s.id for s in lesson.steps], ["01-markup", "02-talk"])
        a, b = lesson.steps
        self.assertEqual(a.meta, {"title": "The markup", "typing": {"fromCue": 1, "toCue": 2}})
        self.assertEqual(a.code, "<p>hi</p>")
        self.assertEqual(a.code_info, "html")
        self.assertIn("First.", a.tracks[""].subtitles)
        self.assertEqual(a.tracks[""].explainer, "## Explainer\n\n```js\n# not a heading\n```")
        self.assertIsNone(b.code)
        self.assertEqual(b.tracks[""].explainer, "Only talking.")
        self.assertEqual(lesson.audio_path(a, ""), "audio/01-markup.mp3")

    def test_multi_language(self):
        lesson = Lesson(MULTI)
        a, b = lesson.steps
        self.assertEqual(a.tracks["nl"].explainer, "Uitleg.")
        self.assertEqual(a.tracks["en"].explainer, "Explanation.")
        self.assertIn("Hello.", a.tracks["en"].subtitles)
        self.assertIn("Only English", b.tracks["en"].subtitles)
        self.assertEqual(b.tracks["nl"].explainer, "Nederlandse uitleg.")

    def test_longer_fence_keeps_inner_fences(self):
        lesson = Lesson(md("# s", "````md code", "```js", "x", "```", "````"))
        self.assertEqual(lesson.steps[0].code, "```js\nx\n```")

    def test_errors(self):
        cases = [
            (md("# Two words"), "holds only its id"),
            (md("# a", "# a"), "used twice"),
            (md(FENCE + "cpp code", "x", FENCE), "inside a step"),
            (md("# a", FENCE + "cpp code", "x"), "not closed"),
            (md("# a", FENCE + "cpp code", FENCE, FENCE + "cpp code", FENCE), "two code blocks"),
            (md("# a", "<!-- lang: en -->"), "no 'languages'"),
            (md("---", "languages: [nl]", "---", "# a", FENCE + "vtt subtitles fr", FENCE), "not in languages"),
            (md("---", "title: x"), "no closing"),
            (md("# a", FENCE + "yaml step", "title: [x", FENCE), "t.md, line 3:"),
            (md("---", "a: 1", "\tb: 2", "---"), "t.md, line 3: tabs"),
        ]
        for text, msg in cases:
            with self.subTest(msg=msg):
                with self.assertRaises(LessonError) as cm:
                    Lesson(text, "t.md")
                self.assertIn(msg, str(cm.exception))

    def test_edits_touch_only_their_part(self):
        lesson = Lesson(SINGLE)
        before = lesson.text()
        step = lesson.step("01-markup")
        lesson.set_subtitles(step, "", "1\n00:00.000 --> 00:03.250\nFirst.")
        self.assertEqual(lesson.text(), before.replace("00:02.000", "00:03.250"))

        lesson.set_meta("cps", 20)
        lesson.set_meta("title", "New: title")
        self.assertIn('cps: 20\n---', lesson.text())
        self.assertIn('title: "New: title"\n', lesson.text())
        self.assertEqual(lesson.meta["cps"], 20)

        lesson.set_step_meta(lesson.step("02-talk"), {"title": "Talk"})
        self.assertEqual(lesson.step("02-talk").meta, {"title": "Talk"})
        lesson.set_step_meta(lesson.step("01-markup"), {"title": "Markup"})
        self.assertEqual(lesson.step("01-markup").meta, {"title": "Markup"})

        lesson.append_to_step(lesson.step("01-markup"), ["<!-- extra -->"])
        self.assertIn("<!-- extra -->", lesson.step("01-markup").tracks[""].explainer)
        lesson.append_step(["# 03-new", "Text."])
        self.assertEqual(lesson.steps[-1].id, "03-new")
        self.assertEqual(lesson.steps[-1].tracks[""].explainer, "Text.")
        self.assertEqual(lesson.step("02-talk").tracks[""].explainer, "Only talking.")

    def test_set_subtitles_adds_missing_blocks(self):
        lesson = Lesson(SINGLE)
        lesson.set_subtitles(lesson.step("02-talk"), "", "1\n00:00.000 --> 00:01.000\nNew.")
        step = lesson.step("02-talk")
        self.assertIn("New.", step.tracks[""].subtitles)
        self.assertEqual(step.tracks[""].explainer, "Only talking.")
        multi = Lesson(MULTI)
        multi.set_subtitles(multi.step("01-b"), "nl", "1\n00:00.000 --> 00:01.000\nNieuw.")
        step = multi.step("01-b")
        self.assertIn("Nieuw.", step.tracks["nl"].subtitles)
        self.assertIn("Only English", step.tracks["en"].subtitles)
        self.assertEqual(step.tracks["nl"].explainer, "Nederlandse uitleg.")
        multi.set_subtitles(multi.step("01-a"), "en", "1\n00:00.000 --> 00:02.000\nHello again.")
        self.assertIn("Hello again.", multi.step("01-a").tracks["en"].subtitles)
        self.assertEqual(multi.step("01-a").tracks["en"].explainer, "Explanation.")

    def test_set_meta_replaces_nested_entry(self):
        lesson = Lesson(md("---", "narration:", "  nl:", "    profile: a", "", "lang: nl", "---", "# a"))
        lesson.set_meta("narration", {"nl": {"profile": "b"}})
        self.assertEqual(lesson.meta, {"narration": {"nl": {"profile": "b"}}, "lang": "nl"})


class ReviewFindingsTest(unittest.TestCase):
    """Cases from the stern review of 2026-12-03."""

    def test_audio_null_is_skipped_and_pattern_kept(self):
        lesson = Lesson(md("---", "audio: media/{step}.mp3", "---", "# 01-a", "# 02-b",
                           FENCE + "yaml step", "audio: null", FENCE, "# 03-c", FENCE + "yaml step",
                           "audio: take2.mp3", FENCE))
        a, b, c = lesson.steps
        self.assertEqual(lesson.audio_target(a, ""), (None, "media/01-a.mp3"))
        self.assertIsNone(lesson.audio_target(b, ""))
        self.assertEqual(lesson.audio_target(c, ""), (None, "take2.mp3"))
        bare = Lesson(md("---", "languages: [nl, en]", "---", "# 01-a"))
        self.assertEqual(bare.audio_target(bare.steps[0], "en"), ("audio/{step}.{lang}.mp3", "audio/01-a.en.mp3"))
        with self.assertRaises(LessonError):
            Lesson(md("---", "languages: [nl]", "audio: a/{step}.mp3", "---", "# x")).audio_target(
                Lesson(md("# x")).steps[0], "nl")

    def test_bom_is_ignored(self):
        lesson = Lesson("\ufeff" + md("---", "title: T", "---", "# a"))
        self.assertEqual(lesson.meta, {"title": "T"})
        lesson.set_meta("cps", 3)
        self.assertTrue(lesson.text().startswith("---\ntitle: T\ncps: 3\n---"))

    def test_duplicate_key_reports_file_line(self):
        with self.assertRaises(LessonError) as cm:
            Lesson(md("---", "a: 1", "a: 2", "---"), "t.md")
        self.assertIn("t.md, line 3: duplicate key", str(cm.exception))

    def test_set_meta_replaces_list_at_key_indent(self):
        lesson = Lesson(md("---", "languages:", "- nl", "- en", "title: T", "---", "# a"))
        lesson.set_meta("languages", ["nl", "en", "fr"])
        self.assertEqual(lesson.meta, {"languages": ["nl", "en", "fr"], "title": "T"})

    def test_dump_keys_and_blank_space_lines(self):
        for v in [{"lex": {"int[]": "int array", "Dictionary<string, int>": "d", "{x}": "y"}},
                  {"starterCode": "foo\n    \nbar\n"}]:
            with self.subTest(v=v):
                self.assertEqual(parse_yaml(dump_yaml(v)), v)

    def test_unclosed_fence_is_an_error(self):
        for text in [md("# a", FENCE + "js", "x", "# b"), md("intro", "~~~", "# a")]:
            with self.subTest(text=text):
                with self.assertRaises(LessonError) as cm:
                    Lesson(text, "t.md")
                self.assertIn("block is not closed", str(cm.exception))


class RepoTest(unittest.TestCase):
    def test_every_lesson_parses(self):
        for path in sorted((ROOT / "lessons").glob("*/lesson.md")):
            with self.subTest(lesson=path.parent.name):
                Lesson.load(path)

    def test_studio_copy_is_identical(self):
        copy = ROOT / "narration-stack" / "studio" / "app" / "lessonmd.py"
        self.assertTrue(copy.exists(), "narration-stack/studio/app/lessonmd.py is missing")
        self.assertEqual(copy.read_bytes(), (ROOT / "tools" / "lessonmd.py").read_bytes(),
                         "narration-stack/studio/app/lessonmd.py differs: copy tools/lessonmd.py over it")


if __name__ == "__main__":
    unittest.main()
