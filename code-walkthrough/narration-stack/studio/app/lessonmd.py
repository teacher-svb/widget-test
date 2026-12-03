"""Read and edit Code Walkthrough lesson files (lesson.md).

A lesson is one Markdown file:

    ---
    title: Build a click counter          lesson settings (YAML front matter)
    mode: htmlmixed
    audio: audio/{step}.mp3               audio file per step, relative to the lesson file
    ---

    # 01-markup                           a level-1 heading starts a step (its id)

    ```yaml step                          step settings (optional)
    title: The markup
    typing: { fromCue: 1, toCue: 3 }
    ```

    ```html code                          the code at the END of the step (optional)
    <!doctype html>
    ```

    ```vtt subtitles                      the subtitles: cue number, timing, text
    1
    00:00.000 --> 00:04.500
    Every web page starts from the same skeleton.
    ```

    All other text in the step is the explainer.

In a multilingual lesson (`languages: [nl, en]`) a line `<!-- lang: en -->`
switches the language of the subtitles and explainer text that follow it.
Text before the first such line belongs to `defaultLanguage`.

YAML here is a small, documented subset (see parse_yaml), so the player and
these tools need no YAML library. tools/test_lessonmd.py checks that the
player's parser and this one agree on every lesson.

This file is copied to narration-stack/studio/app/lessonmd.py, so the studio
container needs nothing outside its own folder. Edit it here and copy it;
tools/test_lessonmd.py fails when the two differ.

Use as a script to print a lesson as JSON:  python3 tools/lessonmd.py lessons/x/lesson.md
"""
import json
import re
import sys
from pathlib import Path

ROLES = ("step", "code", "subtitles")
STEP_ID = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_.-]*$")
LANG_MARK = re.compile(r"^<!--\s*lang:\s*([A-Za-z0-9_-]+)\s*-->\s*$")
FENCE_OPEN = re.compile(r"^(`{3,}|~{3,})(.*)$")
HEADING_1 = re.compile(r"^#(?:\s+(.*?))?\s*$")


class LessonError(ValueError):
    pass


# ---------------------------------------------------------------------------
# YAML subset
#
#   key: value                 block mappings, nested by indentation (spaces)
#   - value                    block sequences of scalars or flow collections
#   [a, b]  { a: 1, b: x }     flow collections, nested
#   plain, "double", 'single'  scalars; null ~ true false, integers and floats
#   key: |  key: |-  key: |+   literal block scalars
#   # comment                  full-line comments and " #" after a value
# ---------------------------------------------------------------------------

_INT = re.compile(r"^[-+]?[0-9]+$")
_FLOAT = re.compile(r"^[-+]?(\.[0-9]+|[0-9]+(\.[0-9]*)?)([eE][-+]?[0-9]+)?$")


def _resolve_plain(s):
    if s in ("null", "Null", "NULL", "~", ""):
        return None
    if s in ("true", "True", "TRUE"):
        return True
    if s in ("false", "False", "FALSE"):
        return False
    if _INT.match(s):
        return int(s)
    if _FLOAT.match(s):
        return float(s)
    return s


