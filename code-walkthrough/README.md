# Code Walkthrough Player

A Khan Academy style "talk-through" player for code lessons. The left side is a player: an editable code editor that writes the lesson code while narration plays, with subtitles and transport controls. The right side shows the explainer text for the current step and, for HTML/CSS/JS or plain JavaScript lessons, a live preview tab.

A whole lesson is one Markdown file, `lesson.md`: settings, code, subtitles and explainer text of every step. Only the narration audio lives in separate files next to it. The design is in [docs/briefs/lesson-md.md](docs/briefs/lesson-md.md). To write or generate lessons, start with [docs/authoring-lessons.md](docs/authoring-lessons.md).

## Quick start

The player loads `lesson.md` with `fetch`, so it needs to be served over HTTP (opening `index.html` from disk will not work).

```bash
cd code-walkthrough
python3 -m http.server 8000
# open http://localhost:8000
```

Any static host works: GitHub Pages, Forgejo pages, nginx, a Moodle/Canvas file area that serves HTML, and so on.

## Folder structure

```
code-walkthrough/
  index.html              page shell with a lesson picker
  embed.html              player only, for iframes
  player/
    player.js             the player (no build step)
    player.css            layout, theme (light and dark), editor colors
  lessons/
    index.json            list of lessons shown in the picker
    clicker-button/
      lesson.md           the whole lesson: settings and every step
      audio/
        01-markup.mp3     narration per step (optional)
        02-style.mp3
  tools/
    lessonmd.py           reads and edits lesson.md (used by the other tools)
    new-step.py           add a step
    add-language.py       make a lesson multilingual
    narrate.py            generate the audio from the subtitles with local TTS
    convert-lesson.py     convert a lesson from the old folder format
    test_lessonmd.py      tests for lessonmd.py
    test-player-parser.js checks that player.js and lessonmd.py read lessons the same way
  docs/
    briefs/lesson-md.md   the lesson.md format
    authoring-lessons.md  how to write or generate a lesson (also with an AI model)
    lesson-template.md    a small lesson to copy
    narration-setup.md    Chatterbox (GPU) and Piper (CPU) setup
  narration.example.json  TTS profiles, copy to narration.json
```

## How a step works

Each step's code block contains the **complete** code as it should look when the step ends. The player diffs it against the previous step and types out the difference while the step plays: new text is typed, removed text is backspaced, and everything added in the current step is highlighted.

Because the editor state is calculated from "which step, how many seconds in", you can:

- seek anywhere on the timeline
- change one step's code and the typing for that step (and only that step) updates
- reorder, add or remove steps by moving or deleting their sections in `lesson.md`

If a step has no code block, it keeps the previous step's code. That is useful for a pure "talking" step.

### Playback speed and typing speed

The player has two separate speed controls:

- **Playback** (0.75x to 2x) changes the speed of the audio, subtitles and timeline. The typing follows along, so it stays in sync with the narration.
- **Typing** (1x, 2x, Instant) only changes how fast the code is typed inside each step. The audio, subtitles and step length stay the same. At 2x the step's code is finished in half the typing time; with Instant the step's full code appears as soon as the step starts.

The typing speed is remembered per browser. You can also set it when embedding: `CodePlayer.mount(el, url, { typingSpeed: 'instant' })` (`1`, `2` or `'instant'`).

### Pause after each step

Tick **Pause after each step** to stop at the end of every step. The step's finished code and explainer stay visible, so students can read, try things in the editor or check the preview. Pressing play continues with the next step.

The setting is remembered per browser, and can be set when embedding: `CodePlayer.mount(el, url, { pauseAfterStep: true })`.

### Editing while watching

Students can pause and edit the code at any time. The preview updates with their changes. Pressing play (or "Restore lesson code") puts the lesson code back and continues.

## lesson.md

A lesson is one Markdown file. It reads well on GitHub and in any editor, and the player needs nothing else except the audio files.

``````markdown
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

# 01-markup

```yaml step
title: The markup
typing: { fromCue: 1, toCue: 3 }
```

