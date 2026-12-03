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
<html>
<head>
  <title>Click counter</title>
</head>
<body>
  <main class="counter">
    <p class="label">Clicks</p>
    <output id="count">0</output>
    <button id="add">Click me</button>
  </main>
</body>
</html>
```

```vtt subtitles
1
00:00.400 --> 00:02.865
Elke webpagina begint met hetzelfde skelet:

2
00:02.865 --> 00:06.714
een doctype, een html-element, een head en een body.

3
00:06.714 --> 00:12.351
In de body voegen we een main-element toe. Daarin komt alles wat onze teller nodig heeft.

4
00:12.351 --> 00:17.681
Een output-element toont het huidige getal, en met een knop kan de gebruiker het aanpassen.

5
00:17.681 --> 00:19.842
Let op de id's op de output en de knop.

6
00:19.842 --> 00:23.623
JavaScript gebruikt die later om deze elementen terug te vinden.
```

## The markup

We start with plain HTML and no styling at all. The page needs three things:

- a **label** so people know what is being counted
- an `<output>` element that shows the number
- a `<button>` to increase it

`<output>` is a good fit here: it is meant for the result of a calculation or a user action, and screen readers announce it as such.

> Give elements an `id` when you know your script needs to find exactly that element. Classes are for styling groups of elements.

Open the **Live preview** tab to see the unstyled result.

# 02-style

```yaml step
title: Center and style it
typing: { fromCue: 1, toCue: 5 }
```

```html code
<!doctype html>
<html>
<head>
  <title>Click counter</title>
  <style>
    body {
      font-family: system-ui, sans-serif;
      display: grid;
      place-items: center;
      min-height: 100vh;
      margin: 0;
    }
    .counter { text-align: center; }
    #count {
      display: block;
      font-size: 4rem;
      font-weight: 700;
    }
    button {
      font: inherit;
      padding: 0.6em 1.4em;
      border: 0;
      border-radius: 999px;
      background: #2b54cf;
      color: white;
      cursor: pointer;
    }
  </style>
</head>
<body>
  <main class="counter">
    <p class="label">Clicks</p>
    <output id="count">0</output>
    <button id="add">Click me</button>
  </main>
</body>
</html>
```

```vtt subtitles
1
00:00.400 --> 00:08.070
Nu voegen we een style-element toe aan de head. Zonder CSS ziet de pagina eruit als een document uit 1995.

2
00:08.070 --> 00:16.353
Op de body gebruiken we CSS grid met place-items center. Dat centreert de teller zowel horizontaal als verticaal.

3
00:16.353 --> 00:22.966
Met min-height 100vh is de body minstens even hoog als het venster, zodat er ruimte is om in te centreren.

4
00:22.966 --> 00:27.783
Het getal krijgt een grote font-size, en display block zet het op een eigen regel.

5
00:27.783 --> 00:35.093
Tot slot de knop: we nemen het lettertype over, voegen padding toe, halen de rand weg en geven hem afgeronde hoeken.
```

## Center and style it

Two CSS ideas do most of the work in this step.

### Centering with grid

```css
body {
  display: grid;
  place-items: center;
  min-height: 100vh;
}
```

`place-items: center` is shorthand for `align-items` and `justify-items`. Combined with `min-height: 100vh` the counter sits in the middle of the window.

### Buttons do not inherit fonts

Form controls use the browser's own font by default. `font: inherit` makes the button match the rest of the page.

**Try it:** pause the lesson, change `999px` to `4px` and watch the preview.

# 03-behavior

```yaml step
title: Count the clicks
typing: { fromCue: 1, toCue: 5 }
```

```html code
<!doctype html>
<html>
<head>
  <title>Click counter</title>
  <style>
    body {
      font-family: system-ui, sans-serif;
      display: grid;
      place-items: center;
      min-height: 100vh;
      margin: 0;
    }
    .counter { text-align: center; }
    #count {
      display: block;
      font-size: 4rem;
      font-weight: 700;
    }
    button {
      font: inherit;
      padding: 0.6em 1.4em;
      border: 0;
      border-radius: 999px;
      background: #2b54cf;
      color: white;
      cursor: pointer;
    }
  </style>