class _Inline:
    """Parser for one line's value: a scalar or a flow collection."""

    def __init__(self, text, where):
        self.s, self.i, self.where = text, 0, where

    def fail(self, msg):
        raise LessonError(f"{self.where}: {msg}")

    def ws(self):
        while self.i < len(self.s) and self.s[self.i] in " \t":
            self.i += 1

    def value(self, flow):
        self.ws()
        c = self.s[self.i] if self.i < len(self.s) else ""
        if c == "[":
            return self.seq()
        if c == "{":
            return self.map()
        if c == '"':
            return self.double()
        if c == "'":
            return self.single()
        return self.plain(flow, key=False)

    def double(self):
        j = self.i + 1
        while j < len(self.s):
            if self.s[j] == "\\":
                j += 2
                continue
            if self.s[j] == '"':
                break
            j += 1
        else:
            self.fail("unterminated double-quoted string")
        try:
            v = json.loads(self.s[self.i:j + 1])
        except ValueError:
            self.fail("invalid escape in double-quoted string")
        self.i = j + 1
        return v

    def single(self):
        out, j = [], self.i + 1
        while True:
            if j >= len(self.s):
                self.fail("unterminated single-quoted string")
            if self.s[j] == "'":
                if self.s[j + 1:j + 2] == "'":
                    out.append("'")
                    j += 2
                    continue
                break
            out.append(self.s[j])
            j += 1
        self.i = j + 1
        return "".join(out)

    def plain(self, flow, key):
        start, s = self.i, self.s
        while self.i < len(s):
            c = s[self.i]
            nxt = s[self.i + 1] if self.i + 1 < len(s) else ""
            if c == "#" and self.i > start and s[self.i - 1] in " \t":
                break
            if c == ":" and (nxt in ("", " ", "\t") or (flow and nxt in ",]}")):
                break
            if flow and c in ",]}":
                break
            if flow and key and c in "[{":
                break
            self.i += 1
        raw = s[start:self.i].strip()
        return raw if key else _resolve_plain(raw)

    def key(self):
        self.ws()
        c = self.s[self.i] if self.i < len(self.s) else ""
        k = self.double() if c == '"' else self.single() if c == "'" else self.plain(True, key=True)
        self.ws()
        if self.s[self.i:self.i + 1] != ":":
            self.fail(f"expected ':' after key {k!r}")
        self.i += 1
        return k

    def seq(self):
        self.i += 1
        out = []
        self.ws()
        if self.s[self.i:self.i + 1] == "]":
            self.i += 1
            return out
        while True:
            out.append(self.value(True))
            self.ws()
            c = self.s[self.i:self.i + 1]
            self.i += 1
            if c == "]":
                return out
            if c != ",":
                self.fail("expected ',' or ']' in a [...] list")

    def map(self):
        self.i += 1
        out = {}
        self.ws()
        if self.s[self.i:self.i + 1] == "}":
            self.i += 1
            return out
        while True:
            k = self.key()
            out[k] = self.value(True)
            self.ws()
            c = self.s[self.i:self.i + 1]
            self.i += 1
            if c == "}":
                return out
            if c != ",":
                self.fail("expected ',' or '}' in a {...} mapping")

    def end(self):
        self.ws()
        rest = self.s[self.i:]
        if rest and not rest.startswith("#"):
            self.fail(f"unexpected text {rest!r}")


def _spaces(line):
    return len(line) - len(line.lstrip(" "))


def _significant(line):
    t = line.strip()
    return bool(t) and not t.startswith("#")


def parse_yaml(text, where="YAML", first_line=1):
    """Parse the YAML subset described above. Returns a dict, or None when empty.
    Error messages count lines from `first_line` (the line in the file where `text` starts)."""
    lines = text.replace("\r", "").split("\n")
    if lines and lines[-1] == "":
        lines.pop()  # the newline at the end of the text is not an empty line
    pos = 0
    base = first_line - 1

    def indent(i):
        n = _spaces(lines[i])
        if lines[i][n:n + 1] == "\t":
            raise LessonError(f"{where}, line {base + i + 1}: tabs are not allowed for indentation in YAML")
        return n

    def skip():
        nonlocal pos
        while pos < len(lines) and not _significant(lines[pos]):
            pos += 1

    def inline(s, ln):
        p = _Inline(s, f"{where}, line {base + ln + 1}")
        v = p.value(False)
        p.end()
        return v

    def block_scalar(header, parent, ln):
        nonlocal pos
        m = re.match(r"^\|([-+]?)\s*(#.*)?$", header)
        if not m:
            raise LessonError(f"{where}, line {base + ln + 1}: only literal block scalars (|, |-, |+) are supported")
        body, ind = [], None
        while pos < len(lines):
            line = lines[pos]
            if line.strip():
                n = _spaces(line)
                if ind is None:
                    if n <= parent:
                        break
                    ind = n
                elif n < ind:
                    break
                body.append(line[ind:])
            else:
                body.append("")
            pos += 1
        text = "\n".join(body)
        core = text.rstrip("\n")
        if m.group(1) == "-":
            return core
        if m.group(1) == "+":
            return text + "\n" if body else ""
        return core + "\n" if core else ""

    def value_after(rest, parent, ln):
        """The value of `key:` or `-` whose remaining text is `rest`."""
        nonlocal pos
        rest = rest.strip()
        if rest.startswith(("|", ">")):
            return block_scalar(rest, parent, ln)
        if rest and not rest.startswith("#"):
            return inline(rest, ln)
        skip()
        if pos < len(lines):
            n = indent(pos)
            if n > parent or (n == parent and _is_item(lines[pos])):
                return block(n)
        return None

    def block(ind):
        skip()
        if pos < len(lines) and _is_item(lines[pos]):
            return sequence(ind)
        return mapping(ind)

    def sequence(ind):
        nonlocal pos
        out = []
        while True:
            skip()
            if pos >= len(lines) or indent(pos) != ind or not _is_item(lines[pos]):
                return out
            ln, rest = pos, lines[pos].strip()[1:]
            pos += 1
            if re.match(r"^\s*[^\s\"'\[{][^:]*:(\s|$)", rest):
                raise LessonError(f"{where}, line {base + ln + 1}: mappings inside a '-' list are not supported")
            out.append(value_after(rest, ind, ln))

    def mapping(ind):
        nonlocal pos
        out = {}
        while True:
            skip()
            if pos >= len(lines):
                return out
            n = indent(pos)
            if n < ind or (n == ind and _is_item(lines[pos])):
                return out
            if n > ind:
                raise LessonError(f"{where}, line {base + pos + 1}: unexpected indentation")
            ln = pos
            p = _Inline(lines[pos][n:], f"{where}, line {base + ln + 1}")
            k = p.key()
            if k in out:
                raise LessonError(f"{where}, line {base + ln + 1}: duplicate key {k!r}")
            pos += 1
            out[k] = value_after(p.s[p.i:], ind, ln)

    skip()
    if pos >= len(lines):
        return None
    first = indent(pos)
    result = block(first)
    skip()
    if pos < len(lines):
        raise LessonError(f"{where}, line {base + pos + 1}: unexpected indentation")
    return result