```html code
<!doctype html>
...
```

```vtt subtitles
1
00:00.400 --> 00:02.865
Elke webpagina begint met hetzelfde skelet:

2
00:02.865 --> 00:06.714
een doctype, een html-element, een head en een body.
```

## The markup

Everything else in the step is the explainer text.

# 02-style
...
``````

### Rules

- The **front matter** (between the `---` lines at the top) holds the lesson settings.
- A **level-1 heading** starts a step and holds only its id: `# 02-style` (letters, digits, `-`, `_`, `.`). The order of the headings is the order of the steps. Explainers use `##` and lower.
- Three kinds of fenced blocks have a meaning for the player, recognised by the **second word** of their info string:
  - `yaml step`: the step settings (at most one per step)
  - `<language> code`, for example `cpp code` or `html code`: the complete code at the END of the step (at most one). The first word only gives syntax colors on GitHub; the editor uses `mode`.
  - `vtt subtitles`: the subtitles, as WebVTT cues (the `WEBVTT` header is optional)
- **All other text** in a step, including ordinary fenced examples such as a `js` block, is the explainer.
- If the code itself contains a line starting with three backticks, use a longer fence (four backticks) around it. The tools do this for you.

The front matter and step blocks are YAML, in a small subset the player reads without a library: `key: value`, nesting by indenting with spaces, lists `[nl, en]` or `- nl`, mappings `{ fromCue: 2, toCue: 5 }`, quoted strings, `|` blocks and `#` comments. Put a value in quotes when it contains `: ` or starts with a special character: `title: "Van C# naar C++: opfrissing"`. Mistakes are reported with their line number in lesson.md, in the player and in the tools.

### Lesson settings (front matter)

