#!/usr/bin/env python3
"""Convert a lesson from the old folder format to one lesson.md.

Usage:
    python3 tools/convert-lesson.py lessons/clicker-button
    python3 tools/convert-lesson.py lessons/clicker-button --keep    # leave the old files

Old format: lesson.json plus steps/<id>/ folders with step.json, a code file,
subtitles, explainer and audio. New format: lesson.md with every step in it,
and the audio files in audio/<step>.mp3 (audio/<step>.<lang>.mp3 in a
multilingual lesson). See docs/briefs/lesson-md.md.

The script reads the new lesson.md back and compares it with the old files
(code, subtitles, explainers, step settings) before it removes anything. In a
git repository, files are moved and removed with git, so history follows them.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from lessonmd import Lesson, dump_yaml, fence_for  # noqa: E402

FILE_DEFAULTS = {"code": "code.txt", "audio": None, "subtitles": "subtitles.vtt", "explainer": "explainer.md"}
FENCE_LANG = {"html": "html", "htm": "html", "css": "css", "js": "js", "mjs": "js", "ts": "ts", "cs": "csharp",
              "cpp": "cpp", "cc": "cpp", "h": "cpp", "hpp": "cpp", "c": "c", "java": "java", "py": "python",
              "json": "json", "txt": "text"}


def die(msg):
    print(f"error: {msg}", file=sys.stderr)
    sys.exit(1)


def named(name, lang):
    return name.replace("{lang}", lang) if lang else name


def read(path):
    return path.read_text(encoding="utf-8") if path.exists() else None


def fence_lang(file_name):
    if file_name.lower() == "cmakelists.txt" or file_name.lower().endswith(".cmake"):
        return "cmake"
    ext = file_name.rsplit(".", 1)[-1].lower() if "." in file_name else ""
    return FENCE_LANG.get(ext, ext or "text")


def strip_vtt_header(text):
    text = text.replace("\r\n", "\n").strip("\n")
    if text.startswith("WEBVTT"):
        text = text.split("\n", 1)[1] if "\n" in text else ""
    return text.strip("\n")


def level1_heading(markdown):
    """The first '# ...' line outside fenced blocks, or None."""
    fence = None
    for line in markdown.split("\n"):
        if fence:
            if re.match("^" + re.escape(fence[0]) + "{" + str(len(fence)) + r",}\s*$", line):
                fence = None
            continue
        m = re.match(r"^(`{3,}|~{3,})", line)
        if m:
            fence = m.group(1)
        elif re.match(r"^#(\s|$)", line):
            return line
    return None


def norm_code(s):
    s = (s or "").replace("\r\n", "\n").rstrip()
    return s + "\n" if s else ""


def cue_texts(vtt):
    out = []
    for block in re.split(r"\n{2,}", (vtt or "").replace("\r", "").strip()):
        lines = block.split("\n")
        idx = next((i for i, l in enumerate(lines) if "-->" in l), None)
        if idx is not None and "\n".join(lines[idx + 1:]).strip():
            out.append((lines[idx].strip(), "\n".join(lines[idx + 1:]).strip()))
    return out


class Git:
    def __init__(self, folder):
        p = subprocess.run(["git", "-C", str(folder), "rev-parse", "--show-toplevel"], capture_output=True, text=True)
        self.on = p.returncode == 0

    def tracked(self, path):
        return self.on and subprocess.run(["git", "ls-files", "--error-unmatch", path.name],
                                          cwd=path.parent, capture_output=True).returncode == 0

    def move(self, src, dst):
        dst.parent.mkdir(parents=True, exist_ok=True)
        if self.tracked(src):
            subprocess.run(["git", "mv", src.name, str(dst.resolve())], cwd=src.parent, check=True)
        else:
            shutil.move(str(src), str(dst))

    def remove(self, path):
        if self.tracked(path):
            subprocess.run(["git", "rm", "-q", path.name], cwd=path.parent, check=True)
        elif path.exists():
            path.unlink()


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("lesson", help="lesson folder with lesson.json")
    ap.add_argument("--keep", action="store_true", help="write lesson.md and copy the audio, but keep the old files")
    args = ap.parse_args()

    lesson_dir = Path(args.lesson)
    lj = lesson_dir / "lesson.json"
    if not lj.exists():
        die(f"{lj} not found")
    if (lesson_dir / "lesson.md").exists():
        die(f"{lesson_dir / 'lesson.md'} already exists")
    lesson = json.loads(lj.read_text(encoding="utf-8"))
    files = {**FILE_DEFAULTS, **lesson.get("files", {})}
    steps_dir = lesson_dir / lesson.get("stepsDir", "steps")
    langs = lesson.get("languages") or None
    track_langs = langs or [""]
    default = (lesson.get("defaultLanguage") or langs[0]) if langs else ""
    order = [default] + [x for x in track_langs if x != default]

    pattern = "audio/{step}.{lang}.mp3" if langs else "audio/{step}.mp3"
    steps, moves, uses_audio = [], [], False
    for sid in lesson["steps"]:
        d = steps_dir / sid
        meta = json.loads(read(d / "step.json") or "{}")
        f = {**files, **meta.get("files", {})}
        step = {"id": sid, "meta": {k: v for k, v in meta.items() if k != "files"}, "tracks": {}}
        step["code"] = read(d / f["code"]) if f.get("code") else None
        step["code_name"] = f.get("code") or ""
        if f.get("audio"):
            uses_audio = True
            for lang in track_langs:
                src = d / named(f["audio"], lang)
                if src.exists():
                    moves.append((src, lesson_dir / named(pattern.replace("{step}", sid), lang)))
        else:
            step["meta"]["audio"] = None  # set to null below unless no step has audio
        for lang in track_langs:
            sub = read(d / named(f["subtitles"], lang)) if f.get("subtitles") else None
            exp = read(d / named(f["explainer"], lang)) if f.get("explainer") else None
            if sub is not None or exp is not None:
                step["tracks"][lang] = {"subtitles": sub, "explainer": exp}
        steps.append(step)

    front = {k: v for k, v in lesson.items() if k not in ("steps", "files", "stepsDir")}
    if uses_audio:
        keys = list(front)
        at = keys.index("cps") + 1 if "cps" in keys else len(keys)
        front = dict([*[(k, front[k]) for k in keys[:at]], ("audio", pattern), *[(k, front[k]) for k in keys[at:]]])
    else:
        for s in steps:
            s["meta"].pop("audio", None)

    out = ["---", dump_yaml(front).rstrip("\n"), "---"]
    for s in steps:
        out += ["", f"# {s['id']}"]
        if s["meta"]:
            out += ["", "```yaml step", dump_yaml(s["meta"]).rstrip("\n"), "```"]
        if s["code"] is not None:
            body = s["code"].replace("\r\n", "\n").rstrip("\n")
            fence = fence_for(body)
            out += ["", f"{fence}{fence_lang(s['code_name'])} code", *([body] if body else []), fence]
        for lang in order:
            tr = s["tracks"].get(lang)
            if not tr:
                continue
            if lang != default:
                out += ["", f"<!-- lang: {lang} -->"]
            if tr["subtitles"] is not None:
                body = strip_vtt_header(tr["subtitles"])
                fence = fence_for(body)
                out += ["", f"{fence}vtt subtitles", *([body] if body else []), fence]
            exp = (tr["explainer"] or "").replace("\r\n", "\n").strip("\n")
            if exp:
                bad = level1_heading(exp)
                if bad is not None:
                    die(f"step {s['id']}: the explainer has a level-1 heading ('{bad}'); "
                        "make it '##' first, a level-1 heading starts a step in lesson.md")
                out += ["", exp]
    text = "\n".join(out) + "\n"

    # Read it back and compare with the old files before anything is removed.
    new = Lesson(text, str(lesson_dir / "lesson.md"))
    problems = []
    if [s.id for s in new.steps] != lesson["steps"]:
        problems.append("step order")
    if new.meta != front:
        problems.append("lesson settings")
    for old, s in zip(steps, new.steps):
        if s.meta != old["meta"]:
            problems.append(f"{s.id}: step settings")
        if (old["code"] is None) != (s.code is None) or (old["code"] is not None and norm_code(old["code"]) != norm_code(s.code)):
            problems.append(f"{s.id}: code")
        for lang in track_langs:
            o, t = old["tracks"].get(lang), s.tracks.get(lang)
            if cue_texts(o and o["subtitles"]) != cue_texts(t and t.subtitles):
                problems.append(f"{s.id}: subtitles {lang}")
            if ((o and o["explainer"]) or "").strip() != ((t and t.explainer) or "").strip():
                problems.append(f"{s.id}: explainer {lang}")
    if problems:
        die("the converted lesson differs from the old files: " + ", ".join(problems))

    (lesson_dir / "lesson.md").write_text(text, encoding="utf-8")
    git = Git(lesson_dir)
    for src, dst in moves:
        if dst.exists():
            die(f"{dst} already exists")
        if args.keep:
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dst)
        else:
            git.move(src, dst)
    if not args.keep:
        for p in sorted(steps_dir.rglob("*"), reverse=True):
            if p.is_file():
                git.remove(p)
            elif p.is_dir() and not any(p.iterdir()):
                p.rmdir()
        if steps_dir.exists() and not any(steps_dir.iterdir()):
            steps_dir.rmdir()
        git.remove(lj)
    print(f"Wrote {lesson_dir / 'lesson.md'}: {len(steps)} steps, {len(moves)} audio file(s)"
          + (" copied" if args.keep else " moved") + ".")


if __name__ == "__main__":
    main()