def _is_item(line):
    t = line.lstrip(" ")
    return t == "-" or t.startswith("- ")


def _plain_ok(s, flow):
    if not s or s != s.strip() or "\n" in s or "\t" in s:
        return False
    if not isinstance(_resolve_plain(s), str):
        return False
    if s[0] in "-?:,[]{}#&*!|>'\"%@`":
        return False
    if ": " in s or s.endswith(":") or " #" in s:
        return False
    if flow and any(c in s for c in ",[]{}"):
        return False
    return True


def _scalar(v, flow=True):
    if v is None:
        return "null"
    if v is True:
        return "true"
    if v is False:
        return "false"
    if isinstance(v, (int, float)):
        return json.dumps(v)
    if isinstance(v, str):
        return v if _plain_ok(v, flow) else json.dumps(v, ensure_ascii=False)
    raise TypeError(f"cannot write {type(v).__name__} as YAML")


def _flow(v):
    if isinstance(v, dict):
        if not v:
            return "{}"
        return "{ " + ", ".join(f"{_scalar(k)}: {_flow(x)}" for k, x in v.items()) + " }"
    if isinstance(v, list):
        return "[" + ", ".join(_flow(x) for x in v) + "]"
    return _scalar(v, flow=True)


def _literal_ok(s):
    """Strings with newlines are written as | blocks when that round-trips."""
    if "\n" not in s or "\r" in s or "\t" in s:
        return False
    lines = s.split("\n")
    if any(line and not line.strip() for line in lines):
        return False  # a line of only spaces would come back empty
    return bool(lines[0].strip()) and not lines[0].startswith(" ")


def dump_yaml(data):
    """Write a dict in the subset parse_yaml reads. Small mappings and lists
    of scalars use flow style; everything else is block style."""
    out = []

    def emit(d, ind):
        pad = " " * ind
        for k, v in d.items():
            key = _scalar(k)  # keys are read with flow rules, so quote [ ] { } , too
            if isinstance(v, str) and _literal_ok(v):
                trail = len(v) - len(v.rstrip("\n"))
                chomp = "-" if trail == 0 else "" if trail == 1 else "+"
                out.append(f"{pad}{key}: |{chomp}")
                body = v.rstrip("\n").split("\n") + [""] * (trail - 1 if trail > 1 else 0)
                out.extend((pad + "  " + line) if line else "" for line in body)
            elif isinstance(v, dict) and v and (ind + len(key) + len(_flow(v)) > 76 or _nested(v)):
                out.append(f"{pad}{key}:")
                emit(v, ind + 2)
            elif isinstance(v, list) and len(_flow(v)) + ind + len(key) > 76 and not any(isinstance(x, (dict, list)) for x in v):
                out.append(f"{pad}{key}:")
                out.extend(f"{pad}  - {_scalar(x, flow=False)}" for x in v)
            elif isinstance(v, (dict, list)):
                out.append(f"{pad}{key}: {_flow(v)}")
            else:
                out.append(f"{pad}{key}: {_scalar(v, flow=False)}")

    if not isinstance(data, dict):
        raise TypeError("dump_yaml writes a mapping")
    emit(data, 0)
    return "\n".join(out) + ("\n" if out else "")