| Key | Meaning |
|---|---|
| `title` | Lesson title |
| `languageLabel` | Label shown in the player header |
| `mode` | CodeMirror 5 mode: `htmlmixed`, `javascript`, `css`, `text/x-csharp`, `text/x-java`, `text/x-c++src`, ... |
| `preview` | `html` renders the code as a page, `console` runs JavaScript and shows `console.log` output, `null` hides the preview tab |
| `lang` | Language for the browser voice fallback, for example `nl-BE` or `en-US` |
| `tabSize` | Indentation width in the editor |
| `cps` | Default typing speed in characters per second |
| `audio` | Audio file of each step, relative to lesson.md. `{step}` is the step id, `{lang}` the language in a multilingual lesson. Without it there is no audio and the browser voice can read the subtitles |
| `transition` | Optional default transition for every step: `typing` (default) or `morph` |
| `starterCode` | Optional code that is already in the editor before step 1 (a `|` block) |
| `languages`, `defaultLanguage` | Make the lesson multilingual, see [Multiple languages](#multiple-languages) |
| `narration` | Narration settings for this lesson, see [narration.json](#narrationjson) |

### Step settings (yaml step block)

```yaml
title: Center and style it
typing: { fromCue: 1, toCue: 5 }
```

| Key | Meaning |
|---|---|
| `title` | Shown in the player header and the step list |
| `typing.fromCue` | Typing starts when this subtitle cue starts (cue numbers start at 1) |
| `typing.toCue` | Typing is finished when this cue ends |
| `typing.start` / `typing.end` | The same in seconds, if you prefer fixed times |
| `typing.cps` | Typing speed when no end is given, overrides the lesson `cps` |
| `transition` | `typing` (default), `morph` or `fade`, see below. Overrides the lesson `transition` |
| `mode`, `languageLabel`, `preview` | Switch editor mode, header label or preview kind from this step on. A step without them keeps what the previous step used |
| `chapter` | Groups steps in the step list under a chapter heading; only the current chapter is expanded. A step without it stays in the previous step's chapter |
| `typing.<lang>` | Typing window for one language in a multilingual lesson, for example `en: { toCue: 5 }` |
| `duration` | Only needed when there is no audio. Otherwise the step lasts as long as its audio file, or until the last subtitle ends |
| `audio` | Audio file for this step only, for example `audio/02-style-take2.mp3`, or `null` for none. Overrides the lesson's `audio` |

Use cue numbers rather than seconds. When the narration is regenerated the timings change, but "typing happens while sentences 2 to 4 are spoken" stays true.

## Morphing between two versions

With `transition: morph` a step does not type its code. Instead the code morphs from the previous step to this one, like the Morph transition in PowerPoint: tokens that appear in both versions slide to their new place, removed tokens fade out and new tokens fade in. Afterwards the new tokens stay highlighted.

Combined with `mode`, `languageLabel` and `preview` this shows one piece of code turning into another language. The lesson `csharp-to-js-basics` morphs C# code into JavaScript, for example in its "let and const" step:

```yaml step
title: let and const in JavaScript
chapter: Variabelen
transition: morph
mode: javascript
languageLabel: JavaScript
preview: console
typing: { fromCue: 2 }
```

- The `typing` window sets when the morph plays. Without an end (`toCue` or `end`) a morph takes 2 seconds.
- `transition: fade` crossfades to the new code without moving any tokens (1.2 seconds by default). Use it when the code changes to something unrelated, for example at the start of a new chapter.
- During the morph the header shows both languages, for example `C# → JavaScript`. The editor switches to the new mode halfway.
- Tokens are matched on their exact text, so keep names the same where you want them to travel (`age` stays `age`). Renamed tokens crossfade.
- Typing speed applies to morphs too: 2x halves the morph, Instant skips it. With "reduce motion" turned on in the operating system, the morph is a crossfade without movement.

## Subtitles

WebVTT cues inside the step's `vtt subtitles` block. The cue times are relative to the start of the step.

```vtt subtitles
1
00:00.000 --> 00:04.500
Every web page starts from the same skeleton.

2
00:04.500 --> 00:09.500
Inside the body we add a main element.
```

Subtitles do double duty: they are shown under the editor (toggle with CC), and when a step has no audio the **Voice** toggle reads them aloud with the browser's speech synthesis. That lets you prototype a lesson before recording anything. Browser voices speak at their own pace, so in voice mode the timeline waits at the end of each subtitle until the sentence is finished. Steps can then take a little longer than their timings say.

### Showing one thing and saying another

Write `[[shown|spoken]]` inside a cue to display the first part and pronounce the second, for example `We use [[count++|count plus plus]] here.` The player shows "count++" and both the browser voice and `tools/narrate.py` say "count plus plus". For words that come back in every lesson, use the lexicon in `narration.json` instead.

### From a recording

If you record narration yourself, Whisper can create the subtitles:

```bash
whisper audio.mp3 --language en --output_format vtt
```

Then paste the cues from the `.vtt` file into the step's subtitles block.

## Generating narration with local TTS

`tools/narrate.py` turns the subtitles of each step into an audio file with a local TTS engine, so the subtitles are the script and the audio follows from them.

For every step it:

1. reads the cue texts from the step's subtitles block (the timings in it are ignored)
2. generates one clip per cue and caches it, so only new or changed sentences are generated again
3. joins the clips with short pauses into the step's audio file (the lesson's `audio` pattern, by default `audio/<step>.mp3`), with loudness normalized across steps
4. writes the real timings into the subtitles block, and adds `audio: audio/{step}.mp3` to the front matter when the lesson had no audio yet. The rest of lesson.md stays exactly as it was

Steps with `audio: null` are skipped.

Because typing uses cue numbers, it follows the new timings automatically.

```bash
cp narration.example.json narration.json      # then set your server, voice and lexicon
python3 tools/narrate.py lessons/clicker-button --dry-run    # what would be generated
python3 tools/narrate.py lessons/clicker-button              # generate
python3 tools/narrate.py lessons/clicker-button --steps 02-style   # one step after editing it
python3 tools/narrate.py lessons/clicker-button --profile piper    # fast draft voice
```

It needs Python 3.10 or newer and ffmpeg, nothing else.

### narration.json

| Key | Meaning |
|---|---|
| `default` | Profile used when neither the command line nor the lesson picks one |
| `settings` | Shared settings for all profiles |
| `profiles` | Named engine setups, for example `chatterbox`, `piper`, `qwen-en` |
| `engine` | `openai` (any OpenAI-style `/v1/audio/speech` server), `command` (runs a program) or `studio` (Narration Studio, see below) |
| `baseUrl`, `path`, `model`, `voice` | Server settings for the `openai` engine |
| `extra` | Extra fields sent with every request, for example Chatterbox's `exaggeration` |
| `apiKeyEnv` | Name of an environment variable holding an API key, if the server needs one |
| `command` | Argument list for the `command` engine. Placeholders: `{out}`, `{text}`, `{text_file}`, `{speed}`, `{length_scale}` |
| `leadIn`, `gap`, `tail` | Seconds of silence before the first cue, between cues and after the last cue |
| `trimSilence` | Trim silence the engine adds around each clip, so the gaps are predictable |
| `loudnorm` | Normalize loudness so all steps play at the same volume |
| `lexicon` | Words to pronounce differently, for example `"getElementById": "get element by id"` |
| `cacheDir` | Where clips are cached, default `.narration-cache` next to `narration.json` |
| `languages` | Settings per language, for example `{ "en": { "profile": "chatterbox-en", "lexicon": { ... } } }`. Applied on top of `settings`, below the profile. A single-language lesson uses the language of its `lang` (`nl-BE` uses `nl`) |

A lesson can override any of these with `narration` in its front matter, for example a different profile or extra lexicon entries for that lesson:

```yaml
narration:
  profile: chatterbox
  lexicon: { flexbox: flex box }
```

Settings that change the sound (engine, voice, model, speed, `extra`) are part of the cache key, so changing them regenerates the clips. Changing the server address does not.

### Using Narration Studio as the engine

With `"engine": "studio"` the script hands each step to Narration Studio, which does the generation. You get the studio's models (Chatterbox, Babbeldoos, ElevenLabs, Piper), its cache and its pronunciation list, while the audio and timings are still written into your local lesson.

```json
"studio": {
  "engine": "studio",
  "baseUrl": "http://192.168.50.203:8090",
  "model": "babbeldoos",
  "voice": "syndias",
  "params": { "style": "Narration", "strength": 1.0 }
}
```

| Key | Meaning |
|---|---|
| `baseUrl` | address of the studio |
| `model` | the studio's model id: `chatterbox`, `babbeldoos`, `elevenlabs`, `piper`, or one from its `engines.json` |
| `voice` | voice id or voice name as the studio lists it. A name is handy for ElevenLabs, whose ids are not readable; when two voices share a name, use the id |
| `params` | the model's settings, with the same names as in the studio (for example `exaggeration`, `style`, `strength`, `model_id`, `stability`) |
| `keepOutputs` | `true` (default) keeps each step as an output in the studio's Library; `false` deletes it after downloading |
| `leadIn`, `gap`, `tail`, `lexicon` | as for the other engines; the studio's own pronunciation list is applied as well |

Each step keeps the same output in the studio between runs (remembered in `.narration-cache/<profile>/studio-jobs.json`). Unchanged sentences are not generated again, and a sentence you regenerated by hand in the studio keeps that take. `--force` does nothing with this engine; use **Generate again** in the studio instead. The script checks at the start that the model is ready and the voice exists, and lists the available voices when it does not.

`python3 tools/narrate.py lessons/clicker-button --profile studio`

See [docs/narration-setup.md](docs/narration-setup.md) for running Chatterbox Multilingual on the GPU, cloning your own voice, and Piper as a CPU draft voice.

## Multiple languages

Only what is language-specific needs a version per language: subtitles, explainer and audio. The code and the step settings are shared.

List the languages once in the front matter, and put `{lang}` in the audio pattern:

```yaml
languages: [nl, en]
defaultLanguage: nl
audio: audio/{step}.{lang}.mp3
```

In each step, the subtitles and explainer text come first in the default language. A line `<!-- lang: en -->` switches to another language for the text that follows, until the next such line or the next step:

````markdown
# 01-markup

```yaml step
title: { nl: De opmaak, en: The markup }
```

```html code
...
```

```vtt subtitles
1
00:00.400 --> 00:02.865
Elke webpagina begint met hetzelfde skelet.
```

Uitleg in het Nederlands.

<!-- lang: en -->

```vtt subtitles
1
00:00.400 --> 00:02.865
Every web page starts from the same skeleton.
```

Explanation in English.
````

`vtt subtitles en` (the language as third word) also works without a `<!-- lang -->` line. Lessons without `languages` have one language and no markers.

### Translate cue by cue

Typing uses cue numbers, so translate sentence by sentence and keep the same number of cues. Then one `typing` setting works for every language. When a translation really needs a different split, override it for that language:

```yaml
typing: { fromCue: 2, toCue: 4, en: { fromCue: 2, toCue: 5 } }
```

Translating cue by cue has a bonus: the player can show English subtitles over Dutch audio, using the Dutch timings. That helps exchange students before any English audio is recorded. If the cue counts of the two languages differ, the player shows the audio's own subtitles instead.

Step titles and chapters can be translated too: `title: { nl: De opmaak, en: The markup }`.

### In the player

A multilingual lesson gets two menus in the controls:

- **Audio**: the language of the narration, and with it the timing of every step
- **Subtitles**: the language of the subtitles, the explainer and the step titles, or Off

Both start in the browser's language when the lesson has it, otherwise in `defaultLanguage`, and the viewer's choice is remembered. When embedding: `CodePlayer.mount(el, url, { language: 'en', subtitleLanguage: 'nl' })` (`subtitleLanguage` can also be `'off'`).

A step that is missing a translation (no subtitles and no audio in that language) falls back to the default language, so a half-translated lesson still plays. A step with subtitles but no audio in a language is read by the browser voice in that language.

### Adding a language

```bash
python3 tools/add-language.py lessons/clicker-button en
```

This copies every step's subtitles and explainer of the default language into a new `<!-- lang: en -->` section at the end of the step, with the same cues, ready to translate in place. Step titles and chapters become `{ nl: ..., en: ... }`. A lesson without `languages` is converted first: its front matter gets `languages` and `defaultLanguage` (from `lang` or `--from nl`), and its audio files are renamed to the `{lang}` form (`audio/01-markup.mp3` becomes `audio/01-markup.nl.mp3`).

### Narration per language

```bash
python3 tools/narrate.py lessons/clicker-button             # every language
python3 tools/narrate.py lessons/clicker-button --lang en   # only English
```

Each language can use its own profile and lexicon. Babbeldoos is Dutch only, so English goes through ElevenLabs or Chatterbox. Set it for all lessons in `narration.json`:

```json
"languages": {
  "nl": { "lexicon": { "console.log": "console punt log" } },
  "en": { "profile": "elevenlabs-en", "lexicon": { "console.log": "console dot log" } }
}
```

or for one lesson in its front matter:

```yaml
narration:
  nl: { profile: studio-flemish }
  en: { profile: studio-en }
```

The profile is taken from `--profile`, then the lesson, then `narration.json`'s `languages`, then `default`.

## Explainer

All text of a step outside its step, code and subtitles blocks. Supported: headings (`##` and lower; `#` starts a step), paragraphs, bullet and numbered lists, blockquotes, fenced code blocks, inline code, bold, italic and links. Tables are not supported by the built-in renderer.

## Live preview

- `"preview": "html"` puts the editor content in a sandboxed iframe (`sandbox="allow-scripts"`), so student code cannot reach the parent page, cookies or storage.
- `"preview": "console"` runs the editor content as JavaScript in the same kind of sandbox and lists `console.log` output and errors.

While the lesson types, the preview refreshes at most every 0.7 seconds. While a student edits, it refreshes 0.3 seconds after they stop typing.

## Adding a step

```bash
python3 tools/new-step.py lessons/clicker-button 05-reset "Add a reset button"
```

This adds a `# 05-reset` section at the end of lesson.md with a copy of the previous step's code, a step block with the title, and stub subtitles and explainer (per language in a multilingual lesson). Then edit the code block to its end state. To put a step elsewhere, move its section.

## Adding a lesson

1. Create `lessons/<lesson-id>/lesson.md` (copy an existing lesson to start).
2. Add `{ "id": "<lesson-id>", "title": "...", "summary": "..." }` to `lessons/index.json`.
3. Link straight to it with `index.html#<lesson-id>`.

### Converting a lesson from the old folder format

Lessons used to be a `lesson.json` with a folder per step (`step.json`, a code file, `subtitles.vtt`, `explainer.md`, `audio.mp3`). Convert one with:

```bash
python3 tools/convert-lesson.py lessons/<lesson-id>
```

It writes `lesson.md`, moves the audio to `audio/`, checks that the new file has the same code, subtitles, explainers and settings, and only then removes the old files (with git when they are tracked). `--keep` leaves the old files in place.

### Checks

```bash
python3 -m unittest discover -s tools -p 'test_*.py'   # lessonmd.py; every lesson parses
node tools/test-player-parser.js                       # player.js and lessonmd.py agree
```

## Embedding the player in another page

```html
<link rel="stylesheet" href="player/player.css">
<div id="lesson"></div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/codemirror.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/codemirror/5.65.16/mode/javascript/javascript.min.js"></script>
<script src="player/player.js"></script>
<script>
  CodePlayer.mount(document.getElementById('lesson'), 'lessons/js-arrays/lesson.md');
</script>
```

Load the CodeMirror modes your lesson needs (`htmlmixed` also needs `xml`, `javascript` and `css`; C# needs `clike`). Without CodeMirror the player falls back to a plain text editor, so it also works offline, just without syntax colors.

The second argument is the URL of the lesson.md, relative to the page; audio paths inside it are relative to the lesson.md. `mount` returns a promise. After mounting, `element.codePlayer` exposes `play()`, `pause()`, `seek(seconds)` and `step(index)`.

### In an iframe: embed.html

`embed.html` shows only the player, without the page title and lesson picker, for use in an iframe (an LMS, another site, GitBook):

```html
<iframe src="https://your-host/code-walkthrough/embed.html?lesson=clicker-button"
        style="width: 100%; height: 1120px; border: 0"></iframe>

<iframe src="https://your-host/code-walkthrough/embed.html?src=https%3A%2F%2Fraw.githubusercontent.com%2Fuser%2Frepo%2Fmain%2Flessons%2Fmy-lesson%2Flesson.md"
        style="width: 100%; height: 1120px; border: 0"></iframe>
```

| Parameter | Meaning |
|---|---|
| `lesson` | Lesson id: plays `lessons/<id>/lesson.md` from the player's own host. `embed.html#<lesson-id>` also works |
| `src` | Instead of `lesson`: the https URL of a `lesson.md` anywhere, for example on `raw.githubusercontent.com`. Its host must allow other sites to read it (CORS); audio paths are relative to that URL. URL-encode it in links |
| `lang` | Audio language of a multilingual lesson |
| `sub` | Subtitle language, or `off` |
| `typing` | `1`, `2` or `instant` |
| `pause` | `1` to pause after each step |
| `theme` | `light` or `dark`. Default: follow the system |

When the content column is narrower than 900px the player stacks the explainer under the editor, at a fixed height. The page reports its height to the parent window with GitBook's `@webframe.resize` message. Other hosts ignore that message, so give the iframe a fixed height there (about 1120px when stacked).

### In GitBook

GitBook pages can't run your own scripts, so the player goes in through a custom block: a small GitBook integration that renders `embed.html` in a frame. Editors paste the URL of a `lesson.md` into the block. See [../gitbook-integration/README.md](../gitbook-integration/README.md).

## Keyboard

| Key | Action |
|---|---|
| Space or K | Play / pause (when the editor does not have focus) |
| Left / Right | Back / forward 5 seconds |
