#!/usr/bin/env python3
"""Add a language to a lesson.md, ready to translate.

Usage:
    python3 tools/add-language.py lessons/clicker-button en
    python3 tools/add-language.py lessons/clicker-button en --from nl

For every step it copies the subtitles and the explainer of the source language
(default: the lesson's defaultLanguage) into a new `<!-- lang: en -->` section
at the end of the step. Translate them in place, cue by cue: keep the same
number of cues, so typing (fromCue, toCue) stays in sync and the subtitles can
be shown over the audio of another language. Step titles and chapters become
{ nl: ..., en: ... } with the source text in both, to translate as well. Audio
is not copied; generate it with
    python3 tools/narrate.py lessons/clicker-button --lang en

A lesson without `languages` is converted first: its front matter gets
`languages` and `defaultLanguage`, and its audio files are renamed to the
{lang} form (audio/01-markup.mp3 -> audio/01-markup.nl.mp3). The source
language then comes from --from or the lesson's `lang` (nl-BE -> nl).
"""
import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonmd import Lesson, LessonError, fence_for  # noqa: E402


def die(msg):
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def with_lang(template: str) -> str:
    """audio/{step}.mp3 -> audio/{step}.{lang}.mp3"""
    if "{lang}" in template:
        return template
    folder, slash, name = template.rpartition("/")
    stem, dot, ext = name.rpartition(".")
    name = f"{stem}.{{lang}}.{ext}" if dot else f"{name}.{{lang}}"
    return folder + slash + name


def convert(lesson: Lesson, base: str) -> int:
    """Make a single-language lesson multilingual in `base`; returns the number of renamed audio files."""
    root = lesson.path.parent
    renames = []
    for step in lesson.steps:
        old = lesson.audio_path(step, "")
        if "audio" in step.meta and step.meta["audio"]:
            lesson.set_step_meta(step, {**step.meta, "audio": with_lang(step.meta["audio"])})
            step = lesson.step(step.id)
        if old:
            renames.append((old, step.id))
    if lesson.meta.get("audio"):
        lesson.set_meta("audio", with_lang(lesson.meta["audio"]))
    lesson.set_meta("languages", [base])
    lesson.set_meta("defaultLanguage", base)
    renamed = 0
    for old, sid in renames:
        src, dst = root / old, root / lesson.audio_path(lesson.step(sid), base)
        if src.exists() and not dst.exists():
            src.rename(dst)
            renamed += 1
    return renamed


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("lesson", help="lesson folder or its lesson.md, for example lessons/clicker-button")
    ap.add_argument("lang", help="language code to add, for example en")
    ap.add_argument("--from", dest="source", help="language to copy from (default: the lesson's default language)")
    args = ap.parse_args()

    path = Path(args.lesson)
    if path.is_dir():
        path = path / "lesson.md"
    if not path.exists():
        die(f"{path} not found")
    try:
        lesson = Lesson.load(path)
    except LessonError as e:
        die(str(e))

    if not lesson.languages:
        base = args.source or (lesson.meta.get("lang") or "").split("-")[0].lower()
        if not base:
            die("the lesson has no 'languages' and no 'lang'; say which language it is in with --from, for example --from nl")
        if base == args.lang:
            die(f"the lesson is already in {base}")
        renamed = convert(lesson, base)
        print(f"Converted to a multilingual lesson in '{base}' ({renamed} audio file(s) renamed).")

    langs = list(lesson.languages)
    source = args.source or lesson.default_language
    if source not in langs:
        die(f"the lesson has no language '{source}'. Its languages: {', '.join(langs)}")
    if args.lang in langs:
        die(f"the lesson already has '{args.lang}'")
    lesson.set_meta("languages", langs + [args.lang])  # now `<!-- lang: en -->` is allowed

    copied = 0
    for sid in [s.id for s in lesson.steps]:
        step = lesson.step(sid)
        changed = False
        meta = dict(step.meta)
        for key in ("title", "chapter"):
            value = meta.get(key)
            if isinstance(value, str):
                meta[key] = {source: value, args.lang: value}
                changed = True
            elif isinstance(value, dict) and args.lang not in value and source in value:
                meta[key] = {**value, args.lang: value[source]}
                changed = True
        if changed:
            lesson.set_step_meta(step, meta)
            step = lesson.step(sid)

        src, have = step.tracks.get(source), step.tracks.get(args.lang)
        if not src or (have and (have.subtitles is not None or have.explainer)):
            continue
        lines = [f"<!-- lang: {args.lang} -->"]
        if src.subtitles is not None:
            fence = fence_for(src.subtitles)
            lines += ["", f"{fence}vtt subtitles", *([src.subtitles] if src.subtitles else []), fence]
        if src.explainer:
            lines += ["", src.explainer]
        lesson.append_to_step(step, lines)
        copied += 1

    lesson.save()
    print(f"Added '{args.lang}': copied the subtitles and explainer of {copied} step(s) from '{source}'.")
    print("Translate the copied subtitles cue by cue (same number of cues), the explainers, and the titles in the step blocks.")


if __name__ == "__main__":
    main()
