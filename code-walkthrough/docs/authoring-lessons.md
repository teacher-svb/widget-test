# Writing and generating lessons for the Code Walkthrough player

This guide is for anyone who makes lessons for the player, by hand or with an AI model: other course projects, other teams, other agents. You need no knowledge of the player's code.

A lesson is **one Markdown file, `lesson.md`**, plus optional audio files. The player opens it, types the code of each step into an editor while the subtitles (and audio, or the browser's voice) explain it, and shows an explainer text next to it.

- Format specification: [briefs/lesson-md.md](briefs/lesson-md.md)
- Full reference of every setting: [../README.md](../README.md#lessonmd)
- A small, valid lesson to copy: [lesson-template.md](lesson-template.md)

## 1. What a lesson looks like

````markdown
---
title: Greet the user              # lesson settings (YAML front matter)
languageLabel: JavaScript
mode: javascript
preview: console
lang: en-US
---

# 01-variable

```yaml step
title: Store a name
typing: { fromCue: 2, toCue: 3 }   # type the code while cues 2 to 3 are spoken
```

```js code
const name = "Ada";
```

```vtt subtitles
1
00:00.000 --> 00:04.000
We start with a single piece of data: a name.

2
00:04.000 --> 00:08.000
The keyword const creates a variable that we will not reassign.

3
00:08.000 --> 00:12.000
Its value is the text Ada, between double quotes.
```

## Store a name

Everything else in the step is the explainer, shown next to the editor.
````

The four parts of a step:

| Part | What it is | Required |
|---|---|---|
| `# <id>` | Starts the step. Letters, digits, `-`, `_`, `.`; unique. Use a number prefix: `01-markup`, `02-style` | yes |
| ` ```yaml step ` | Step settings: title, typing window, chapter, transition, ... | no, but give every step a `title` |
| ` ```<lang> code ` | The **complete** code as it is at the END of the step. The player types the difference with the previous step | no: without it the previous code stays |
| ` ```vtt subtitles ` | What is said, one sentence per cue. Also the narration script | no, but without it the step is silent |
| other text | The explainer | no |

## 2. Workflow

1. **Plan the steps.** Write down the end result, then cut it into steps that each add one idea. 3 to 8 lines of new code per step is comfortable to watch; a step that types 30 lines is too long.
2. **Write the code of every step as a complete file.** Not a diff, no `...` placeholders: what the student would see in the editor after that step. Check that every step's code is correct on its own (runs, compiles), because students pause and run it.
3. **Write the subtitles.** One sentence per cue, about 8 to 20 words. Say *what* is typed and *why*. The first cue usually introduces the step before any typing starts.
4. **Connect typing to the subtitles** with `typing: { fromCue: n, toCue: m }`: the code is typed while cues n to m are spoken. Use cue numbers, not seconds; they stay right when the narration is regenerated.
5. **Write the explainer**: the idea of the step in a few short paragraphs, a small code example if useful, and optionally a **Try it** suggestion for a pause.
6. **Validate** (section 5), **preview** in the player, and **narrate** (section 7) when the text is final.

## 3. Lesson settings (front matter)

```yaml
title: Greet the user
languageLabel: JavaScript      # shown in the editor header
mode: javascript               # editor mode, see below
preview: console               # html | console | null
lang: en-US                    # voice language when there is no audio
tabSize: 2
cps: 15                        # typing speed (characters per second) when a step gives no end cue
audio: audio/{step}.mp3        # only once the audio exists, see section 7
starterCode: |                 # optional: code in the editor before step 1
  <!doctype html>
  <html>
  </html>
```

| `mode` | for |
|---|---|
| `htmlmixed` | HTML with CSS and JavaScript (use `preview: html`) |
| `javascript` | JavaScript (use `preview: console` to show `console.log` output) |
| `css` | CSS |
| `text/x-csharp`, `text/x-java`, `text/x-c++src`, `text/x-csrc` | C#, Java, C++, C (`preview: null`) |

The page that shows the player must load the matching CodeMirror 5 mode; `index.html` and `embed.html` in this repo load the common ones.

## 4. Step settings

```yaml step
title: Print a greeting
chapter: Output                # groups steps in the step list; later steps stay in it
typing: { fromCue: 2, toCue: 4 }
transition: morph              # typing (default) | morph | fade
mode: text/x-csharp            # switch editor mode from this step on
languageLabel: Program.cs      # switch the header label from this step on
preview: null                  # switch the preview from this step on
duration: 6                    # seconds; only used when the step has no audio
```

- **typing**: `fromCue` and `toCue` are cue numbers (from 1). Without `toCue` the player types at `cps`. Without `typing` the code is typed from second 1.
- **transition: morph** moves matching tokens from the old code to the new code instead of typing. Use it to show one piece of code turning into another (C# to JavaScript, a loop rewritten as `map`). Keep names identical where you want them to travel. **fade** crossfades to unrelated code, for example at the start of a chapter. A morph takes 2 seconds unless the typing window gives an end.
- **mode**, **languageLabel**, **preview** and **chapter** carry over to the next steps until a step changes them.

## 5. Rules that make a valid file

These are checked; a broken file shows an error with its line number instead of playing.

- The front matter is the very first thing in the file, between two `---` lines.
- A line starting with `# ` (one hash and a space) always starts a step and must hold only the id. Explainer headings are `##` and lower. A `#` line *inside* a fenced block (C# `#region`, a shell comment) is fine.
- At most one step block and one code block per step, and one subtitles block per language.
- If the code contains a line that starts with three backticks (Markdown in the code, for example), put four backticks around the code block.
- YAML is a small subset: `key: value`, nesting with spaces (no tabs), `[a, b]` lists, `{ a: 1 }` mappings, quotes, `|` blocks, `#` comments. Put a value in quotes when it contains `: ` or starts with one of `- ? : , [ ] { } # & * ! | > ' " % @` and backtick: `title: "C# to C++: a refresher"`.
- Subtitle cues need a timing line (`00:01.000 --> 00:04.000`); the numbers above it are optional but help when you refer to cues in `typing`. Times are relative to the start of the step and must not overlap.
- The explainer supports headings, paragraphs, lists, blockquotes, fenced code, inline code, bold, italic and links. Not tables or images.

Check a file:

```bash
python3 tools/lessonmd.py path/to/lesson.md
```

It prints the parsed lesson as JSON, or `error: path/to/lesson.md, line 48: ...`. It needs Python 3.10 or newer and nothing else; `tools/lessonmd.py` can be copied into another project on its own.

Also check by reading:

- every `fromCue`/`toCue` is at most the number of cues in that step
- every step's code is complete and correct
- the subtitles say what the typing shows, in the same order

## 6. Preview

The player loads `lesson.md` with `fetch`, so serve the folder over HTTP:

```bash
cd code-walkthrough
python3 -m http.server 8000
```

Put the lesson in `lessons/<lesson-id>/lesson.md`, add it to `lessons/index.json`:

```json
{ "id": "greet-the-user", "title": "Greet the user", "summary": "Variables and template literals." }
```

and open `http://localhost:8000/index.html#greet-the-user`. Without audio, turn on **Voice** to hear the browser read the subtitles. Then watch it once at normal speed: is the typing in step with what is said, and is no step too long?

## 7. Narration

Without audio files the lesson works with the browser voice. For real narration:

- **Generate it** with `tools/narrate.py` and a TTS server (see the README, "Generating narration with local TTS"), or with Narration Studio. Both write `audio/<step>.mp3` next to `lesson.md`, put the real timings into the subtitles blocks, and add `audio: audio/{step}.mp3` to the front matter.
- **Record it yourself**: one file per step, `audio/<step-id>.mp3`, add `audio: audio/{step}.mp3` to the front matter, and fix the subtitle timings to the recording (for example with Whisper: `whisper audio.mp3 --output_format vtt`, then paste the cues).

Write the subtitles for the ear: spell out what a voice cannot read. `[[shown|spoken]]` shows one text and speaks another: `We call [[console.log|console dot log]].` Words that come back in every lesson go in the lexicon of `narration.json` instead.

## 8. More than one language

The code and the step settings are shared; subtitles, explainer and audio exist per language.

````markdown
---
languages: [nl, en]
defaultLanguage: nl
audio: audio/{step}.{lang}.mp3
---

# 01-variable

```yaml step
title: { nl: Een naam bewaren, en: Store a name }
```

```js code
const name = "Ada";
```

```vtt subtitles
1
00:00.000 --> 00:04.000
We beginnen met één gegeven: een naam.
```

Uitleg in het Nederlands.

<!-- lang: en -->

```vtt subtitles
1
00:00.000 --> 00:04.000
We start with a single piece of data: a name.
```

Explanation in English.
````

Translate cue by cue and keep the same number of cues, so `typing` works for every language. `python3 tools/add-language.py lessons/<id> en` makes the copies for you.

## 9. Generating a lesson with an AI model

Give the model the template ([lesson-template.md](lesson-template.md)), the topic and the audience, and these instructions. Then validate (section 5) and review the result yourself: the model's code must still be checked like any code.

```text
Write a lesson for the Code Walkthrough player as ONE file, lesson.md. Output only the file.

Format:
- Start with YAML front matter between --- lines: title, languageLabel, mode, preview, lang, tabSize, cps.
  Do not add an audio key.
- Every step starts with a line "# <id>" (only the id: 01-name, 02-name, ...). Never use "# " for anything else;
  explainer headings start at "##".
- In every step, in this order:
  1. a ```yaml step block with title and typing: { fromCue: n, toCue: m }
  2. a ```<language> code block with the COMPLETE code at the end of the step (never a diff, never "..."),
     correct and runnable on its own
  3. a ```vtt subtitles block: numbered cues, one sentence of 8-20 words each, timings
     00:00.000 --> 00:04.000 etc., about 2.5 words per second, starting at 00:00.000, no overlap
  4. the explainer: a "## <title>" heading, 2-4 short paragraphs, optionally a small fenced example
     and a "**Try it:**" line. No tables, no images.
- typing.fromCue/toCue must refer to existing cues of that step, and the cues in that range must
  describe what is being typed. Cue 1 usually introduces the step before typing starts.
- Each step adds one idea and about 3-8 lines of code.
- Quote YAML values that contain ": " or start with a special character.
- If code contains a line starting with ```, fence it with four backticks.
- Write subtitles for speech: spell out symbols, or use [[shown|spoken]], e.g. [[i++|i plus plus]].

Topic: <topic>
Audience and prior knowledge: <audience>
Language of subtitles and explainer: <language>
Programming language / editor mode: <language> / <mode>
Number of steps: <n>
```

For a lesson that converts code from one language to another, add: "Use transition: morph in the steps where the same code is rewritten in the other language; keep identifier names the same so they move instead of fade; change mode and languageLabel in that step."

## 10. Using a lesson in another project

- **On a page you control**: load the player and mount the lesson by URL. Audio paths are resolved relative to `lesson.md`.

  ```html
  <link rel="stylesheet" href="player/player.css">
  <div id="lesson"></div>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/codemirror.min.js"></script>
  <script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/mode/javascript/javascript.min.js"></script>
  <script src="player/player.js"></script>
  <script>
    CodePlayer.mount(document.getElementById('lesson'), 'lessons/greet-the-user/lesson.md');
  </script>
  ```

  A lesson on another domain also works if that server sends CORS headers (`Access-Control-Allow-Origin`) for `lesson.md` and the audio.
- **In an iframe or LMS**: `embed.html?src=<url>` plays the `lesson.md` at that https URL (URL-encoded), for example `https://raw.githubusercontent.com/<user>/<repo>/main/lessons/<id>/lesson.md`. The lesson can live in your own repository; its host must send CORS headers, as `raw.githubusercontent.com` does. `embed.html?lesson=<id>` plays `lessons/<id>/lesson.md` from the player's own host instead.
- **In GitBook**: insert the *Code walkthrough* block and paste the https URL of the `lesson.md` into its *Lesson URL* field, or paste a `raw.githubusercontent.com` link to it straight into the page (other hosts must first be added to `urlUnfurl` in the integration's manifest). See `gitbook-integration/README.md`.
- **Checking in CI**: run `python3 tools/lessonmd.py` on every `lesson.md`; it exits with an error on a broken file.