def _nested(d):
    return any(isinstance(v, dict) and v for v in d.values()) or any(
        isinstance(v, str) and "\n" in v for v in d.values())


# ---------------------------------------------------------------------------
# Lesson files
# ---------------------------------------------------------------------------

class Track:
    """Subtitles and explainer of one step in one language ('' in a single-language lesson)."""

    def __init__(self):
        self.subtitles = None      # text inside the fence, or None
        self.subtitles_span = None  # (open line, close line)
        self.explainer_lines = []

    @property
    def explainer(self):
        text = "\n".join(self.explainer_lines).strip("\n")
        return text if text.strip() else None


class Step:
    def __init__(self, sid, heading):
        self.id = sid
        self.heading = heading     # line index of "# id"
        self.end = None            # line index after the step's last line
        self.meta = {}
        self.meta_span = None
        self.code = None
        self.code_info = None      # the code fence's language word
        self.code_span = None
        self.tracks = {}

    def track(self, lang):
        return self.tracks.setdefault(lang, Track())


def fence_for(content, char="`"):
    """A fence longer than any run of `char` at the start of a line in `content`."""
    longest = 0
    for line in content.split("\n"):
        m = re.match("^" + re.escape(char) + "+", line.lstrip(" "))
        if m:
            longest = max(longest, len(m.group(0)))
    return char * max(3, longest + 1)


