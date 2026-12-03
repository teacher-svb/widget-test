# Brief: one Markdown file per lesson (lesson.md)

Status: approved 2026-12-03. Board: `cwt-*` cards in `.devtool/features/`.

## Goal

A lesson is one text file, `lesson.md`, instead of a `lesson.json` plus a folder per step with `step.json`, a code file, `subtitles.vtt` and `explainer.md`. Only audio stays in separate files.

Why: one file is easier to write, review and diff. The widget can later point at a lesson hosted anywhere, through one URL (backlog card `cwt-idea-src-param`).

The folder format is removed completely: the player and the tools only read `lesson.md`. `tools/convert-lesson.py` converts old lessons.

## Location

```
lessons/
  index.json                  lesson picker list (unchanged)
  clicker-button/
    lesson.md
    audio/
      01-markup.mp3           single-language lesson
  csharp-to-js-basics/
    lesson.md
    audio/
      01-script-tag.nl.mp3    multilingual lesson
      01-script-tag.en.mp3
```

Paths in `lesson.md` (audio) are relative to the `lesson.md` file itself, not to the page that shows the player. `CodePlayer.mount(el, url)` takes the URL of the `.md` file; a URL ending in `/` gets `lesson.md` appended.

## Structure

````markdown
---
title: Build a click counter
languageLabel: HTML / CSS / JS
mode: htmlmixed
preview: html
lang: nl
tabSize: 2
cps: 16
audio: audio/{step}.mp3
---

Optional text before the first step: shown on GitHub, ignored by the player.

# 01-markup

```yaml step
title: Start with the markup
typing: { fromCue: 2, toCue: 4 }
```

```html code
<!doctype html>
<html>
...
```

```vtt subtitles
1
00:00.000 --> 00:04.500
Every web page starts from the same skeleton.

2
00:04.500 --> 00:09.500
Inside the body we add a main element.
```

## Start with the markup

Everything else in the step is the explainer.

```html
<p>Fenced examples in the explainer are just explainer text.</p>
```

# 02-style
...
````

### Rules

1. **Front matter** (between `---` lines at the very top) holds the lesson settings.
2. **A level-1 heading starts a step.** It holds only the step id: `# 02-style` (letters, digits, `-`, `_`, `.`; unique). The order of the headings is the step order. Any other `# ...` line is an error, so explainers use `##` and lower, as they already do.
3. **Special blocks** are fenced code blocks whose info string has a role as its *second* word:

   | Info string | Content | Per step |
   |---|---|---|
   | `yaml step` | step settings | at most one |
   | `<language> code`, e.g. `cpp code` | the complete code at the END of the step | at most one |
   | `vtt subtitles` or `vtt subtitles <lang>` | WebVTT cues; the `WEBVTT` header is optional | at most one per language |

   The first word is only for syntax highlighting on GitHub and in editors (`html`, `js`, `csharp`, `cpp`, `cmake`, `text`, ...); the player uses `mode` for the editor. A fence with any other info string (`js`, `yaml`, ...) is part of the explainer.
