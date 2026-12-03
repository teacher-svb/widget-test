#!/usr/bin/env python3
"""Add a new step at the end of a lesson.md.

Usage:
    python3 tools/new-step.py lessons/clicker-button 05-reset "Add a reset button"

The new step starts with a copy of the previous step's code, a subtitle stub
and an explainer stub (one of each per language in a multilingual lesson), and
a step block with the title. Edit the code block to what the code should look
like at the END of the step; the player types the difference.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonmd import STEP_ID, Lesson, LessonError, dump_yaml, fence_for  # noqa: E402

SUBTITLE_STUB = "1\n00:00.000 --> 00:05.000\nWrite the first subtitle here."


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    path = Path(sys.argv[1])
    if path.is_dir():
        path = path / "lesson.md"
    step_id = sys.argv[2]
    title = sys.argv[3] if len(sys.argv) > 3 else step_id
    if not STEP_ID.match(step_id):
        sys.exit(f"error: '{step_id}' is not a valid step id (letters, digits, '-', '_', '.')")
    try:
        lesson = Lesson.load(path)
    except (OSError, LessonError) as e:
        sys.exit(f"error: {e}")
    if any(s.id == step_id for s in lesson.steps):
        sys.exit(f"error: step {step_id} already exists in {path}")

    # The code the lesson has at this point, and the language word of its fence.
    code, info = (lesson.meta.get("starterCode") or "").rstrip("\n"), "text"
    for s in reversed(lesson.steps):
        if s.code is not None:
            code, info = s.code, s.code_info
            break

    # A multilingual lesson gets the title in every language, to translate.
    titles = {lang: title for lang in lesson.languages} if lesson.languages else title
    meta = {"title": titles, "typing": {"fromCue": 1, "toCue": 1}}
    fence = fence_for(code)
    lines = [f"# {step_id}", "", "```yaml step", dump_yaml(meta).rstrip("\n"), "```",
             "", f"{fence}{info} code", *([code] if code else []), fence]
    langs = lesson.languages or [""]
    default = lesson.default_language
    for lang in [default] + [x for x in langs if x != default]:
        if lang != default:
            lines += ["", f"<!-- lang: {lang} -->"]
        lines += ["", "```vtt subtitles", SUBTITLE_STUB, "```", "", f"## {title}", "", "Explain this step here."]
    lesson.append_step(lines)
    lesson.save()
    print(f"Added step {step_id} to {path}")


if __name__ == "__main__":
    main()
