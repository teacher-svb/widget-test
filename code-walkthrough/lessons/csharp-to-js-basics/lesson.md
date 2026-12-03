---
title: "Van C# naar JavaScript: basisconcepten"
languageLabel: JavaScript
mode: javascript
preview: console
lang: nl-NL
tabSize: 4
cps: 15
audio: audio/{step}.{lang}.mp3
starterCode: |
  <!DOCTYPE html>
  <html lang="nl">
  <head>
      <meta charset="UTF-8">
      <title>Mijn eerste script</title>
  </head>
  <body>
      <h1>Hallo JavaScript</h1>
  </body>
  </html>
languages: [nl, en]
defaultLanguage: nl
narration:
  nl: { profile: elevenlabs-syndias-flemish }
  en: { profile: elevenlabs-chris-english }
---

# 01-script-tag

```yaml step
title:
  nl: Een script aan de pagina koppelen
  en: Link a script to the page
chapter: { nl: JS linken, en: Linking JavaScript }
mode: htmlmixed
languageLabel: index.html
preview: null
typing: { fromCue: 2, toCue: 3 }
```

```html code
<!DOCTYPE html>
<html lang="nl">
<head>
    <meta charset="UTF-8">
    <title>Mijn eerste script</title>
    <script type="module" src="js/script.js"></script>
</head>
<body>
    <h1>Hallo JavaScript</h1>
</body>
</html>
```

```vtt subtitles
1
00:00.400 --> 00:07.424
In C# start je programma vanzelf. JavaScript in de browser hoort altijd bij een HTML-pagina.

2
00:07.424 --> 00:10.090
In de head voegen we een script-element toe.

3
00:10.090 --> 00:15.638
Het attribuut src wijst naar het bestand script.js in de map js.

4
00:15.638 --> 00:19.740
Met type="module" wordt het bestand een JavaScript-module.
```

## Een script aan de pagina koppelen

Een C#-programma start vanzelf. JavaScript in de browser hoort altijd bij een HTML-pagina, die het script laadt met een `<script>`-element in de `<head>`:

```html
<script type="module" src="js/script.js"></script>
```

- `src` is het pad naar het JavaScript-bestand
- `type="module"` maakt van het bestand een **module**

Waarom een module?

- Variabelen blijven **lokaal** in hun bestand, zodat twee scripts elkaars namen niet kunnen overschrijven. Zonder modules is elke variabele globaal voor de hele pagina.
- Het script start pas **nadat** de HTML geladen is, dus `defer` heb je niet nodig.
- **Strict mode** staat automatisch aan, dus `"use strict";` is overbodig. Strict mode maakt van stille fouten echte foutmeldingen.

<!-- lang: en -->

```vtt subtitles
1
00:00.400 --> 00:08.007
In C# your program starts by itself. JavaScript in the browser always belongs to an HTML page.

2
00:08.007 --> 00:09.864
In the head we add a script element.

3
00:09.864 --> 00:14.569
The src attribute points to the file script.js in the js folder.

4
00:14.569 --> 00:18.609
With type="module" the file becomes a JavaScript module.
```

## Link a script to the page

A C# program starts by itself. JavaScript in the browser always belongs to an HTML page, which loads it with a `<script>` element in the `<head>`:

```html
<script type="module" src="js/script.js"></script>
```

- `src` is the path to the JavaScript file
- `type="module"` makes the file a **module**

Why a module?

- Variables stay **local** to their file, so two scripts cannot overwrite each other's names. Without modules every variable is global for the whole page.
- The script runs **after** the HTML is loaded, so you do not need `defer`.
- **Strict mode** is on automatically, so you do not need `"use strict";`. Strict mode turns silent mistakes into real errors.

# 02-csharp-class

```yaml step
title:
  nl: Code in een apart bestand in C#
  en: Code in a separate file in C#
chapter: { nl: JS linken, en: Linking JavaScript }
transition: fade
mode: text/x-csharp
languageLabel: C#
preview: null
typing: { fromCue: 1 }
```

```csharp code
public static class Utils
{
    public const string AppName = "Webtech";

    public static string Greet(string name)
    {
        return $"Hallo {name}";
    }
}
```

```vtt subtitles
1
00:00.400 --> 00:04.658
Code die je op meerdere plaatsen nodig hebt, zet je in een apart bestand.

2
00:04.658 --> 00:09.951
In C# maak je daarvoor een klasse. Met public mogen andere bestanden ze gebruiken.
```

## Code in een apart bestand in C#

In C# deel je code tussen bestanden met een klasse. `public` bepaalt wat andere bestanden mogen gebruiken:

- `AppName`, een constante
- `Greet`, een methode die een begroeting maakt

Hierna schrijven we hetzelfde bestand als JavaScript-module.

<!-- lang: en -->

```vtt subtitles
1
00:00.400 --> 00:03.481
Code you need in several places goes into a separate file.

2
00:03.481 --> 00:09.470
In C# you make a class for that. With public, other files are allowed to use it.
```

## Code in a separate file in C#

In C# you share code between files with a class. `public` decides what other files may use:

- `AppName`, a constant
- `Greet`, a method that builds a greeting

Next we write the same file as a JavaScript module.

# 03-export

```yaml step
title: { nl: Exporteren uit een module, en: Export from a module }
chapter: { nl: JS linken, en: Linking JavaScript }
transition: morph
mode: javascript
languageLabel: js/utils.js
preview: null
typing: { fromCue: 2 }
```

```js code
export const APP_NAME = "Webtech";

export function greet(name) {
    return `Hallo ${name}`;
}
```

```vtt subtitles
1
00:00.400 --> 00:02.355
In JavaScript heb je geen klasse nodig.

2
00:02.355 --> 00:07.007
export vervangt public. Alles wat je exporteert, kan een ander bestand importeren.

3
00:07.007 --> 00:11.963
De functie gebruikt een template literal: tekst tussen backticks, met de naam erin.
```

## Exporteren uit een module

```js
export const APP_NAME = "Webtech";
export function greet(name) { ... }
```

- Je hebt geen klasse nodig: een module kan constanten en functies rechtstreeks bevatten
- `export` speelt de rol van `public`: alleen wat je exporteert, kunnen andere bestanden gebruiken
- Er zijn geen types: `name` heeft geen `string`, en de functie heeft geen returntype

De tekst tussen backticks is een **template literal**: `${name}` zet de waarde van `name` in de tekst, zoals `$"Hallo {name}"` in C#.

<!-- lang: en -->

```vtt subtitles
1
00:00.400 --> 00:02.400
In JavaScript you don't need a class.

2
00:02.400 --> 00:06.946
export replaces public. Everything you export, another file can import.

3
00:06.946 --> 00:12.046
The function uses a template literal: text between backticks, with the name inside.
```

## Export from a module

```js
export const APP_NAME = "Webtech";
export function greet(name) { ... }
```

- No class is needed: a module can hold constants and functions directly
- `export` plays the role of `public`: only what you export can be used by other files
- There are no types: `name` has no `string`, and the function has no return type

The text between backticks is a **template literal**: `${name}` puts the value of `name` in the text, like `$"Hallo {name}"` in C#.

# 04-import

```yaml step
title: { nl: Importeren in een andere module, en: Import in another module }
chapter: { nl: JS linken, en: Linking JavaScript }
transition: morph
languageLabel: js/script.js
typing: { fromCue: 1 }
```