class Lesson:
    def __init__(self, text, where="lesson.md"):
        self.where = where
        text = text[1:] if text.startswith("\ufeff") else text  # UTF-8 BOM, as fetch() drops it
        self.lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
        self._parse()

    @classmethod
    def load(cls, path):
        path = Path(path)
        lesson = cls(path.read_text(encoding="utf-8"), str(path))
        lesson.path = path
        return lesson

    def save(self, path=None):
        path = Path(path or self.path)
        path.write_text(self.text(), encoding="utf-8")

    def text(self):
        return "\n".join(self.lines)

    # -- reading --------------------------------------------------------------

    def fail(self, line, msg):
        raise LessonError(f"{self.where}, line {line + 1}: {msg}")

    def _parse(self):
        lines = self.lines
        self.front = None
        self.meta = {}
        body = 0
        if lines and lines[0].rstrip() == "---":
            for j in range(1, len(lines)):
                if lines[j].rstrip() in ("---", "..."):
                    self.front = (0, j)
                    break
            else:
                self.fail(0, "the front matter has no closing '---'")
            meta = parse_yaml("\n".join(lines[1:self.front[1]]), self.where, 2)
            if meta is not None and not isinstance(meta, dict):
                self.fail(1, "the front matter must be a mapping (key: value)")
            self.meta = meta or {}
            body = self.front[1] + 1

        langs = self.meta.get("languages") or None
        if langs is not None and not (isinstance(langs, list) and all(isinstance(x, str) for x in langs)):
            self.fail(0, "languages must be a list, for example [nl, en]")
        self.languages = langs
        self.default_language = (self.meta.get("defaultLanguage") or langs[0]) if langs else ""
        if langs and self.default_language not in langs:
            self.fail(0, f"defaultLanguage {self.default_language!r} is not in languages")

        self.steps = []
        step, lang, i = None, self.default_language, body
        while i < len(lines):
            line = lines[i]
            m = FENCE_OPEN.match(line)
            if m:
                fence, info = m.group(1), m.group(2).split()
                close = re.compile("^" + re.escape(fence[0]) + "{" + str(len(fence)) + r",}\s*$")
                j = i + 1
                while j < len(lines) and not close.match(lines[j]):
                    j += 1
                role = info[1] if len(info) >= 2 and info[1] in ROLES else None
                if j >= len(lines):
                    self.fail(i, f"the {role or 'fenced'} block is not closed (missing {fence})")
                if role:
                    if step is None:
                        self.fail(i, f"a {role} block must be inside a step (after '# step-id')")
                    content = "\n".join(lines[i + 1:j])
                    if role == "step":
                        if step.meta_span:
                            self.fail(i, f"step {step.id} has two step blocks")
                        meta = parse_yaml(content, self.where, i + 2)
                        if meta is not None and not isinstance(meta, dict):
                            self.fail(i + 1, "a step block must be a mapping (key: value)")
                        step.meta, step.meta_span = meta or {}, (i, j)
                    elif role == "code":
                        if step.code_span:
                            self.fail(i, f"step {step.id} has two code blocks")
                        step.code, step.code_info, step.code_span = content, info[0], (i, j)
                    else:
                        tl = info[2] if len(info) >= 3 else lang
                        self._check_lang(i, tl)
                        tr = step.track(tl)
                        if tr.subtitles_span:
                            self.fail(i, f"step {step.id} has two subtitle blocks" + (f" for '{tl}'" if tl else ""))
                        tr.subtitles, tr.subtitles_span = content, (i, j)
                elif step is not None:
                    step.track(lang).explainer_lines.extend(lines[i:j + 1])
                i = j + 1
                continue
            h = HEADING_1.match(line)
            if h:
                sid = (h.group(1) or "").strip()
                if not STEP_ID.match(sid):
                    self.fail(i, f"'{line}': a level-1 heading starts a step and holds only its id, "
                                 "for example '# 02-style' (letters, digits, '-', '_', '.')")
                if any(s.id == sid for s in self.steps):
                    self.fail(i, f"step id {sid!r} is used twice")
                if step:
                    step.end = i
                step, lang = Step(sid, i), self.default_language
                self.steps.append(step)
            elif LANG_MARK.match(line):
                lang = LANG_MARK.match(line).group(1)
                self._check_lang(i, lang)
            elif step is not None:
                step.track(lang).explainer_lines.append(line)
            i += 1
        if step:
            step.end = len(lines)

    def _check_lang(self, i, lang):
        if not self.languages:
            if lang:
                self.fail(i, f"language '{lang}' used, but the lesson has no 'languages' in its front matter")
        elif lang not in self.languages:
            self.fail(i, f"language '{lang}' is not in languages [{', '.join(self.languages)}]")

    @property
    def track_langs(self):
        return self.languages or [""]

    def step(self, sid):
        for s in self.steps:
            if s.id == sid:
                return s
        raise LessonError(f"{self.where}: no step {sid!r}")

    def audio_template(self, step):
        return step.meta["audio"] if "audio" in step.meta else self.meta.get("audio")

    def audio_target(self, step, lang):
        """Where a tool writes the audio of `step` in `lang`: (pattern to add to
        the front matter or None, path relative to lesson.md). None when the
        step has `audio: null`. A lesson without any audio pattern gets
        audio/{step}.mp3 (audio/{step}.{lang}.mp3 when multilingual)."""
        if "audio" in step.meta and not step.meta["audio"]:
            return None
        template, store = self.audio_template(step), None
        if not template:
            template = store = "audio/{step}.{lang}.mp3" if self.languages else "audio/{step}.mp3"
        if self.languages and "{lang}" not in template:
            raise LessonError(f"{self.where}: the audio file name '{template}' needs {{lang}} in a multilingual "
                              "lesson, for example audio/{step}.{lang}.mp3")
        path = template.replace("{step}", step.id)
        return store, path.replace("{lang}", lang) if lang else path

    def audio_path(self, step, lang):
        """Audio file of `step` in `lang`, relative to the lesson file, or None."""
        t = self.audio_template(step)
        if not t:
            return None
        t = t.replace("{step}", step.id)
        return t.replace("{lang}", lang) if lang else t

    # -- editing (every edit re-parses, so spans stay right) ------------------

    def _replace(self, start, end, new_lines):
        self.lines[start:end] = new_lines
        self._parse()

    def set_meta(self, key, value):
        """Set one top-level front matter key, keeping the other lines as they are."""
        entry = dump_yaml({key: value}).rstrip("\n").split("\n")
        if not self.front:
            self._replace(0, 0, ["---", *entry, "---", ""])
            return
        start, end = self.front[0] + 1, self.front[1]
        for i in range(start, end):
            line = self.lines[i]
            if not line or line[0] in " #":
                continue
            p = _Inline(line, "")
            try:
                k = p.key()
            except LessonError:
                continue
            if k == key:
                j = i + 1
                while j < end and (not self.lines[j].strip() or self.lines[j][0] == " " or _is_item(self.lines[j])):
                    j += 1
                while j > i + 1 and not self.lines[j - 1].strip():
                    j -= 1
                self._replace(i, j, entry)
                return
        self._replace(end, end, entry)

    def set_step_meta(self, step, meta):
        """Rewrite the step block of `step` (comments in it are not kept)."""
        body = dump_yaml(meta).rstrip("\n").split("\n") if meta else []
        if step.meta_span:
            a, b = step.meta_span
            self._replace(a + 1, b, body)
        elif meta:
            self._replace(step.heading + 1, step.heading + 1, ["", "```yaml step", *body, "```"])

    def set_subtitles(self, step, lang, content):
        """Replace the subtitles of `step` in `lang`, or add a subtitles block:
        after the step and code blocks for the default language, in a
        `<!-- lang: xx -->` section at the end of the step for another language."""
        tr = step.tracks.get(lang)
        body = content.rstrip("\n").split("\n") if content.strip() else []
        if tr and tr.subtitles_span:
            a, b = tr.subtitles_span
            self._replace(a + 1, b, body)
            return
        fence = fence_for(content)
        block = [f"{fence}vtt subtitles", *body, fence]
        if lang == self.default_language:
            at = max([step.heading] + [span[1] for span in (step.meta_span, step.code_span) if span]) + 1
            self._replace(at, at, ["", *block])
        else:
            self.append_to_step(step, [f"<!-- lang: {lang} -->", "", *block])

    def append_to_step(self, step, new_lines):
        """Add lines at the end of a step, before the blank lines that separate it from the next."""
        at = step.end
        while at > step.heading + 1 and not self.lines[at - 1].strip():
            at -= 1
        self._replace(at, at, ["", *new_lines])

    def append_step(self, new_lines):
        while self.lines and not self.lines[-1].strip():
            self.lines.pop()
        self._replace(len(self.lines), len(self.lines), ["", *new_lines, ""])

    # -- export ---------------------------------------------------------------

    def to_json(self):
        """Plain data, the same shape as the player's CodePlayer.parseLesson()."""
        return {
            "meta": self.meta,
            "languages": self.languages,
            "defaultLanguage": self.default_language,
            "steps": [{
                "id": s.id,
                "meta": s.meta,
                "code": s.code,
                "tracks": {lang: {"subtitles": tr.subtitles, "explainer": tr.explainer}
                           for lang, tr in s.tracks.items()},
            } for s in self.steps],
        }


