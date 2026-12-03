---
title: Greet the user
languageLabel: JavaScript
mode: javascript
preview: console
lang: en-US
tabSize: 2
cps: 15
---

This text before the first step is for people reading the file on GitHub;
the player ignores it. Copy this file to lessons/<lesson-id>/lesson.md and
replace the steps.

# 01-variable

```yaml step
title: Store a name
chapter: Variables
typing: { fromCue: 2, toCue: 3 }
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

`const` declares a variable whose value does not change. Text values are
strings and go between quotes.

# 02-log

```yaml step
title: Print a greeting
typing: { fromCue: 1, toCue: 2 }
```

```js code
const name = "Ada";
console.log(`Hello, ${name}!`);
```

```vtt subtitles
1
00:00.000 --> 00:04.500
To show something in the console, we call [[console.log|console dot log]].

2
00:04.500 --> 00:09.500
A template literal, between backticks, puts the name inside the text.

3
00:09.500 --> 00:13.000
Open the Preview tab to see the output.
```

## Print a greeting

A template literal is text between backticks. `${...}` puts the value of an
expression inside the text:

```js
console.log(`Hello, ${name}!`);   // Hello, Ada!
```

# 03-recap

```yaml step
title: Recap
duration: 6
```

```vtt subtitles
1
00:00.000 --> 00:05.000
That is all: a variable, and a template literal to use it in a sentence.
```

## Recap

- `const` for values that do not change
- template literals for text with values in it

This step has no code block, so the code of the previous step stays.