```js code
import { APP_NAME, greet } from "./utils.js";

console.log(APP_NAME);
console.log(greet("Ada"));
```

```vtt subtitles
1
00:00.400 --> 00:03.851
In script.js halen we die twee namen binnen met import.

2
00:03.851 --> 00:08.082
Tussen de accolades staat wat we willen gebruiken, en na from het pad naar het bestand.

3
00:08.082 --> 00:14.069
console.log toont een waarde in de console van de browser, zoals Console.WriteLine in C#.
```

## Importeren in een andere module

```js
import { APP_NAME, greet } from "./utils.js";
```

- Tussen `{ }` staan de namen die je nodig hebt, met dezelfde schrijfwijze als bij de export
- Na `from` volgt het pad naar het bestand, inclusief `.js`
- Dit lijkt wat op `using` in C#, maar je importeert losse namen uit één bestand

`console.log()` schrijft naar de console van de browser (F12, tabblad *Console*), zoals `Console.WriteLine()` in C#.

> Modules werken alleen als de pagina via HTTP geladen wordt, bijvoorbeeld met Live Server. Open je het HTML-bestand rechtstreeks vanaf je schijf, dan worden ze geblokkeerd.

<!-- lang: en -->

```vtt subtitles
1
00:00.400 --> 00:03.674
In script.js we bring in those two names with import.

2
00:03.674 --> 00:08.711
Between the curly braces is what we want to use, and after from comes the path to the file.

3
00:08.711 --> 00:14.975
console.log shows a value in the browser console, like Console.WriteLine in C#.
```

## Import in another module

```js
import { APP_NAME, greet } from "./utils.js";
```

- Between `{ }` you list the names you need, spelled exactly as in the export
- After `from` comes the path to the file, including `.js`
- This is a bit like `using` in C#, but you import single names from one file

`console.log()` prints to the browser console (F12, tab *Console*), like `Console.WriteLine()` in C#.

> Modules only work when the page is served over HTTP, for example with Live Server. If you open the HTML file straight from disk, they are blocked.

# 05-csharp-variables

```yaml step
title: { nl: Variabelen in C#, en: Variables in C# }
chapter: { nl: Variabelen, en: Variables }
transition: fade
mode: text/x-csharp
languageLabel: C#
preview: null
typing: { fromCue: 1 }
```

```csharp code
int score;
score = 10;
score = 15;

int highScore = score;
string userName = "Ada";
const double VatRate = 0.21;

Console.WriteLine(highScore);
```

```vtt subtitles
1
00:00.400 --> 00:03.396
Een variabele is een plaats in het geheugen met een naam.

2
00:03.396 --> 00:09.295
In C# declareer je ze met een type. Later ken je een waarde toe, en die kan je opnieuw veranderen.

3
00:09.295 --> 00:12.313
Met const maak je een waarde die nooit verandert.
```

## Variabelen in C#

Een variabele is een plaats in het geheugen met een naam. Uit C# ken je dit al:

- eerst declareren, later toekennen: `int score;` en dan `score = 10;`
- een nieuwe waarde vervangt de oude: `score = 15;`
- een waarde kopiëren: `int highScore = score;`
- `const` voor een waarde die nooit verandert

<!-- lang: en -->

```vtt subtitles
1
00:00.400 --> 00:02.748
A variable is a named place in memory.

2
00:02.748 --> 00:08.680
In C# you declare it with a type. Later you assign a value, and you can change that value again.

3
00:08.680 --> 00:11.982
With const you create a value that never changes.
```

## Variables in C#

A variable is a named place in memory. You already know this from C#:

- declare first, assign later: `int score;` then `score = 10;`
- a new value replaces the old one: `score = 15;`
- copy a value: `int highScore = score;`
- `const` for a value that never changes

# 06-csharp-var

```yaml step
title: { nl: C# het type laten afleiden, en: Let C# infer the type }
chapter: { nl: Variabelen, en: Variables }
transition: morph
typing: { fromCue: 2 }
```

```csharp code
int score;
score = 10;
score = 15;

var highScore = score;
var userName = "Ada";
const double VatRate = 0.21;

Console.WriteLine(highScore);
```

```vtt subtitles
1
00:00.400 --> 00:02.866
C# kan het type ook zelf afleiden.

2
00:02.866 --> 00:07.303
Met var kijkt de compiler naar de waarde rechts en kiest hij zelf het type.

3
00:07.303 --> 00:12.094
highScore is nog altijd een int. Het type staat er niet meer, maar het ligt wel vast.
```

## C# het type laten afleiden

```csharp
var highScore = score;   // nog altijd een int
var userName = "Ada";    // nog altijd een string
```

Met `var` kiest de compiler het type op basis van de waarde rechts. De variabele is nog altijd **statisch getypeerd**.

`int score;` blijft staan: `var` heeft een waarde nodig om naar te kijken. Ook een `const` heeft in C# een expliciet type nodig.

<!-- lang: en -->

```vtt subtitles
1
00:00.400 --> 00:02.776
C# can also infer the type by itself.

2
00:02.776 --> 00:07.572
With var the compiler looks at the value on the right and picks the type itself.

3
00:07.572 --> 00:12.911
highScore is still an int. The type is no longer written, but it is still fixed.
```

## Let C# infer the type

```csharp
var highScore = score;   // still an int
var userName = "Ada";    // still a string
```

With `var` the compiler picks the type from the value on the right. The variable is still **statically typed**.

`int score;` stays: `var` needs a value to look at. A `const` also needs an explicit type in C#.

# 07-js-let-const

```yaml step
title: { nl: let en const in JavaScript, en: let and const in JavaScript }
chapter: { nl: Variabelen, en: Variables }
transition: morph
mode: javascript
languageLabel: JavaScript
preview: console
typing: { fromCue: 2 }
```

```js code
let score;
score = 10;
score = 15;

let highScore = score;
let userName = "Ada";
const VAT_RATE = 0.21;

console.log(highScore);
```

```vtt subtitles
1
00:00.400 --> 00:02.386
Nu dezelfde code in JavaScript.

2
00:02.386 --> 00:05.444
Elk type wordt let, en bij const valt het type weg.

3
00:05.444 --> 00:10.806
Een variabele declareer je maar één keer met let. Daarna gebruik je alleen nog de naam.
```

## let en const in JavaScript

- `int`, `string` en `var` worden allemaal `let`
- `const double VatRate` wordt `const VAT_RATE`: geen type, en vaste waarden schrijf je vaak in `UPPER_SNAKE_CASE`
- `Console.WriteLine` wordt `console.log`

Je declareert een variabele **één keer**. Een tweede `let score;` geeft een `SyntaxError`; na de declaratie gebruik je alleen nog de naam.

> JavaScript heeft ook `var`, de manier om variabelen te declareren van vóór 2015. Het werkt anders dan `let`, en ook anders dan `var` in C#. Gebruik het alleen in oude code.

Open **Live preview** om de uitvoer in de console te zien.

<!-- lang: en -->

```vtt subtitles
1
00:00.400 --> 00:02.671
Now the same code in JavaScript.

2
00:02.671 --> 00:06.492
Every type becomes let, and with const the type disappears.

3
00:06.492 --> 00:10.895
You declare a variable with let only once. After that you just use its name.
```