</head>
<body>
  <main class="counter">
    <p class="label">Clicks</p>
    <output id="count">0</output>
    <button id="add">Click me</button>
  </main>
  <script>
    const output = document.getElementById("count");
    const button = document.getElementById("add");
    let count = 0;

    button.addEventListener("click", () => {
      count = count + 1;
      output.textContent = count;
    });
  </script>
</body>
</html>
```

```vtt subtitles
1
00:00.400 --> 00:06.505
Tijd voor JavaScript. We zetten het script aan het einde van de body, na de elementen die het nodig heeft.

2
00:06.505 --> 00:13.293
getElementById zoekt de output en de knop op met de id's die we in de eerste stap hebben toegevoegd.

3
00:13.293 --> 00:17.278
De teller begint bij nul. We gebruiken let omdat de waarde zal veranderen.

4
00:17.278 --> 00:21.961
addEventListener voert onze arrow function uit telkens wanneer er op de knop wordt geklikt.

5
00:21.961 --> 00:28.198
Daarin verhogen we de teller en schrijven we de nieuwe waarde in de output. Klik maar eens op de knop in de preview.
```

## Count the clicks

The script follows a pattern you will use constantly:

1. **Find** the elements you need
2. **Keep** some state in a variable
3. **React** to an event by updating the state and the page

```js
button.addEventListener("click", () => {
  count = count + 1;
  output.textContent = count;
});
```

We use `textContent` instead of `innerHTML` because we only show text. It is faster and it cannot accidentally inject HTML.

> Why at the end of the body? The browser reads the page from top to bottom. A script placed earlier would run before the button exists.

# 04-polish

```yaml step
title: Add a little feedback
typing: { fromCue: 2, toCue: 4 }
```

```html code
<!doctype html>
<html>
<head>
  <title>Click counter</title>
  <style>
    body {
      font-family: system-ui, sans-serif;
      display: grid;
      place-items: center;
      min-height: 100vh;
      margin: 0;
    }
    .counter { text-align: center; }
    #count {
      display: block;
      font-size: 4rem;
      font-weight: 700;
    }
    #count.pop { animation: pop 0.2s ease-out; }
    @keyframes pop { 50% { transform: scale(1.25); } }
    button {
      font: inherit;
      padding: 0.6em 1.4em;
      border: 0;
      border-radius: 999px;
      background: #2b54cf;
      color: white;
      cursor: pointer;
    }
  </style>
</head>
<body>
  <main class="counter">
    <p class="label">Clicks</p>
    <output id="count">0</output>
    <button id="add">Click me</button>
  </main>
  <script>
    const output = document.getElementById("count");
    const button = document.getElementById("add");
    let count = 0;

    button.addEventListener("click", () => {
      count++;
      output.textContent = count;
      output.classList.remove("pop");
      void output.offsetWidth;
      output.classList.add("pop");
    });
  </script>
</body>
</html>
```

```vtt subtitles
1
00:00.400 --> 00:06.429
De teller werkt, maar hij voelt nog wat vlak aan. Laten we het getal laten opspringen wanneer het verandert.

2
00:06.429 --> 00:12.954
We definiëren een keyframe-animatie die het getal halverwege groter maakt en daarna weer terug verkleint.

3
00:12.954 --> 00:17.997
count plus plus is een kortere manier om count is gelijk aan count plus één te schrijven.

4
00:17.997 --> 00:26.282
Om een animatie opnieuw af te spelen, halen we de class weg, dwingen we de browser om de layout opnieuw te berekenen, en voegen we de class weer toe.

5
00:26.282 --> 00:30.714
Dat is de volledige teller. Pauzeer nu en experimenteer zelf met de code.
```

## Add a little feedback

Small animations tell the user that something happened.

```css
@keyframes pop { 50% { transform: scale(1.25); } }
```

A keyframe only needs the steps that differ from normal. At 0% and 100% the number has its regular size.

### Restarting a CSS animation

Adding a class that is already there does nothing, so the animation would only play once. The trick:

- remove the class
- read `offsetWidth`, which forces the browser to apply the change
- add the class again

**Your turn:** make the counter go down on a second button, or change color when it reaches 10.
