---
title: "JavaScript: arrays and loops"
languageLabel: JavaScript
mode: javascript
preview: console
lang: nl-NL
tabSize: 2
cps: 15
audio: audio/{step}.mp3
---

# 01-array

```yaml step
title: An array of scores
typing: { fromCue: 1, toCue: 3 }
```

```js code
const scores = [12, 7, 21, 15];

console.log(scores.length);
console.log(scores[0]);
```

```vtt subtitles
1
00:00.400 --> 00:05.313
Een array is een geordende lijst van waarden, geschreven tussen vierkante haken.

2
00:05.313 --> 00:09.278
length vertelt je hoeveel items erin zitten. Hier zijn dat er vier.

3
00:09.278 --> 00:13.594
Items worden genummerd vanaf nul, dus scores nul is het eerste item.
```

## An array of scores

```js
const scores = [12, 7, 21, 15];
```

- `scores.length` is `4`
- `scores[0]` is `12`, the **first** item
- `scores[3]` is `15`, the last item

Open **Live preview** to see the console output. Try logging `scores[4]` and see what you get.

# 02-loop

```yaml step
title: Loop and calculate
typing: { fromCue: 1, toCue: 3 }
```

```js code
const scores = [12, 7, 21, 15];

let total = 0;
for (const score of scores) {
  total += score;
}

console.log("Total:", total);
console.log("Average:", total / scores.length);
```

```vtt subtitles
1
00:00.400 --> 00:03.665
Om alle scores op te tellen, beginnen we met een totaal van nul.

2
00:03.665 --> 00:09.992
Een for of-lus geeft ons elk item om de beurt. We tellen elke score op bij het totaal.

3
00:09.992 --> 00:15.909
Na de lus loggen we het totaal en het gemiddelde: het totaal gedeeld door het aantal scores.
```

## Loop and calculate

`for...of` walks over the values of an array, one at a time:

```js
for (const score of scores) {
  total += score;
}
```

`total += score` is short for `total = total + score`.

**Challenge:** also find the highest score. Start with `let best = scores[0];` and update it inside the loop.