4. **Fences** use three or more backticks or tildes, at the start of the line. A block ends at a line with at least as many of the same characters. When code itself contains a line starting with ```` ``` ````, use a longer fence (four or more backticks); the tools do this automatically.
5. **Everything else** inside a step is the explainer of that step, rendered by the player's built-in Markdown renderer (same features as now).
6. A step **without a code block** keeps the previous step's code. A step without subtitles has no cues (it then needs `duration` or audio), as before.

## Lesson settings (front matter)

Unchanged meaning, same names as in `lesson.json`:

`title`, `languageLabel`, `mode`, `preview`, `lang`, `tabSize`, `cps`, `transition`, `starterCode` (a `|` block), `languages`, `defaultLanguage`, `narration`.

New:

| Key | Meaning |
|---|---|
| `audio` | Audio file of every step, relative to `lesson.md`. `{step}` is the step id, `{lang}` the language (multilingual lessons). Default: none, so the browser voice reads the subtitles |

Removed: `files` (there are no separate files), `stepsDir` and `steps` (the headings are the steps).

## Step settings (`yaml step` block)

Unchanged: `title`, `chapter`, `transition`, `mode`, `languageLabel`, `preview`, `typing` (including per-language `typing.<lang>`), `duration`. Titles and chapters can still be `{ nl: ..., en: ... }`.

New: `audio` overrides the lesson's `audio` for this step, for example `audio: audio/02-style-take2.mp3`, or `audio: null` for no audio.

Removed: `files`. Code file names such as `GripperComponent.h` were only file names; the editor header shows `languageLabel`, which already carries them where it matters.

## Multiple languages

The code and the step settings are shared. Subtitles and explainer exist per language. A line `<!-- lang: en -->` switches the language for the subtitles and explainer text that follow, until the next marker or the next step. Each step starts in `defaultLanguage`.

````markdown
---
languages: [nl, en]
defaultLanguage: nl
audio: audio/{step}.{lang}.mp3
---

# 01-script-tag

```yaml step
title: { nl: Een script koppelen, en: Linking a script }
```

```html code
...
```

```vtt subtitles
1
00:00.000 --> 00:03.000
We koppelen een script.
```

Uitleg in het Nederlands.

<!-- lang: en -->

```vtt subtitles
1
00:00.000 --> 00:03.000
We link a script.
```

Explanation in English.
````

`vtt subtitles en` (the language as third word) also works without a marker. Fallbacks stay as now: a step missing a translation uses the default language.

## YAML subset

The player has no build step and the tools use only the Python standard library, so both parse a documented subset of YAML themselves:

- `key: value` mappings, nested by indenting with spaces (no tabs)
- `- value` lists of scalars, and flow style `[nl, en]`, `{ fromCue: 2, toCue: 5 }`
- plain, `"double-quoted"` (JSON escapes) and `'single-quoted'` strings; `null`, `~`, `true`, `false`, numbers
- literal blocks `|`, `|-`, `|+`
- comments: `#` at the start of a line, or ` #` after a value

Not supported (error with a line number): anchors, tags, `>` folded blocks, multi-document, mappings inside `-` lists. A title containing `: ` or starting with a special character needs quotes: `title: "Van C# naar C++: opfrissing"`.

A test checks that the player's parser and `tools/lessonmd.py` produce the same result for every lesson.

## Errors

A malformed lesson is not played half-way: the player shows the error with the line number in `lesson.md` (for example `lesson.md, line 48: step 02-style has two code blocks`). The tools stop with the same message.

## Tools that write the file

The tools only change the part they are about and leave the rest of the file byte for byte:

| Tool | Changes |
|---|---|
| `narrate.py`, Narration Studio | the content of one `vtt subtitles` block (real timings); writes the audio file; adds `audio:` to the front matter when the lesson has none |
| `new-step.py` | appends a `# <id>` section |
| `add-language.py` | `languages`/`defaultLanguage` in the front matter, a `<!-- lang: xx -->` section per step, titles and chapters, renames audio files to the `{lang}` form |

A rewritten `yaml step` block loses comments inside it; comments elsewhere stay.

## Conversion of the current lessons

`tools/convert-lesson.py lessons/<id>` writes `lesson.md`, moves the audio files the lesson uses to `audio/` (with `git mv` where tracked) and removes the old step folders and `lesson.json`. Checked per lesson: identical code, cues, explainers, step settings, typing windows and audio bytes as with the old loader.

## Out of scope

- `embed.html?src=<url>` and the GitBook URL field (backlog card).
- Changes to the Markdown renderer, the playback model or the UI.
- Choosing the subtitle language in the Narration Studio (it uses the default language).

## Decisions (approved 2026-12-03)

1. The step heading holds only the id (`# 02-style`), the title stays in the `yaml step` block. Alternative: `# Start with the markup {#02-style}`, but titles can be multilingual.
2. Lessons live in `lessons/<id>/lesson.md` with audio in `lessons/<id>/audio/`.
3. Code file names (`GripperComponent.h`) are dropped.