## let and const in JavaScript

- `int`, `string` and `var` all become `let`
- `const double VatRate` becomes `const VAT_RATE`: no type, and fixed values are often written in `UPPER_SNAKE_CASE`
- `Console.WriteLine` becomes `console.log`

Declare a variable **once**. A second `let score;` is a `SyntaxError`; after the declaration you only use the name.

> JavaScript also has `var`, the way to declare variables before 2015. It behaves differently from `let`, and also from `var` in C#. Only use it in old code.

Open **Live preview** to see the console output.

# 08-const-array

```yaml step
title:
  nl: const legt de variabele vast, niet de inhoud
  en: const fixes the variable, not the content
chapter: { nl: Variabelen, en: Variables }
typing: { fromCue: 2, toCue: 3 }
```

```js code
let score;
score = 10;
score = 15;

let highScore = score;
let userName = "Ada";
const VAT_RATE = 0.21;

console.log(highScore);

const scores = [10, 15];
scores.push(20);   // mag: de array zelf verandert
console.log(scores);

VAT_RATE = 0.06;   // TypeError: de variabele ligt vast
```

```vtt subtitles
1
00:00.400 --> 00:03.664
Let op: const legt de variabele vast, niet de inhoud.

2
00:03.664 --> 00:06.207
Een constante array kan je nog aanvullen met push.

3
00:06.207 --> 00:10.644
Maar de constante zelf een nieuwe waarde geven, lukt niet. Dat geeft een TypeError.

4
00:10.644 --> 00:15.063
Gebruik const als je zeker weet dat de variabele niet verandert.
```

## const legt de variabele vast, niet de inhoud

```js
const scores = [10, 15];
scores.push(20);   // mag
VAT_RATE = 0.06;   // TypeError
```

- De array achter `scores` kan nog veranderen
- `scores` of `VAT_RATE` een **nieuwe** waarde geven, geeft een fout

De live preview toont eerst de array en daarna de fout.

**Tip:** gebruik standaard `const`, en `let` alleen als de waarde moet veranderen. Zo ziet de lezer meteen welke waarden vastliggen.

<!-- lang: en -->

```vtt subtitles
1
00:00.400 --> 00:03.791
Careful: const fixes the variable, not its contents.

2
00:03.791 --> 00:06.299
You can still add to a constant array with push.

3
00:06.299 --> 00:11.071
But giving the constant itself a new value doesn't work. That gives a TypeError.

4
00:11.071 --> 00:14.320
Use const when you are sure the variable won't change.
```

## const fixes the variable, not the content

```js
const scores = [10, 15];
scores.push(20);   // allowed
VAT_RATE = 0.06;   // TypeError
```

- The array behind `scores` can still change
- Giving `scores` or `VAT_RATE` a **new** value is an error

The live preview shows the array first, then the error.

**Tip:** use `const` by default, and `let` only when the value has to change. The reader then sees straight away which values are fixed.

# 09-dynamic-types

```yaml step
title: { nl: Het type hoort bij de waarde, en: Types belong to values }
chapter: { nl: Variabelen, en: Variables }
typing: { fromCue: 2, toCue: 2 }
```

```js code
let score;
score = 10;
score = 15;

let highScore = score;
let userName = "Ada";
const VAT_RATE = 0.21;

console.log(highScore);

const scores = [10, 15];
scores.push(20);   // mag: de array zelf verandert
console.log(scores);

userName = 42;     // mag in JavaScript, een fout in C#
console.log(userName);
```

```vtt subtitles
1
00:00.400 --> 00:02.726
Er is één groot verschil met C#.

2
00:02.726 --> 00:06.936
In JavaScript mag een variabele met tekst daarna een getal bevatten.

3
00:06.936 --> 00:14.718
C# is strongly typed: daar ligt het type vast. In JavaScript hoort het type bij de waarde, niet bij de variabele.
```

## Het type hoort bij de waarde

```js
userName = 42;   // mag in JavaScript
```

In C# compileert dit niet: `userName` is een `string`. C# is **strongly typed**, JavaScript is **dynamisch getypeerd**: een variabele bevat wat je erin stopt.

**Valkuil:** omdat het type kan veranderen, zie je niet altijd wat een variabele bevat. Geef een variabele één soort waarde en hou het daarbij.

<!-- lang: en -->

```vtt subtitles
1
00:00.400 --> 00:02.580
There is one big difference with C#.

2
00:02.580 --> 00:06.434
In JavaScript, a variable that holds text may hold a number afterwards.

3
00:06.434 --> 00:15.038
C# is strongly typed: there the type is fixed. In JavaScript the type belongs to the value, not to the variable.
```

## Types belong to values

```js
userName = 42;   // allowed in JavaScript
```

In C# this does not compile: `userName` is a `string`. C# is **strongly typed**, JavaScript is **dynamically typed**: a variable holds whatever you put in it.

**Pitfall:** because the type can change, you cannot always see what a variable contains. Give a variable one kind of value and keep it that way.

# 10-naming-rules

```yaml step
title: { nl: Regels voor namen, en: Naming rules }
chapter: { nl: Naamgeving, en: Naming }
transition: fade
typing: { fromCue: 1 }
```

```js code
let userName = "Ada";
let test123 = 5;
let $ = 1;
let _ = 2;
console.log($ + _);

// let 1a = 5;       SyntaxError: begint met een cijfer
// let my-name = 5;  SyntaxError: koppelteken
// let let = 5;      SyntaxError: gereserveerd woord

let apple = 1;
let AppLE = 2;       // een andere variabele
console.log(apple, AppLE);
```

```vtt subtitles
1
00:00.400 --> 00:05.082
Een naam mag letters, cijfers, een dollarteken en een underscore bevatten.

2
00:05.082 --> 00:08.633
Een naam mag niet met een cijfer beginnen, en een koppelteken mag niet.

3
00:08.633 --> 00:13.506
Gereserveerde woorden zoals let, class of return kan je niet als naam gebruiken.

4
00:13.506 --> 00:18.612
Hoofdletters tellen mee: apple en [[AppLE|apple met hoofdletters]] zijn twee verschillende variabelen.
```

## Regels voor namen

De regels zijn bijna dezelfde als in C#:

- letters, cijfers, `$` en `_`; `$` en `_` zijn gewone tekens (C# laat `$` niet toe)
- niet beginnen met een cijfer: `1a` mag niet
- geen koppelteken: `my-name` mag niet
- geen gereserveerde woorden zoals `let`, `class`, `return` of `function`
- namen zijn **hoofdlettergevoelig**: `apple` en `AppLE` zijn verschillende variabelen

De ongeldige regels staan in commentaar, anders stopt het hele script met een `SyntaxError`. Haal eens een `//` weg in de editor.

<!-- lang: en -->

```vtt subtitles
1
00:00.400 --> 00:04.514
A name may contain letters, digits, a dollar sign and an underscore.

2
00:04.514 --> 00:08.207
A name may not start with a digit, and a hyphen is not allowed.

3
00:08.207 --> 00:12.541
Reserved words like let, class or return can't be used as a name.

4
00:12.541 --> 00:17.451
Capitals matter: apple and [[AppLE|apple with capitals]] are two different variables.
```

## Naming rules

The rules are almost the same as in C#:

- letters, digits, `$` and `_`; `$` and `_` are ordinary characters (C# does not allow `$`)
- not starting with a digit: `1a` is invalid
- no hyphen: `my-name` is invalid
- no reserved words such as `let`, `class`, `return` or `function`
- names are **case-sensitive**: `apple` and `AppLE` are different variables

The invalid lines are commented out, otherwise the whole script would stop with a `SyntaxError`. Try removing a `//` in the editor.

# 11-bad-names

```yaml step
title: { nl: Namen die niets zeggen, en: Names that say nothing }
chapter: { nl: Naamgeving, en: Naming }
transition: fade
typing: { fromCue: 1 }
```

```js code
let a = 19.99;
let b = 3;
let data = a * b;
console.log(data);
```

```vtt subtitles
1
00:00.400 --> 00:02.719
Deze code werkt, maar wat betekent ze?

2
00:02.719 --> 00:05.974
a, b en data zeggen niets over wat erin zit.
```

## Namen die niets zeggen

```js
let data = a * b;
```

Dit werkt, maar de lezer moet raden wat `a`, `b` en `data` zijn. Code wordt veel vaker gelezen dan geschreven.

Vermijd:

- losse letters zoals `a`, `b`, `c`, tenzij de betekenis duidelijk is
- vage namen zoals `data` of `value`

<!-- lang: en -->

```vtt subtitles
1
00:00.400 --> 00:02.243
This code works, but what does it mean?

2
00:02.243 --> 00:05.290
a, b and data say nothing about what they contain.
```

## Names that say nothing

```js
let data = a * b;
```

This works, but the reader has to guess what `a`, `b` and `data` are. Code is read far more often than it is written.

Avoid:

- single letters such as `a`, `b`, `c`, unless the meaning is obvious
- vague names such as `data` or `value`

# 12-good-names

```yaml step
title:
  nl: Duidelijke namen in lowerCamelCase
  en: Descriptive names in lowerCamelCase
chapter: { nl: Naamgeving, en: Naming }
transition: morph
typing: { fromCue: 1 }
```

```js code
let price = 19.99;
let quantity = 3;
let totalPrice = price * quantity;
console.log(totalPrice);
```

```vtt subtitles
1
00:00.400 --> 00:03.649
Met duidelijke namen leest de code als een zin.

2
00:03.649 --> 00:10.118
Namen van meerdere woorden schrijf je in lowerCamelCase: het eerste woord klein, elk volgend woord met een hoofdletter.

3
00:10.118 --> 00:17.955
In C# gebruik je PascalCase voor methodes en properties. In JavaScript schrijf je bijna alles in lowerCamelCase.
```

## Duidelijke namen in lowerCamelCase

```js
let totalPrice = price * quantity;
```

- **lowerCamelCase**: het eerste woord in kleine letters, elk volgend woord begint met een hoofdletter: `totalPrice`, `shoppingCart`, `myVeryLongName`
- In C# gebruiken methodes en properties PascalCase (`GetTotal`). In JavaScript gebruiken variabelen en functies lowerCamelCase (`getTotal`)
- Vaste waarden: `UPPER_SNAKE_CASE`, zoals `VAT_RATE`
- Wees consequent: noem je iets `user`, noem hetzelfde dan niet ergens anders `visitor`

<!-- lang: en -->

```vtt subtitles
1
00:00.400 --> 00:04.145
With clear names, the code reads like a sentence.

2
00:04.145 --> 00:11.409
Names with several words are written in lowerCamelCase: the first word in lowercase, every next word with a capital.

3
00:11.409 --> 00:18.819
In C# you use PascalCase for methods and properties. In JavaScript you write almost everything in lowerCamelCase.
```

## Descriptive names in lowerCamelCase

```js
let totalPrice = price * quantity;
```

- **lowerCamelCase**: the first word in lowercase, every next word starts with a capital: `totalPrice`, `shoppingCart`, `myVeryLongName`
- In C# methods and properties use PascalCase (`GetTotal`). In JavaScript variables and functions use lowerCamelCase (`getTotal`)
- Fixed values: `UPPER_SNAKE_CASE`, such as `VAT_RATE`
- Be consistent: if you call something `user`, do not call the same thing `visitor` elsewhere

# 13-csharp-types

```yaml step
title: { nl: Types in C#, en: Types in C# }
chapter: { nl: Data types, en: Data types }
transition: fade
mode: text/x-csharp
languageLabel: C#
preview: null
typing: { fromCue: 1 }
```

```csharp code
int lives = 3;
double price = 19.99;
char grade = 'A';
string city = "Antwerpen";
bool lightOn = true;
string degree = null;
string nickname;
```

```vtt subtitles
1
00:00.400 --> 00:06.898
In C# ken je veel types: int en double voor getallen, char voor één teken, string en bool.

2
00:06.898 --> 00:10.019
null betekent: hier zit bewust niets in.
```

## Types in C#

- `int` en `double` (en `float`, `decimal`, ...) voor getallen
- `char` voor één teken, `string` voor tekst
- `bool` voor `true` of `false`
- `null` voor "bewust leeg"

Eens kijken wat JavaScript daarvan overhoudt.

<!-- lang: en -->

```vtt subtitles
1
00:00.400 --> 00:08.687
In C# you know many types: int and double for numbers, char for one character, string and bool.

2
00:08.687 --> 00:12.964
null means: there is deliberately nothing in here.
```

## Types in C#

- `int` and `double` (and `float`, `decimal`, ...) for numbers
- `char` for one character, `string` for text
- `bool` for `true` or `false`
- `null` for "deliberately empty"

Let's see what JavaScript keeps of this.

# 14-js-types

```yaml step
title: { nl: Types in JavaScript, en: Types in JavaScript }
chapter: { nl: Data types, en: Data types }
transition: morph
mode: javascript
languageLabel: JavaScript
preview: console
typing: { fromCue: 2 }
```

```js code
let lives = 3;
let price = 19.99;
let grade = "A";
let city = "Antwerpen";
let lightOn = true;
let degree = null;
let nickname;

console.log(typeof lives, typeof price);   // number number
console.log(nickname);                     // undefined
```

```vtt subtitles
1
00:00.400 --> 00:02.713
JavaScript heeft minder types.

2
00:02.713 --> 00:08.104
Er is één type number voor gehele getallen en kommagetallen, en geen apart type voor één teken.

3
00:08.104 --> 00:13.432
Een variabele zonder waarde is undefined. Dat lijkt op null, maar null zet je zelf, bewust.

4
00:13.432 --> 00:18.343
Objecten en arrays zijn complexe types. Die komen in een later hoofdstuk.
```

## Types in JavaScript

- `int`, `double` → **number**: één type voor alle getallen
- `char`, `string` → **string**: er is geen type voor één teken
- `bool` → **boolean**: `true` of `false`
- `null` → **null**: bewust leeg
- **undefined**: nog geen waarde, bijvoorbeeld een gedeclareerde variabele die nooit een waarde kreeg (in C# compileert het lezen daarvan niet)
- **object** en **array**: complexe types, die komen in een later hoofdstuk

`typeof` toont het type van een waarde.

<!-- lang: en -->

```vtt subtitles
1
00:00.400 --> 00:02.151
JavaScript has fewer types.

2
00:02.151 --> 00:07.066
There is one type number for whole numbers and decimals, and no separate type for one character.

3
00:07.066 --> 00:14.620
A variable without a value is undefined. That looks like null, but null is something you set yourself, on purpose.

4
00:14.620 --> 00:18.932
Objects and arrays are complex types. They come in a later chapter.
```

## Types in JavaScript

- `int`, `double` → **number**: one type for all numbers
- `char`, `string` → **string**: there is no type for one character
- `bool` → **boolean**: `true` or `false`
- `null` → **null**: deliberately empty
- **undefined**: no value yet, for example a declared variable that never got a value (in C# reading it does not compile)
- **object** and **array**: complex types, covered in a later chapter

`typeof` shows the type of a value.

# 15-special-numbers

```yaml step
title: { nl: Infinity en NaN, en: Infinity and NaN }
chapter: { nl: Data types, en: Data types }
typing: { fromCue: 2, toCue: 3 }
```

```js code
let lives = 3;
let price = 19.99;
let grade = "A";
let city = "Antwerpen";
let lightOn = true;
let degree = null;
let nickname;

console.log(typeof lives, typeof price);   // number number
console.log(nickname);                     // undefined

console.log(10 / 0);           // Infinity
console.log(-10 / 0);          // -Infinity
console.log("Ada" / 2);        // NaN
console.log(parseInt("42"));   // 42
console.log(parseInt("abc"));  // NaN
```

```vtt subtitles
1
00:00.400 --> 00:07.218
In C# crasht je programma als je een geheel getal door nul deelt. JavaScript geeft een speciaal getal terug.

2
00:07.218 --> 00:10.466
Delen door nul geeft Infinity of min Infinity.

3
00:10.466 --> 00:17.567
Een berekening die niet lukt, geeft NaN: not a number. Dat zie je vaak bij parseInt met tekst die geen getal is.
```

## Infinity en NaN

JavaScript crasht niet bij een rekenfout. Het type number heeft daarvoor speciale waarden:

- `Infinity` en `-Infinity`: delen door nul. Zie je dit, dan heb je waarschijnlijk per ongeluk door nul gedeeld
- `NaN`, "not a number": een berekening die mislukt, zoals tekst gedeeld door een getal

`parseInt()` zet tekst om naar een geheel getal, en geeft `NaN` als de tekst geen getal is. In C# gooit `int.Parse("abc")` in dat geval een exception.

<!-- lang: en -->

```vtt subtitles
1
00:00.400 --> 00:06.908
In C# your program crashes when you divide a whole number by zero. JavaScript returns a special number instead.

2
00:06.908 --> 00:10.699
Dividing by zero gives Infinity or minus Infinity.

3
00:10.699 --> 00:17.371
A calculation that fails gives NaN: not a number. You often see it with parseInt on text that isn't a number.
```

## Infinity and NaN

JavaScript does not crash on a calculation mistake. Instead, the number type has special values:

- `Infinity` and `-Infinity`: dividing by zero. If you see this, you probably divided by zero by accident
- `NaN`, "not a number": a calculation that fails, such as text divided by a number

`parseInt()` turns text into a whole number, and gives `NaN` when the text is not a number. In C# `int.Parse("abc")` throws an exception instead.

# 16-string-boolean

```yaml step
title: { nl: Strings en booleans, en: Strings and booleans }
chapter: { nl: Data types, en: Data types }
typing: { fromCue: 1, toCue: 3 }
```

```js code
let lives = 3;
let price = 19.99;
let grade = "A";
let city = "Antwerpen";
let lightOn = true;
let degree = null;
let nickname;

console.log(typeof lives, typeof price);   // number number
console.log(nickname);                     // undefined

console.log(10 / 0);           // Infinity
console.log(-10 / 0);          // -Infinity
console.log("Ada" / 2);        // NaN
console.log(parseInt("42"));   // 42
console.log(parseInt("abc"));  // NaN

console.log(`Welkom in ${city}`);
console.log(lives.toString() + lives.toString());   // 33
console.log(price > 10);       // true
```

```vtt subtitles
1
00:00.400 --> 00:03.786
Tussen backticks zet je een waarde rechtstreeks in de tekst.

2
00:03.786 --> 00:06.945
Met toString zet je elke waarde om naar tekst.

3
00:06.945 --> 00:10.299
Een vergelijking geeft een boolean: true of false.
```

## Strings en booleans

- Strings staan tussen dubbele aanhalingstekens, enkele aanhalingstekens of backticks. Dubbele en enkele werken hetzelfde: kies één stijl voor het hele project
- Backticks (template literals) berekenen wat tussen `${ }` staat, zoals `$"..."` in C#
- `toString()` zet elke waarde om naar tekst: `"3" + "3"` is `"33"`
- Een vergelijking zoals `price > 10` geeft een boolean. Vergelijkingen krijgen later een eigen hoofdstuk

<!-- lang: en -->

```vtt subtitles
1
00:00.400 --> 00:03.160
Between backticks you put a value straight into the text.

2
00:03.160 --> 00:05.723
With toString you turn any value into text.

3
00:05.723 --> 00:08.839
A comparison gives a boolean: true or false.
```

## Strings and booleans

- Strings go between double quotes, single quotes or backticks. Double and single quotes work the same: pick one style for the whole project
- Backticks (template literals) evaluate what is between `${ }`, like `$"..."` in C#
- `toString()` turns any value into text: `"3" + "3"` is `"33"`
- A comparison such as `price > 10` gives a boolean. Comparisons get their own chapter later

# 17-csharp-operators

```yaml step
title: { nl: Operatoren in C#, en: Operators in C# }
chapter: { nl: Expressies en operatoren, en: Expressions and operators }
transition: fade
mode: text/x-csharp
languageLabel: C#
preview: null
typing: { fromCue: 1 }
```

```csharp code
int apples = 7;
int kids = 2;

Console.WriteLine(apples + kids);
Console.WriteLine(apples - kids);
Console.WriteLine(apples * kids);
Console.WriteLine(apples / kids);    // 3
Console.WriteLine(apples % kids);    // 1
Console.WriteLine(Math.Pow(2, 3));   // 8
```

```vtt subtitles
1
00:00.400 --> 00:03.831
Een expressie bestaat uit operanden en een operator.

2
00:03.831 --> 00:11.206
Zeven appels voor twee kinderen. In C# geeft zeven gedeeld door twee drie, omdat beide getallen ints zijn.
```

## Operatoren in C#

Een **expressie** combineert **operanden** (waarden) met een **operator**: `apples + kids`.

Twee details uit C# om op te letten:

- `7 / 2` is `3`: als je twee `int`s deelt, vallen de cijfers na de komma weg
- er is geen machtsoperator, je gebruikt `Math.Pow`

<!-- lang: en -->

```vtt subtitles
1
00:00.400 --> 00:04.188
An expression consists of operands and an operator.

2
00:04.188 --> 00:12.367
Seven apples for two kids. In C#, seven divided by two gives three, because both numbers are ints.
```

## Operators in C#

An **expression** combines **operands** (values) with an **operator**: `apples + kids`.

Two C# details to watch:

- `7 / 2` is `3`: when you divide two `int`s, the decimals are thrown away
- there is no power operator, you use `Math.Pow`

# 18-js-operators

```yaml step
title: { nl: Operatoren in JavaScript, en: Operators in JavaScript }
chapter: { nl: Expressies en operatoren, en: Expressions and operators }
transition: morph
mode: javascript
languageLabel: JavaScript
preview: console
typing: { fromCue: 1 }
```

```js code
let apples = 7;
let kids = 2;

console.log(apples + kids);
console.log(apples - kids);
console.log(apples * kids);
console.log(apples / kids);    // 3.5
console.log(apples % kids);    // 1
console.log(2 ** 3);           // 8
```

```vtt subtitles
1
00:00.400 --> 00:03.126
In JavaScript blijven de operatoren bijna hetzelfde.

2
00:03.126 --> 00:09.405
Maar zeven gedeeld door twee geeft hier drie komma vijf. Er is maar één type number, dus er is geen gehele deling.

3
00:09.405 --> 00:13.913
Het procentteken geeft de rest van een deling. Dat heeft niets met percentages te maken.

4
00:13.913 --> 00:17.689
Twee sterretjes is de macht: twee tot de derde is acht.
```

## Operatoren in JavaScript

- `+` `-` `*` `/`: zoals in de wiskunde
- `%` **rest**: `7 % 2` is `1`. Dit heeft niets met percentages te maken
- `**` **macht**: `2 ** 3` is `8`, in plaats van `Math.pow(2, 3)`

**Let op:** `7 / 2` is `3.5` in JavaScript. Er is maar één type number, dus er is geen gehele deling. Gebruik `Math.floor(7 / 2)` als je `3` nodig hebt.

<!-- lang: en -->

```vtt subtitles
1
00:00.400 --> 00:02.869
In JavaScript the operators stay almost the same.

2
00:02.869 --> 00:11.731
But here seven divided by two gives three point five. There is only one type number, so there is no integer division.

3
00:11.731 --> 00:15.714
The percent sign gives the remainder of a division. It has nothing to do with percentages.

4
00:15.714 --> 00:20.217
Two asterisks is the power: two to the third is eight.
```

## Operators in JavaScript

- `+` `-` `*` `/`: as in maths
- `%` **remainder**: `7 % 2` is `1`. It has nothing to do with percentages
- `**` **power**: `2 ** 3` is `8`, instead of `Math.pow(2, 3)`

**Watch out:** `7 / 2` is `3.5` in JavaScript. There is only one number type, so there is no integer division. Use `Math.floor(7 / 2)` if you need `3`.

# 19-precedence-shorthand

```yaml step
title:
  nl: Volgorde van bewerkingen en verkorte notaties
  en: Order of operations and shorthand
chapter: { nl: Expressies en operatoren, en: Expressions and operators }
typing: { fromCue: 1, toCue: 3 }
```

```js code
let apples = 7;
let kids = 2;

console.log(apples + kids);
console.log(apples - kids);
console.log(apples * kids);
console.log(apples / kids);    // 3.5
console.log(apples % kids);    // 1
console.log(2 ** 3);           // 8

console.log(8 + 6 + 10 / 3);     // 17.333...
console.log((8 + 6 + 10) / 3);   // 8

let counter = 0;
counter++;
counter += 5;
counter *= 2;
counter--;
console.log(counter);            // 11
```

```vtt subtitles
1
00:00.400 --> 00:04.192
Eerst haakjes, dan maal, gedeeld door en rest, en pas dan plus en min.

2
00:04.192 --> 00:08.658
Met haakjes bereken je hier het gemiddelde juist, en maak je je bedoeling duidelijk.

3
00:08.658 --> 00:14.698
De verkorte notaties ken je uit C#: ++, --, += en *=.

4
00:14.698 --> 00:19.308
Raad eerst wat counter op het einde is, en kijk dan in de preview.
```

## Volgorde van bewerkingen en verkorte notaties

Volgorde: haakjes, dan `*` `/` `%`, dan `+` `-`. Met haakjes maak je je bedoeling duidelijk:

```js
(8 + 6 + 10) / 3   // het gemiddelde: 8
```

De verkorte notaties zijn dezelfde als in C#:

- `counter++` / `counter--`: plus of min 1
- `counter += 5` is `counter = counter + 5`, en hetzelfde voor `-=`, `*=` en `/=`

Voorspel de waarde van `counter` voor je de preview bekijkt.

<!-- lang: en -->

```vtt subtitles
1
00:00.400 --> 00:05.541
First parentheses, then times, divided by and remainder, and only then plus and minus.

2
00:05.541 --> 00:10.783
With parentheses you calculate the average correctly here, and you make your intention clear.

3
00:10.783 --> 00:17.094
You know the shorthand from C#: ++, --, += and *=.

4
00:17.094 --> 00:21.079
First guess what counter is at the end, then check the preview.
```

## Order of operations and shorthand

Order: parentheses, then `*` `/` `%`, then `+` `-`. Use parentheses to make your intention clear:

```js
(8 + 6 + 10) / 3   // the average: 8
```

The shorthand operators are the same as in C#:

- `counter++` / `counter--`: plus or minus 1
- `counter += 5` is `counter = counter + 5`, and the same for `-=`, `*=` and `/=`

Predict the value of `counter` before you check the preview.

# 20-concatenation

```yaml step
title: { nl: Strings aan elkaar plakken met +, en: Gluing strings with + }
chapter: { nl: Expressies en operatoren, en: Expressions and operators }
transition: fade
typing: { fromCue: 1 }
```

```js code
let firstName = "Ada";
let age = 36;

console.log("Ik ben " + firstName + " en ik ben " + age + " jaar.");
console.log("1" + 2);   // 12
console.log(1 + 2);     // 3
```

```vtt subtitles
1
00:00.400 --> 00:03.595
Het plusteken werkt ook op strings: het plakt ze aan elkaar.

2
00:03.595 --> 00:09.811
Is één van de twee een string, dan is het resultaat altijd een string. De tekst één plus twee wordt twaalf.
```

## Strings aan elkaar plakken met +

`+` op strings plakt ze aan elkaar (**concatenatie**):

```js
"Ik ben " + firstName + " en ik ben " + age + " jaar."
```

**Let op:** is één operand een string, dan is het resultaat een string. `"1" + 2` is `"12"`, niet `3`. Dat gebeurt vaak met waarden uit een formulierveld.

<!-- lang: en -->

```vtt subtitles
1
00:00.400 --> 00:04.604
The plus sign also works on strings: it glues them together.

2
00:04.604 --> 00:10.556
If one of the two is a string, the result is always a string. The text one plus two becomes twelve.
```

## Gluing strings with +

`+` on strings glues them together (**concatenation**):

```js
"Ik ben " + firstName + " en ik ben " + age + " jaar."
```

**Watch out:** if one operand is a string, the result is a string. `"1" + 2` is `"12"`, not `3`. This often happens with values that come from a form field.

# 21-template-literal

```yaml step
title:
  nl: Template literals in plaats van +
  en: Template literals instead of +
chapter: { nl: Expressies en operatoren, en: Expressions and operators }
transition: morph
typing: { fromCue: 1 }
```

```js code
let firstName = "Ada";
let age = 36;

console.log(`Ik ben ${firstName} en ik ben ${age} jaar.`);
console.log("1" + 2);   // 12
console.log(1 + 2);     // 3
```

```vtt subtitles
1
00:00.400 --> 00:03.790
Met een template literal heb je die plustekens niet meer nodig.

2
00:03.790 --> 00:11.013
De variabelen staan tussen dollar-accolade, op de plaats waar ze in de zin komen. Zoals een dollar-string in C#.
```

## Template literals in plaats van +

```js
`Ik ben ${firstName} en ik ben ${age} jaar.`
```

Leesbaarder dan een reeks `+`, en je kan geen spatie vergeten. Het is de JavaScript-versie van `$"Ik ben {firstName} ..."` in C#.

<!-- lang: en -->

```vtt subtitles
1
00:00.400 --> 00:03.535
With a template literal you no longer need those plus signs.

2
00:03.535 --> 00:11.052
The variables go between dollar curly braces, right where they belong in the sentence. Like a dollar string in C#.
```

## Template literals instead of +

```js
`Ik ben ${firstName} en ik ben ${age} jaar.`
```

Easier to read than a chain of `+`, and you cannot forget a space. It is the JavaScript version of `$"Ik ben {firstName} ..."` in C#.

# 22-csharp-comments

```yaml step
title: { nl: Commentaar in C#, en: Comments in C# }
chapter: { nl: Commentaar, en: Comments }
transition: fade
mode: text/x-csharp
languageLabel: C#
preview: null
typing: { fromCue: 1 }
```

```csharp code
// Commentaar op een eigen regel
Console.WriteLine("Hallo");   // commentaar na code

/*
   Commentaar
   over meerdere regels
*/

/* Console.WriteLine("Deze regel staat uit"); */
Console.WriteLine("Deze regel wordt uitgevoerd");
```

```vtt subtitles
1
00:00.400 --> 00:03.720
Commentaar is tekst voor mensen. De computer slaat het over.

2
00:03.720 --> 00:08.854
Twee slashes voor één regel, slash sterretje tot sterretje slash voor meerdere regels.
```

## Commentaar in C#

Commentaar legt uit **wat** code doet en **waarom**. De compiler slaat het over.

- `//` tot het einde van de regel
- `/* ... */` over meerdere regels

<!-- lang: en -->

```vtt subtitles
1
00:00.400 --> 00:03.757
Comments are text for people. The computer skips them.

2
00:03.757 --> 00:08.297
Two slashes for one line, slash asterisk to asterisk slash for several lines.
```

## Comments in C#

Comments explain **what** code does and **why**. The compiler skips them.

- `//` until the end of the line
- `/* ... */` over several lines

# 23-js-comments

```yaml step
title: { nl: Commentaar in JavaScript, en: Comments in JavaScript }
chapter: { nl: Commentaar, en: Comments }
transition: morph
mode: javascript
languageLabel: JavaScript
preview: console
typing: { fromCue: 1 }
```

```js code
// Commentaar op een eigen regel
console.log("Hallo");   // commentaar na code

/*
   Commentaar
   over meerdere regels
*/

/* console.log("Deze regel staat uit"); */
console.log("Deze regel wordt uitgevoerd");
```

```vtt subtitles
1
00:00.400 --> 00:04.534
In JavaScript is commentaar precies hetzelfde. Alleen console.log verandert.

2
00:04.534 --> 00:09.681
Met commentaar schakel je ook snel code uit: de uitgeschakelde regel verschijnt niet in de console.

3
00:09.681 --> 00:14.283
In je editor zet Ctrl+/ commentaar aan of uit op de geselecteerde regels.
```

## Commentaar in JavaScript

Precies hetzelfde als in C#: alleen `Console.WriteLine` is veranderd. Het commentaar is niet verschoven.

- `//` voor één regel, ook na code
- `/* ... */` voor meerdere regels, vaak gebruikt om code tijdelijk **uit te schakelen**

Sneltoetsen in VS Code:

- `Ctrl + /` zet `//` aan of uit op de geselecteerde regels
- `Shift + Alt + A` zet een `/* */`-blok aan of uit

<!-- lang: en -->

```vtt subtitles
1
00:00.400 --> 00:04.789
In JavaScript, comments are exactly the same. Only console.log changes.

2
00:04.789 --> 00:09.589
Comments are also a quick way to switch code off: the disabled line does not appear in the console.

3
00:09.589 --> 00:14.667
In your editor, Ctrl+/ turns comments on or off for the selected lines.
```

## Comments in JavaScript

Exactly the same as in C#: only `Console.WriteLine` changed. The comments did not move.

- `//` for one line, also after code
- `/* ... */` for several lines, often used to **switch code off** temporarily

Shortcuts in VS Code:

- `Ctrl + /` toggles `//` on the selected lines
- `Shift + Alt + A` toggles a `/* */` block

# 24-csharp-strings

```yaml step
title: { nl: Stringmethodes in C#, en: String methods in C# }
chapter: { nl: Strings, en: Strings }
transition: fade
mode: text/x-csharp
languageLabel: C#
preview: null
typing: { fromCue: 1 }
```

```csharp code
string text = "Hallo wereld";

Console.WriteLine(text.Length);                   // 12
Console.WriteLine(text.Substring(6, 6));          // wereld: start, lengte
Console.WriteLine(text.IndexOf("wereld"));        // 6
Console.WriteLine(text.Replace("wereld", "AP"));  // Hallo AP
Console.WriteLine(text.ToUpper());                // HALLO WERELD
Console.WriteLine("  ruimte  ".Trim());           // ruimte
```

```vtt subtitles
1
00:00.400 --> 00:02.679
In C# heeft een string veel methodes.

2
00:02.679 --> 00:06.769
Let vooral op Substring: het tweede getal is de lengte van het stuk.
```

## Stringmethodes in C#

Deze ken je al. Let op `Substring(6, 6)`: in C# is het tweede getal de **lengte**.

<!-- lang: en -->

```vtt subtitles
1
00:00.400 --> 00:02.627
In C# a string has many methods.

2
00:02.627 --> 00:07.584
Pay special attention to Substring: the second number is the length of the piece.
```

## String methods in C#

You already know these. Pay attention to `Substring(6, 6)`: in C# the second number is the **length**.

# 25-js-strings

```yaml step
title: { nl: Stringmethodes in JavaScript, en: String methods in JavaScript }
chapter: { nl: Strings, en: Strings }
transition: morph
mode: javascript
languageLabel: JavaScript
preview: console
typing: { fromCue: 1 }
```

```js code
let text = "Hallo wereld";

console.log(text.length);                   // 12
console.log(text.substring(6, 12));         // wereld: start, einde
console.log(text.indexOf("wereld"));        // 6
console.log(text.replace("wereld", "AP"));  // Hallo AP
console.log(text.toUpperCase());            // HALLO WERELD
console.log("  ruimte  ".trim());           // ruimte
```

```vtt subtitles
1
00:00.400 --> 00:05.826
In JavaScript beginnen de methodes met een kleine letter, en length is een property zonder haakjes.

2
00:05.826 --> 00:13.063
Opgelet: bij substring is het tweede getal de eindpositie, en dat teken zit er zelf niet bij. Daarom twaalf in plaats van zes.

3
00:13.063 --> 00:18.669
ToUpper heet hier toUpperCase. trim haalt spaties, tabs en enters weg aan het begin en het einde.
```

## Stringmethodes in JavaScript

- `Length` → `length` (een property, zonder haakjes)
- `Substring(start, lengte)` → `substring(start, einde)`: het teken op positie `einde` hoort er **niet** bij
- `IndexOf` → `indexOf`: de positie, of `-1` als het stuk niet gevonden wordt
- `Replace` → `replace`
- `ToUpper` / `ToLower` → `toUpperCase` / `toLowerCase`
- `Trim` → `trim`: haalt spaties, tabs en enters weg aan het begin en het einde, niet in het midden

Er is geen apart type voor één teken: `text[0]` is de string `"H"`.

> Vermijd de oude methode `substr()`: die werkt anders en is verouderd.

<!-- lang: en -->

```vtt subtitles
1
00:00.400 --> 00:06.747
In JavaScript the methods start with a lowercase letter, and length is a property without parentheses.

2
00:06.747 --> 00:15.936
Careful: with substring the second number is the end position, and that character itself is not included. That's why twelve instead of six.

3
00:15.936 --> 00:23.192
ToUpper is called toUpperCase here. trim removes spaces, tabs and newlines at the start and the end.
```

## String methods in JavaScript

- `Length` → `length` (a property, no parentheses)
- `Substring(start, length)` → `substring(start, end)`: the character at position `end` is **not** included
- `IndexOf` → `indexOf`: the position, or `-1` if it is not found
- `Replace` → `replace`
- `ToUpper` / `ToLower` → `toUpperCase` / `toLowerCase`
- `Trim` → `trim`: removes spaces, tabs and newlines at the start and the end, not in the middle

There is no separate type for one character: `text[0]` is the string `"H"`.

> Avoid the old `substr()` method: it works differently and is outdated.

# 26-search-replace

```yaml step
title:
  nl: Zoeken, vervangen, herhalen
  en: Searching, replacing, repeating
chapter: { nl: Strings, en: Strings }
typing: { fromCue: 1, toCue: 3 }
```

```js code
let text = "Hallo wereld";

console.log(text.length);                   // 12
console.log(text.substring(6, 12));         // wereld: start, einde
console.log(text.indexOf("wereld"));        // 6
console.log(text.replace("wereld", "AP"));  // Hallo AP
console.log(text.toUpperCase());            // HALLO WERELD
console.log("  ruimte  ".trim());           // ruimte

console.log(text.indexOf("Wereld"));            // -1
console.log("la la la".replace("la", "na"));    // na la la
console.log("la la la".replace(/la/g, "na"));   // na na na
console.log("ha".repeat(3));                    // hahaha
console.log(text.toLowerCase());                // hallo wereld
```

```vtt subtitles
1
00:00.400 --> 00:04.943
indexOf is hoofdlettergevoelig: Wereld met een hoofdletter vindt hij niet, dus min één.

2
00:04.943 --> 00:10.587
replace vervangt alleen het eerste stuk dat hij vindt. Met [[/la/g|slash la slash g]] vervang je ze allemaal.

3
00:10.587 --> 00:15.056
repeat herhaalt een string, en toLowerCase zet alles in kleine letters.
```

## Zoeken, vervangen, herhalen

- `indexOf` is **hoofdlettergevoelig**: `"Wereld"` wordt niet gevonden, dus `-1`
- `replace("la", "na")` vervangt alleen het **eerste** stuk dat overeenkomt
- `replace(/la/g, "na")` vervangt ze allemaal. `/la/g` is een reguliere expressie met de vlag *global*; voorlopig moet je ze alleen kunnen gebruiken
- `repeat(3)` plakt een string 3 keer aan zichzelf
- `toLowerCase()` is het omgekeerde van `toUpperCase()`

<!-- lang: en -->

```vtt subtitles
1
00:00.400 --> 00:06.601
indexOf is case-sensitive: it doesn't find Wereld with a capital, so minus one.

2
00:06.601 --> 00:13.778
replace only replaces the first match it finds. With [[/la/g|slash la slash g]] you replace them all.

3
00:13.778 --> 00:18.506
repeat repeats a string, and toLowerCase turns everything into lowercase.
```

## Searching, replacing, repeating

- `indexOf` is **case-sensitive**: `"Wereld"` is not found, so `-1`
- `replace("la", "na")` only replaces the **first** match
- `replace(/la/g, "na")` replaces every match. `/la/g` is a regular expression with the *global* flag; for now you only need to know how to use it
- `repeat(3)` glues a string to itself 3 times
- `toLowerCase()` is the opposite of `toUpperCase()`

# 27-quotes-escapes

```yaml step
title:
  nl: Aanhalingstekens en speciale tekens
  en: Quotes and special characters
chapter: { nl: Strings, en: Strings }
transition: fade
typing: { fromCue: 1 }
```

```js code
let quote = 'Ze zei: "Hallo"';
let escaped = "Ze zei: \"Hallo\"";
let path = "C:\\temp\\nieuw";
let lines = "regel 1\nregel 2";
let list = `- appels
- peren`;

console.log(quote);
console.log(escaped);
console.log(path);
console.log(lines);
console.log(list);
console.log("naam:\tAda");
```

```vtt subtitles
1
00:00.400 --> 00:03.702
Aanhalingstekens in een string kan je op twee manieren tonen.

2
00:03.702 --> 00:08.490
Ofwel kies je het andere soort aanhalingstekens, ofwel zet je er een backslash voor.

3
00:08.490 --> 00:15.498
Een backslash maakt van het volgende teken een speciaal teken: [[\n|backslash n]] is een nieuwe regel, [[\t|backslash t]] een tab.

4
00:15.498 --> 00:21.992
Wil je een echte backslash, dan schrijf je er twee. Met backticks mag een string ook over meerdere regels gaan.
```

## Aanhalingstekens en speciale tekens

Aanhalingstekens in een string:

- zet de string tussen het **andere** soort aanhalingstekens: `'Ze zei: "Hallo"'`
- of **escape** het aanhalingsteken met een backslash: `"Ze zei: \"Hallo\""`

De backslash begint een speciaal teken:

- `\n` een nieuwe regel
- `\t` een tab
- `\\` één echte backslash, bijvoorbeeld in een Windows-pad

**Valkuil:** `"C:\temp"` bevat een tab, geen backslash en `t`.

Alleen met backticks kan een string over meerdere regels gaan zonder `\n`. Dat is hetzelfde als in C#, op dat laatste punt na (C# gebruikt daarvoor `@"..."` of `"""..."""`).

<!-- lang: en -->

```vtt subtitles
1
00:00.400 --> 00:03.034
You can show quotes inside a string in two ways.

2
00:03.034 --> 00:06.843
Either you pick the other kind of quotes, or you put a backslash in front.

3
00:06.843 --> 00:14.782
A backslash turns the next character into a special character: [[\n|backslash n]] is a new line, [[\t|backslash t]] a tab.

4
00:14.782 --> 00:21.388
If you want a real backslash, you write two. With backticks, a string can also span several lines.
```

## Quotes and special characters

Quotes inside a string:

- wrap the string in the **other** kind of quote: `'Ze zei: "Hallo"'`
- or **escape** the quote with a backslash: `"Ze zei: \"Hallo\""`

The backslash starts a special character:

- `\n` a new line
- `\t` a tab
- `\\` one real backslash, for example in a Windows path

**Pitfall:** `"C:\temp"` contains a tab, not a backslash and a `t`.

Only backticks let a string span several lines without `\n`. This is the same as in C#, except for that last point (C# uses `@"..."` or `"""..."""` for that).
