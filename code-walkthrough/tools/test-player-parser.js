#!/usr/bin/env node
// Checks that the player's lesson.md parser (player/player.js) and
// tools/lessonmd.py agree: on every lesson in lessons/, on YAML samples, and on
// which malformed files they refuse.
//
//   node tools/test-player-parser.js
'use strict';
const fs = require('fs');
const path = require('path');
const vm = require('vm');
const { execFileSync } = require('child_process');

const root = path.resolve(__dirname, '..');
const ctx = vm.createContext({ URL, console, Intl });
vm.runInContext(fs.readFileSync(path.join(root, 'player/player.js'), 'utf8'), ctx);
const { parseLesson } = ctx.CodePlayer;
const { parseYaml } = ctx.CodePlayer._internal;

// Run the Python side on a batch of inputs: [{kind: 'lesson'|'yaml', text}] -> [{ok, value} | {ok: false}]
function python(inputs) {
  const script = `
import json, sys
sys.path.insert(0, ${JSON.stringify(path.join(root, 'tools'))})
from lessonmd import Lesson, LessonError, parse_yaml
out = []
for item in json.load(sys.stdin):
    try:
        v = Lesson(item["text"], "t.md").to_json() if item["kind"] == "lesson" else parse_yaml(item["text"])
        out.append({"ok": True, "value": v})
    except LessonError as e:
        out.append({"ok": False, "error": str(e)})
print(json.dumps(out))`;
  return JSON.parse(execFileSync('python3', ['-c', script], { input: JSON.stringify(inputs) }).toString());
}

function js(item) {
  try {
    return { ok: true, value: item.kind === 'lesson' ? parseLesson(item.text, 't.md') : parseYaml(item.text) };
  } catch (e) {
    if (e.name !== 'LessonError') throw e;
    return { ok: false, error: e.message };
  }
}

// Same data, whatever object prototype the vm context gave it.
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);

const F = '```';
const inputs = [];
for (const dir of fs.readdirSync(path.join(root, 'lessons'))) {
  const file = path.join(root, 'lessons', dir, 'lesson.md');
  if (fs.existsSync(file)) inputs.push({ name: `lessons/${dir}`, kind: 'lesson', text: fs.readFileSync(file, 'utf8') });
}
const lessonCount = inputs.length;
[
  'a: null\nb: ~\nc: true\nd: 12\ne: -1.5\nf: plain text\ng: "q\\"x: y"\nh: \'it\'\'s\'\ni: C# x  # c\nj: a/{s}.mp3\nk:',
  'n:\n  nl:\n    lexicon:\n      C++: C plus plus\n      std::move: m\nl:\n- nl\n- en\nt: { a: 2, en: { b: [1, 2] }, s: \'a, b\' }',
  'a: |\n  x\n    y\n\nb: 1', 'a: |-\n  x', 'a: |+\n  x\n\nb: 1', 'a: |\n  if x:\n  \tgo()',
  'a: 1.0\nb: 1e3\nc: .5\nd: -0\ne: "\\u00e9"\nf: [ ]\ng: {}',
  // refused by both
  'a: 1\n  b: 2', 'a: [1, 2', 'a: 1\na: 2', 'a: >\n  x', 'l:\n- k: v', 'a:\n\tb: 1', 'a: "x', "a: 'x", 'a: [1 2]',
].forEach((text, i) => inputs.push({ name: `yaml #${i + 1}`, kind: 'yaml', text }));
[
  `---\nlanguages: [nl, en]\n---\n# a\n${F}vtt subtitles\n1\n00:00.000 --> 00:01.000\nHoi.\n${F}\nUitleg.\n<!-- lang: en -->\nText.\n# b\n${F}vtt subtitles en\n${F}`,
  `# a\n${F}${F}md code\n${F}js\nx\n${F}\n${F}${F}\n\n${F}js\n# no heading\n${F}\n#include <x>`,
  // refused by both
  '# Two words', '# a\n# a', `${F}cpp code\nx\n${F}`, `# a\n${F}cpp code\nx`, `# a\n<!-- lang: en -->`,
  `---\nlanguages: [nl]\n---\n# a\n${F}vtt subtitles fr\n${F}`, '---\ntitle: x', `# a\n${F}yaml step\ntitle: [x\n${F}`,
  `# a\n${F}yaml step\n- x\n${F}`, `---\nlanguages: [nl]\ndefaultLanguage: en\n---`,
  '\ufeff---\ntitle: BOM\n---\n# a', `---\na: 1\na: 2\n---`, `# a\n${F}yaml step\nx: 1\nx: 2\n${F}`,
  `# a\n${F}js\nx\n# b`, 'intro\n~~~\n# a', `# a\n${F}${F}md code\n${F}\n${F}${F}\n~~~~\n# not a step\n~~~~~`,
].forEach((text, i) => inputs.push({ name: `lesson #${i + 1}`, kind: 'lesson', text }));

const py = python(inputs);
let failed = 0;
inputs.forEach((item, i) => {
  const a = js(item), b = py[i];
  const ok = a.ok === b.ok && (a.ok ? same(a.value, b.value) : a.error === b.error);
  if (!ok) {
    failed++;
    console.log(`FAIL ${item.name}\n  player: ${JSON.stringify(a).slice(0, 400)}\n  python: ${JSON.stringify(b).slice(0, 400)}`);
  }
});
if (lessonCount === 0) { failed++; console.log('FAIL no lessons found in lessons/*/lesson.md'); }
console.log(`${inputs.length - failed}/${inputs.length} agree (${lessonCount} lessons)`);
process.exit(failed ? 1 : 0);