def subtitles_block(cue_texts, timings=None):
    """Cue blocks as they go inside a ```vtt subtitles fence."""
    out = []
    for i, cue in enumerate(cue_texts):
        start, end = timings[i] if timings else (i * 5.0, i * 5.0 + 5.0)
        out += [str(i + 1), f"{fmt_ts(start)} --> {fmt_ts(end)}", cue, ""]
    return "\n".join(out).rstrip("\n")


def fmt_ts(t):
    t = max(0.0, t)
    h = int(t // 3600)
    m = int((t % 3600) // 60)
    s = t - h * 3600 - m * 60
    return (f"{h:02d}:" if h else "") + f"{m:02d}:{s:06.3f}"


def parse_cues(text):
    """Cue texts of WebVTT (with or without the WEBVTT header)."""
    cues = []
    for block in re.split(r"\n{2,}", (text or "").replace("\r", "").strip()):
        lines = block.split("\n")
        idx = next((i for i, l in enumerate(lines) if "-->" in l), None)
        if idx is None:
            continue
        cue = "\n".join(lines[idx + 1:]).strip()
        if cue:
            cues.append(cue)
    return cues


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    try:
        print(json.dumps(Lesson.load(sys.argv[1]).to_json(), indent=2, ensure_ascii=False))
    except LessonError as e:
        sys.exit(f"error: {e}")
