---
title: "Van C# naar C++: opfrissing"
languageLabel: C++
mode: text/x-c++src
preview: null
lang: nl-NL
tabSize: 4
cps: 15
audio: audio/{step}.{lang}.mp3
languages: [nl]
defaultLanguage: nl
narration:
  nl:
    profile: elevenlabs-syndias-flemish
    lexicon:
      C++: C plus plus
      C++-versie: C plus plus versie
      cpp-bestand: C P P bestand
      nullptr: null pointer
      unique_ptr: unique pointer
      make_unique: make unique
      std::move: standaard move
      std::vector: standaard vector
      std::erase: standaard erase
      push_back: push back
      dynamic_cast: dynamic cast
      static_cast: static cast
      add_library: add library
      constexpr: const expr
      raylib: ray lib
      raylib-programma: ray lib programma
      CMake: C make
      Catch2: catch twee
      MSTest: M S test
      REQUIRE: require
      CHECK: check
      World.h: world punt H
      ReferenceEquals: reference equals
      SensorComponent: sensor component
      PausedState: paused state
      IdleState: idle state
      GetFrameTime: get frame time
      PUBLIC: public
---

# 01-csharp-class

```yaml step
title: { nl: Een klasse in C# }
chapter: { nl: Header en source }
transition: fade
mode: text/x-csharp
languageLabel: GripperComponent.cs
typing: { fromCue: 1 }
```

```csharp code
public class GripperComponent : Component
{
    private float opening = 1.0f;
    private World world;
    private Crate held;

    public override void Update(float dt)
    {
        if (held == null)
        {
            held = world.FindCrateNear(PickPoint);
        }
    }

    public bool IsClosed()
    {
        return opening == 0.0f;
    }
}
```

```vtt subtitles
1
00:00.400 --> 00:05.841
In C# staat een klasse in één bestand: de velden en de methodes, met hun code erbij.

2
00:05.841 --> 00:11.122
De compiler leest het hele project in één keer. Elk bestand kent dus alle andere types.
```

## Een klasse in C#

We vertrekken van wat je kent: een component uit de robotcel-demo, geschreven in C#.

- één bestand per klasse
- velden, methodes en hun code staan samen
- de compiler compileert het hele project in één keer en kent dus alle types

In C++ ziet dat er anders uit.

# 02-header

```yaml step
title: { nl: De declaratie in de header }
chapter: { nl: Header en source }
transition: morph
mode: text/x-c++src
languageLabel: GripperComponent.h
typing: { fromCue: 2 }
```

```cpp code
#include "Component.h"
#include "Crate.h"
#include "World.h"

class GripperComponent : public Component {
public:
    GripperComponent(float strokeTime, World& world);
    void Update(float dt) override;
    bool IsClosed() const;

private:
    float strokeTime;
    float opening = 1.0f;
    World& world;
    Crate* held = nullptr;
};
```

```vtt subtitles
1
00:00.400 --> 00:06.032
C++ compileert elk cpp-bestand apart. Daarom splits je een klasse in twee bestanden.

2
00:06.032 --> 00:12.077
De header, met de extensie [[.h|punt h]], zegt wat de klasse is: enkel de declaraties, zonder code.

3
00:12.077 --> 00:17.783
public en private zijn blokken met een dubbele punt, en de klasse eindigt met een puntkomma.

4
00:17.783 --> 00:21.912
Met include plak je een andere header letterlijk in dit bestand.
```

## De declaratie in de header

C++ compileert elk `.cpp`-bestand **apart**, en kent enkel wat via `#include` letterlijk ingeplakt werd. Daarna koppelt de **linker** alles aan elkaar. Daarom splits je elke klasse in 2 bestanden:

- **`.h`**: wat een klasse **is**. De declaratie, het publieke contract.
- **`.cpp`**: wat een klasse **doet**. De implementatie van de methodes.

Let op de vorm:

- `class GripperComponent : public Component`: overerven met `public` ervoor
- `public:` en `private:` zijn **blokken**, niet per methode
- een `;` na de laatste `}`

`World&`, `Crate*`, `const` en de constructor komen verderop in de les.

# 03-pragma-once

```yaml step
title: { nl: "#pragma once" }
chapter: { nl: Header en source }
languageLabel: GripperComponent.h
typing: { fromCue: 2, toCue: 2 }
```

```cpp code
#pragma once
#include "Component.h"
#include "Crate.h"
#include "World.h"

class GripperComponent : public Component {
public:
    GripperComponent(float strokeTime, World& world);
    void Update(float dt) override;
    bool IsClosed() const;

private:
    float strokeTime;
    float opening = 1.0f;
    World& world;
    Crate* held = nullptr;
};
```

```vtt subtitles
1
00:00.400 --> 00:06.094
Een header kan via twee wegen in hetzelfde cpp-bestand terechtkomen. Dan krijg je redefinition of class.

2
00:06.094 --> 00:09.863
[[#pragma once|pragma once]] bovenaan zorgt dat de header maar één keer ingelezen wordt.
```

## #pragma once

Een `.cpp` include `GripperComponent.h` en ook een andere header die zelf `Component.h` include. Zonder bescherming staat `Component` dan 2 keer in hetzelfde bestand, en krijg je `redefinition of class`.

`#pragma once` zorgt dat een header maar **één keer** ingelezen wordt per `.cpp`-bestand. Zet het bovenaan elke header.

> Een functiebody in een header, buiten de klasse, geeft `multiple definition` bij het linken zodra 2 `.cpp`-bestanden die header includen. Zet implementaties in de `.cpp`. Uitzonderingen: korte methodes met hun body in de klasse zelf, en templates.

# 04-forward-declarations

```yaml step
title: { nl: Forward declarations }
chapter: { nl: Header en source }
languageLabel: GripperComponent.h
typing: { fromCue: 2, toCue: 2 }
```

```cpp code
#pragma once
#include "Component.h"

struct Crate;
class World;

class GripperComponent : public Component {
public:
    GripperComponent(float strokeTime, World& world);
    void Update(float dt) override;
    bool IsClosed() const;

private:
    float strokeTime;
    float opening = 1.0f;
    World& world;
    Crate* held = nullptr;
};
```

```vtt subtitles
1
00:00.400 --> 00:05.298
Voor een referentie of een pointer heeft de compiler enkel de naam van het type nodig.

2
00:05.298 --> 00:10.140
Daarom vervangen we de includes van Crate en World door een forward declaration.

3
00:10.140 --> 00:15.424
Dat compileert sneller, en het doorbreekt cirkels tussen headers die elkaar nodig hebben.
```

## Forward declarations

`class World;` in plaats van `#include "World.h"` heet een **forward declaration**. Ze vertelt de compiler enkel dat er een klasse `World` bestaat.

- Een pointer of referentie naar `World` declareren heeft enkel de **naam** nodig.
- Een methode van `World` oproepen, of een `World` als waarde bewaren, heeft de **inhoud** nodig: `#include "World.h"` in de `.cpp`.

`Component` blijft een include: `GripperComponent` erft ervan over, en daarvoor moet de compiler de hele klasse kennen.

Forward declarations doorbreken ook **cirkels**. Een component kent zijn device (`Device* owner`) en een device kent zijn componenten. Includen ze elkaars header, dan lost `#pragma once` dat niet op: de tweede keer is de header leeg, en je krijgt `'Device' does not name a type`.

# 05-source

```yaml step
title: { nl: De implementatie in de .cpp }
chapter: { nl: Header en source }
transition: morph
languageLabel: GripperComponent.cpp
typing: { fromCue: 1 }
```

```cpp code
#include "GripperComponent.h"
#include "World.h"

void GripperComponent::Update(float dt) {
    if (held == nullptr) {
        held = world.FindCrateNear(PickPoint);
    }
}

bool GripperComponent::IsClosed() const {
    return opening == 0.0f;
}
```

```vtt subtitles
1
00:00.400 --> 00:05.083
Het cpp-bestand zegt wat de klasse doet: hier staat de code van de methodes.

2
00:05.083 --> 00:09.129
Elke methode krijgt de naam van de klasse ervoor, met twee dubbele punten.

3
00:09.129 --> 00:16.027
World.h includen we hier wel: we roepen een methode van World op, en dan moet de compiler de inhoud kennen.

4
00:16.027 --> 00:22.906
Vuistregel: forward declareer in de header wat kan, include in het cpp-bestand wat je gebruikt.
```

## De implementatie in de .cpp

- De `.cpp` include zijn eigen header als eerste.
- Elke methode krijgt de klassenaam ervoor: `GripperComponent::Update`. Vergeet je die, dan definieer je een losse functie `Update`, en blijft de methode zonder code.
- `override` en `virtual` staan enkel in de header, niet meer in de `.cpp`. `const` staat in beide.

Hier roepen we `world.FindCrateNear(...)` op. Daarvoor moet de compiler de inhoud van `World` kennen, dus include de `.cpp` `World.h`.

> **Vuistregel**: forward declareer in de header wat kan, include in de `.cpp` wat je gebruikt.

# 06-csharp-constructor

```yaml step
title: { nl: Een constructor in C# }
chapter: { nl: Constructors en const }
transition: fade
mode: text/x-csharp
languageLabel: GripperComponent.cs
typing: { fromCue: 1 }
```

```csharp code
public GripperComponent(float strokeTime, World world)
{
    this.strokeTime = strokeTime;
    this.world = world;
}
```

```vtt subtitles
1
00:00.400 --> 00:04.501
In C# geef je de velden een waarde in de body van de constructor.
```

## Een constructor in C#

```csharp
this.strokeTime = strokeTime;
this.world = world;
```

De velden krijgen hun waarde **in de body** van de constructor. In C++ kan dat ook, maar niet voor elk veld.

# 07-initializer-list

```yaml step
title: { nl: De initializer list }
chapter: { nl: Constructors en const }
transition: morph
mode: text/x-c++src
languageLabel: GripperComponent.cpp
typing: { fromCue: 2 }
```

```cpp code
GripperComponent::GripperComponent(float strokeTime, World& world)
    : strokeTime(strokeTime), world(world) {
}
```

```vtt subtitles
1
00:00.400 --> 00:03.818
In C++ gebruik je daarvoor een initializer list.

2
00:03.818 --> 00:08.127
Na de dubbele punt krijgt elk veld zijn waarde, nog vóór de body loopt.

3
00:08.127 --> 00:13.461
Voor een referentieveld zoals [[World&|world referentie]] moet het hier: achteraf toewijzen kan niet.
```

## De initializer list

```cpp
GripperComponent::GripperComponent(float strokeTime, World& world)
    : strokeTime(strokeTime), world(world) {
}
```

- Na de `:` krijgt elk veld zijn waarde, **vóór** de body loopt.
- `strokeTime(strokeTime)`: buiten de haakjes het veld, erbinnen de parameter. Dezelfde naam is geen probleem.
- Een referentieveld zoals `World& world` **moet** in de initializer list: een referentie moet bij het aanmaken naar iets wijzen, en achteraf toewijzen kan niet.

> Velden worden geïnitialiseerd in de volgorde waarin ze in de klasse **gedeclareerd** staan, niet in de volgorde van de initializer list. Ze worden vernietigd in omgekeerde volgorde.

# 08-const-method

```yaml step
title: { nl: const methodes en beginwaarden }
chapter: { nl: Constructors en const }
languageLabel: GripperComponent.cpp
typing: { fromCue: 1, toCue: 1 }
```

```cpp code
GripperComponent::GripperComponent(float strokeTime, World& world)
    : strokeTime(strokeTime), world(world) {
}

bool GripperComponent::IsClosed() const {
    return opening == 0.0f;
}
```

```vtt subtitles
1
00:00.400 --> 00:04.557
const achter een methode belooft dat ze het object niet wijzigt.

2
00:04.557 --> 00:10.373
Op een const object, of via een const referentie, roep je enkel const methodes op.

3
00:10.373 --> 00:17.674
Geef velden in de header ook een beginwaarde, zoals nullptr voor een pointer. Zonder krijgt een pointer een willekeurige waarde.
```

## const methodes en beginwaarden

- **`const` methode**: `IsClosed() const` belooft dat de methode het object niet wijzigt. Op een `const` object, of via een `const`-referentie, roep je enkel `const` methodes op. De `const` staat in de header **en** in de `.cpp`.
- **Default member initializer** in de header: `Crate* held = nullptr;` en `float opening = 1.0f;`. Zonder krijgt een pointer een willekeurige waarde, niet `nullptr`.

```cpp
private:
    float opening = 1.0f;
    Crate* held = nullptr;
```

# 09-csharp-reference

```yaml step
title: { nl: Referenties in C# }
chapter: { nl: "Waarde, referentie, pointer" }
transition: fade
mode: text/x-csharp
languageLabel: C#
typing: { fromCue: 1 }
```

```csharp code
World a = new World();
World b = a;                        // tweede referentie

b.crateCount = 5;
Console.WriteLine(a.crateCount);    // 5
```

```vtt subtitles
1
00:00.400 --> 00:03.348
In C# is een klasse een referentietype.

2
00:03.348 --> 00:09.855
[[b = a|b is a]] maakt een tweede referentie naar hetzelfde object. Pas je b aan, dan verandert a mee.
```

## Referenties in C#

In C# beslist het **type** hoe een object doorgegeven wordt:

- een `class` is een referentietype: `World b = a;` maakt een tweede referentie naar **hetzelfde** object
- een `struct` is een waardetype: toewijzen maakt een kopie

Hier is `World` een class, dus `a.crateCount` is ook 5.

# 10-cpp-value

```yaml step
title: { nl: Waardesemantiek in C++ }
chapter: { nl: "Waarde, referentie, pointer" }
transition: morph
mode: text/x-c++src
languageLabel: C++
typing: { fromCue: 2 }
```

```cpp code
World a;
World b = a;                        // volledige kopie

b.crateCount = 5;
std::cout << a.crateCount;          // 0
```

```vtt subtitles
1
00:00.400 --> 00:03.869
In C++ is elk object een waarde, ook een class.

2
00:03.869 --> 00:07.974
[[World b = a|world b is a]] maakt een volledige kopie. a verandert niet mee.

3
00:07.974 --> 00:14.341
Daarom kies je in C++ bij elk veld en elke parameter zelf hoe je een object vasthoudt.
```

## Waardesemantiek in C++

Het grootste verschil met C#: **waardesemantiek**.

- `World a;` maakt meteen een object, zonder `new`.
- `World b = a;` maakt een **volledige kopie**. Elk object is standaard een waarde, ook een `class`.

Daarom kies je in C++ bij **elk veld en elke parameter** zelf hoe je een object vasthoudt. In C# beslist het type (class of struct) dat voor je.

# 11-four-forms

```yaml step
title: { nl: Vier manieren om een object vast te houden }
chapter: { nl: "Waarde, referentie, pointer" }
languageLabel: C++
typing: { fromCue: 1, toCue: 4 }
```

```cpp code
// waarde: het object zit erin, en verdwijnt mee
World world;

// referentie: bestaat zeker, nooit nullptr
World& world;

// pointer: mag nullptr zijn, iemand anders is eigenaar
Crate* held = nullptr;

// unique_ptr: eigenaar, ruimt zelf op
std::unique_ptr<ArmState> state;
```

```vtt subtitles
1
00:00.400 --> 00:03.361
Een waarde: het object zit erin, en verdwijnt mee.

2
00:03.361 --> 00:08.924
Een referentie, met een ampersand: het object bestaat zeker, en het is nooit nullptr.

3
00:08.924 --> 00:13.889
Een pointer, met een sterretje: die mag nullptr zijn, en iemand anders is eigenaar.

4
00:13.889 --> 00:17.861
Een unique_ptr is zelf eigenaar, en ruimt het object op.

5
00:17.861 --> 00:26.503
Vuistregel: verplicht is een referentie, optioneel een pointer, eigenaar een unique_ptr. Schrijf nooit zelf new of delete.
```

## Vier manieren om een object vast te houden

- **Waarde** `World world;`: het object zit erin, en verdwijnt mee
- **Referentie** `World& world`: bestaat zeker, nooit `nullptr`, niet te verzetten
- **Pointer** `Crate* held`: mag `nullptr` zijn, iemand anders is eigenaar
- **`unique_ptr`** `std::unique_ptr<ArmState> state`: **eigenaar**, ruimt zelf op

> **Vuistregel**: verplicht, gebruik een referentie. Optioneel of in een lijst, gebruik een pointer. Eigenaar, gebruik een `unique_ptr`. Schrijf nooit zelf `new` of `delete`.

De demo bevat geen enkele `new`. `Cell` bevat de wereld, de devices en de listeners als waarde. Waar een object van een afgeleid type nodig is (een component, een state), zorgt een `unique_ptr` voor het opruimen.

# 12-csharp-passing

```yaml step
title: { nl: Objecten doorgeven in C# }
chapter: { nl: "Waarde, referentie, pointer" }
transition: fade
mode: text/x-csharp
languageLabel: C#
typing: { fromCue: 1 }
```

```csharp code
listeners.Add(listener);
endStop.Subscribe(controller);
arm.MoveTo(PickPoint);

if (ReferenceEquals(sensor, pickSensor)) { }
listener.OnSensorChanged(this, triggered);
```

```vtt subtitles
1
00:00.400 --> 00:05.318
In C# geef je een object gewoon door met zijn naam. Het is altijd een referentie.
```

## Objecten doorgeven in C#

In C# hoef je niet na te denken over adressen: een object van een class is altijd een referentie.

- `listeners.Add(listener)`: de lijst krijgt een referentie
- `arm.MoveTo(...)`: een methode oproepen met een punt
- `ReferenceEquals(a, b)`: is dit hetzelfde object?
- `this`: het huidige object

# 13-cpp-address-deref

```yaml step
title: { nl: "&, * en -> in C++" }
chapter: { nl: "Waarde, referentie, pointer" }
transition: morph
mode: text/x-c++src
languageLabel: C++
typing: { fromCue: 2 }
```

```cpp code
listeners.push_back(&listener);
endStop->Subscribe(*controller);
arm->MoveTo(PickPoint);

if (&sensor == &pickSensor) { }
listener->OnSensorChanged(*this, triggered);
```

```vtt subtitles
1
00:00.400 --> 00:04.069
In C++ zeg je zelf of je een adres of een object doorgeeft.

2
00:04.069 --> 00:08.776
Een ampersand voor een naam geeft het adres: van object naar pointer.

3
00:08.776 --> 00:14.989
Een sterretje voor een pointer geeft het object erachter. Met de pijl roep je een methode op via een pointer.

4
00:14.989 --> 00:20.294
Twee adressen vergelijken test of het hetzelfde object is, zoals ReferenceEquals in C#.

5
00:20.294 --> 00:26.659
this is in C++ een pointer. Een methode die een referentie vraagt, krijgt [[*this|sterretje this]].
```

## &, * en -> in C++

`&` en `*` betekenen iets anders in een **type** dan in een **expressie**:

- In een type: `World&` is een referentie, `Crate*` is een pointer.
- In een expressie: `&x` is "het adres van x", `*p` is "het object achter p".

Uitgelegd per regel:

- `&listener`: het adres, van object naar pointer
- `*controller`: het object achter de pointer, van pointer naar referentie
- `arm->MoveTo(PickPoint)`: methode oproepen via een pointer, kort voor `(*arm).MoveTo(...)`
- `&sensor == &pickSensor`: hetzelfde object? Vergelijk de adressen, zoals `ReferenceEquals`
- `*this`: het huidige object als referentie. `this` zelf is een pointer.

# 14-csharp-virtual

```yaml step
title: { nl: virtual en override in C# }
chapter: { nl: Overerving en virtual }
transition: fade
mode: text/x-csharp
languageLabel: C#
typing: { fromCue: 1 }
```

```csharp code
public abstract class Component
{
    public virtual void Update(float dt) { }
}

public class SensorComponent : Component
{
    public override void Update(float dt) { }
}
```

```vtt subtitles
1
00:00.400 --> 00:03.152
virtual en override ken je al uit C#.
```

## virtual en override in C#

- `virtual`: een afgeleide klasse mag de methode overschrijven
- `override`: deze methode overschrijft er een uit de basisklasse

C++ gebruikt dezelfde woorden, met een paar verschillen.

# 15-cpp-virtual

```yaml step
title: { nl: virtual en override in C++ }
chapter: { nl: Overerving en virtual }
transition: morph
mode: text/x-c++src
languageLabel: C++
typing: { fromCue: 1 }
```

```cpp code
class Component {
public:
    virtual ~Component() = default;
    virtual void Update(float dt) {}
};

class SensorComponent : public Component {
public:
    void Update(float dt) override;
};
```

```vtt subtitles
1
00:00.400 --> 00:05.081
In C++ heten ze hetzelfde, maar override staat achteraan.

2
00:05.081 --> 00:11.414
Zonder virtual kiest de compiler de methode op basis van het type van de pointer. Dan loopt stil de verkeerde Update.

3
00:11.414 --> 00:17.791
override is in C++ optioneel, maar zet het er altijd bij. Dan controleert de compiler dat je echt iets overschrijft.

4
00:17.791 --> 00:23.129
Een klasse met virtuele methodes krijgt ook een virtuele destructor, met een tilde voor de naam.
```

## virtual en override in C++

- **`virtual`**: de methode is overschrijfbaar. Zonder `virtual` kiest de compiler de methode op basis van het type van de pointer: via een `Component*` loopt dan stil `Component::Update`, zonder fout of waarschuwing.
- **`override`**: achteraan. De compiler controleert dat er effectief een virtuele methode met die signatuur bestaat. In C++ is `override` optioneel, maar zet het er altijd bij. Zonder maakt een kleine afwijking (bv. een vergeten `const`) een nieuwe methode in plaats van een override.
- **Virtuele destructor** `virtual ~Component() = default;`: wordt een `SensorComponent` vernietigd via een `Component*` (wat een `unique_ptr<Component>` doet), dan loopt ook de destructor van `SensorComponent`. Heeft een klasse virtuele methodes, geef ze dan een virtuele destructor.

# 16-csharp-interface

```yaml step
title: { nl: Een interface in C# }
chapter: { nl: Overerving en virtual }
transition: fade
mode: text/x-csharp
languageLabel: C#
typing: { fromCue: 1 }
```

```csharp code
public interface IGripperListener
{
    void OnGripperClosed();
    void OnGripperOpened();
}

public class CellController : ISensorListener, IArmListener, IGripperListener
{
}
```

```vtt subtitles
1
00:00.400 --> 00:05.010
Een interface in C# is een contract: enkel methodes, zonder code.
```

## Een interface in C#

Een interface beschrijft **wat** een klasse kan, zonder code. Een klasse kan meerdere interfaces implementeren. `CellController` luistert zo naar sensoren, de arm en de grijper.

# 17-cpp-interface

```yaml step
title: { nl: Interfaces in C++ }
chapter: { nl: Overerving en virtual }
transition: morph
mode: text/x-c++src
languageLabel: C++
typing: { fromCue: 1 }
```

```cpp code
class IGripperListener {
public:
    virtual ~IGripperListener() = default;
    virtual void OnGripperClosed() = 0;
    virtual void OnGripperOpened() = 0;
};

class CellController : public ISensorListener, public IArmListener,
                       public IGripperListener {
};
```

```vtt subtitles
1
00:00.400 --> 00:05.970
C++ kent geen interface. Een klasse met enkel pure virtual methodes speelt die rol.

2
00:05.970 --> 00:12.052
[[= 0|is nul]] achter een methode maakt ze pure virtual: er is geen code, en een afgeleide klasse moet ze invullen.

3
00:12.052 --> 00:16.166
Meerdere interfaces overerven is veilig: ze hebben geen velden.
```

## Interfaces in C++

C++ kent geen `interface`. Een abstracte klasse met enkel **pure virtual** methodes (`= 0`) speelt die rol.

- Eén `= 0` maakt een klasse abstract: je kan ze niet instantiëren.
- Meerdere interfaces overerven is veilig, want ze hebben geen velden en dus geen diamond-probleem.
- Elke basisklasse krijgt haar eigen `public`.

Een interface mag ook lege bodies `{}` geven in plaats van `= 0`. Dan overschrijft een listener enkel wat hij nodig heeft, vergelijkbaar met default interface methods in C#. Het nadeel: vergeet je een methode te overschrijven, dan zegt de compiler niets.

# 18-csharp-new

```yaml step
title: { nl: new en de garbage collector }
chapter: { nl: Eigenaarschap met unique_ptr }
transition: fade
mode: text/x-csharp
languageLabel: C#
typing: { fromCue: 1 }
```

```csharp code
ArmState state = new PausedState();
ArmState pending = new IdleState();

state = pending;
```

```vtt subtitles
1
00:00.400 --> 00:04.860
In C# maak je objecten met new, en de garbage collector ruimt ze later op.

2
00:04.860 --> 00:08.740
Na de toewijzing wijzen state en pending naar hetzelfde object.
```

## new en de garbage collector

In C# hoef je niet op te ruimen: de garbage collector verwijdert de `PausedState` zodra niemand er nog naar verwijst.

Na `state = pending;` wijzen beide variabelen naar dezelfde `IdleState`.

# 19-cpp-unique-ptr

```yaml step
title: { nl: unique_ptr en std::move }
chapter: { nl: Eigenaarschap met unique_ptr }
transition: morph
mode: text/x-c++src
languageLabel: C++
typing: { fromCue: 1 }
```

```cpp code
std::unique_ptr<ArmState> state = std::make_unique<PausedState>();
std::unique_ptr<ArmState> pending = std::make_unique<IdleState>();

state = std::move(pending);
```

```vtt subtitles
1
00:00.400 --> 00:06.469
In C++ is er geen garbage collector. Een unique_ptr is de enige eigenaar van zijn object.

2
00:06.469 --> 00:08.993
make_unique maakt het object, zonder new.

3
00:08.993 --> 00:12.035
Kopiëren kan niet, enkel verplaatsen met std::move.

4
00:12.035 --> 00:17.939
Daarna is de PausedState vernietigd, is pending leeg, en is state eigenaar van de IdleState.
```

## unique_ptr en std::move

Na de laatste regel is de `PausedState` vernietigd, is `pending` leeg (`nullptr`), en is `state` eigenaar van de `IdleState`.

- Een [`std::unique_ptr`](https://en.cppreference.com/w/cpp/memory/unique_ptr) heeft precies **één eigenaar**. Verdwijnt de `unique_ptr`, dan verdwijnt het object.
- `std::make_unique<T>()` maakt het object. Geen `new`.
- Kopiëren kan niet, enkel **verplaatsen** met `std::move`.
- `.get()` geeft een gewone pointer, zonder eigenaarschap. `.reset()` vernietigt het object meteen.

> `use of deleted function 'std::unique_ptr<...>::unique_ptr(const std::unique_ptr<...>&)'` betekent: je probeert een `unique_ptr` te kopiëren. Meestal staat er een `for (auto c : components)` zonder `&`, of geef je een `unique_ptr` door zonder `std::move`.

# 20-ownership-signatures

```yaml step
title: { nl: Wie wordt eigenaar? }
chapter: { nl: Eigenaarschap met unique_ptr }
transition: fade
languageLabel: C++
typing: { fromCue: 1 }
```

```cpp code
// ik neem het eigenaarschap over
void SetState(std::unique_ptr<ArmState> next);

// ik gebruik dit, het bestaat zeker
void Subscribe(ISensorListener& listener);

// ik gebruik dit misschien, het kan nullptr zijn
void Grip(Crate* crate);
```

```vtt subtitles
1
00:00.400 --> 00:03.145
De parameters van een functie vertellen wie eigenaar wordt.

2
00:03.145 --> 00:07.563
Een unique_ptr als parameter: de functie neemt het eigenaarschap over.

3
00:07.563 --> 00:11.617
Een referentie: de functie gebruikt het object, en het bestaat zeker.

4
00:11.617 --> 00:16.736
Een pointer: de functie gebruikt het misschien, want het kan nullptr zijn.
```

## Wie wordt eigenaar?

De signatuur van een functie vertelt wie eigenaar wordt:

- `std::unique_ptr<T>`: "ik neem het eigenaarschap over". De oproeper geeft het door met `std::move`.
- `T&`: "ik gebruik dit, het bestaat zeker"
- `T*`: "ik gebruik dit misschien, het kan `nullptr` zijn"

```cpp
arm.SetState(std::make_unique<IdleState>());
sensor.Subscribe(controller);
gripper.Grip(nullptr);
```

# 21-csharp-generic

```yaml step
title: { nl: Een generieke methode in C# }
chapter: { nl: Templates en dynamic_cast }
transition: fade
mode: text/x-csharp
languageLabel: C#
typing: { fromCue: 1 }
```

```csharp code
public T GetComponent<T>() where T : Component
{
    foreach (var component in components)
    {
        T match = component as T;
        if (match != null) return match;
    }
    return null;
}

var arm = owner.GetComponent<ArmIkComponent>();
```

```vtt subtitles
1
00:00.400 --> 00:04.695
Een generieke methode in C#: zoek de eerste component van type T.

2
00:04.695 --> 00:08.857
as geeft het object als T, of null als het geen T is.
```

## Een generieke methode in C#

`GetComponent<T>()` zoekt de eerste component van type `T`, zoals in Unity.

`component as T` geeft het object als `T`, of `null` als het geen `T` is.

# 22-cpp-template

```yaml step
title: { nl: Templates en dynamic_cast }
chapter: { nl: Templates en dynamic_cast }
transition: morph
mode: text/x-c++src
languageLabel: C++
typing: { fromCue: 1 }
```

```cpp code
template <typename T>
T* GetComponent() const {
    for (const auto& component : components) {
        T* match = dynamic_cast<T*>(component.get());
        if (match != nullptr) return match;
    }
    return nullptr;
}

ArmIkComponent* arm = owner->GetComponent<ArmIkComponent>();
```

```vtt subtitles
1
00:00.400 --> 00:02.669
In C++ wordt dat een template.

2
00:02.669 --> 00:08.360
De compiler maakt een aparte versie voor elk type T. Daarom staat de hele template in de header.

3
00:08.360 --> 00:14.540
dynamic_cast is de C++-versie van as: een pointer naar het object, of nullptr.

4
00:14.540 --> 00:20.831
[[const auto&|const auto referentie]] overloopt de lijst zonder kopieën. Een unique_ptr kopiëren kan trouwens niet.
```

## Templates en dynamic_cast

- **Template**: de compiler maakt een aparte versie per type `T` waarmee je de functie gebruikt. Daarom staat de definitie in de **header**: de compiler moet de body zien in elke `.cpp` die `GetComponent<ArmIkComponent>` oproept. Een template-body in een `.cpp` geeft `undefined reference` bij het linken.
- **[`dynamic_cast<T*>`](https://en.cppreference.com/w/cpp/language/dynamic_cast)** (nieuw): is dit object een `T`? Ja: een pointer naar dat object. Nee: `nullptr`. De C++-versie van `as` in C#. Werkt enkel op klassen met minstens één virtuele methode.
- **`const auto&`**: elk element als referentie, zonder kopie. `component` is een `unique_ptr`, dus `.get()` geeft de gewone pointer.

> `dynamic_cast` doorloopt de klassenhiërarchie at runtime en is dus trager dan een gewone oproep. Wordt een opzoeking elke frame herhaald over veel componenten, bewaar dan de pointer na de eerste keer, zoals je in Godot `GetNode` in `_Ready` oproept en niet in elke `_Process`.

# 23-csharp-list

```yaml step
title: { nl: List in C# }
chapter: { nl: vector en enum class }
transition: fade
mode: text/x-csharp
languageLabel: C#
typing: { fromCue: 1 }
```

```csharp code
List<ISensorListener> listeners = new List<ISensorListener>();

listeners.Add(listener);
listeners.Remove(listener);

foreach (ISensorListener subscriber in listeners)
{
    subscriber.OnSensorChanged(this, triggered);
}
```

```vtt subtitles
1
00:00.400 --> 00:02.819
Een lijst in C# is een List.
```

## List in C#

Een `List<T>` met `Add`, `Remove` en `foreach`. De lijst bevat referenties naar de listeners.

# 24-cpp-vector

```yaml step
title: { nl: std::vector in C++ }
chapter: { nl: vector en enum class }
transition: morph
mode: text/x-c++src
languageLabel: C++
typing: { fromCue: 1 }
```

```cpp code
std::vector<ISensorListener*> listeners;

listeners.push_back(&listener);
std::erase(listeners, &listener);

for (ISensorListener* subscriber : listeners) {
    subscriber->OnSensorChanged(*this, triggered);
}
```

```vtt subtitles
1
00:00.400 --> 00:06.731
In C++ is dat een std::vector. Hier een vector van pointers: de listeners horen niet bij de sensor.

2
00:06.731 --> 00:11.685
push_back voegt toe, en std::erase verwijdert elk element met die waarde.

3
00:11.685 --> 00:18.608
Let op: push_back kan de vector verplaatsen in het geheugen. Pointers naar elementen van de vector zijn daarna ongeldig.
```

## std::vector in C++

- `List<T>` wordt `std::vector<T>`. Hier `ISensorListener*`: de sensor kent zijn listeners, maar is er geen eigenaar van.
- `Add` wordt `push_back`.
- [`std::erase(v, waarde)`](https://en.cppreference.com/w/cpp/container/vector/erase2) (C++20) verwijdert elk element gelijk aan `waarde`. Met een voorwaarde gebruik je `std::erase_if`.
- `foreach (T x in v)` wordt `for (T x : v)`.

> `push_back` kan een vector herallokeren. Daarna zijn alle pointers en referenties naar elementen van die vector ongeldig. Daarom bewaart `World` de kratten als `std::vector<std::unique_ptr<Crate>>` en niet als `std::vector<Crate>`: de grijper houdt een `Crate*` vast, en die moet blijven kloppen wanneer er een krat bijkomt.

# 25-csharp-enum

```yaml step
title: { nl: enum in C# }
chapter: { nl: vector en enum class }
transition: fade
mode: text/x-csharp
languageLabel: C#
typing: { fromCue: 1 }
```

```csharp code
enum Lamp { Green, Amber, Red }

Lamp lamp = Lamp.Red;
int number = (int)lamp;
```

```vtt subtitles
1
00:00.400 --> 00:04.730
Een enum in C# schrijf je met de naam ervoor: [[Lamp.Red|lamp punt red]].
```

## enum in C#

Een waarde schrijf je met de naam van de enum ervoor: `Lamp.Red`. Met een cast krijg je het getal erachter.

# 26-cpp-enum-class

```yaml step
title: { nl: enum class in C++ }
chapter: { nl: vector en enum class }
transition: morph
mode: text/x-c++src
languageLabel: C++
typing: { fromCue: 1 }
```

```cpp code
enum class Lamp { Green, Amber, Red };

Lamp lamp = Lamp::Red;
int number = static_cast<int>(lamp);
```

```vtt subtitles
1
00:00.400 --> 00:03.116
In C++ gebruik je altijd enum class.

2
00:03.116 --> 00:05.788
Ook daar staat de naam ervoor, met twee dubbele punten.

3
00:05.788 --> 00:12.065
Een enum class zet niet stil om naar int. Wil je het getal, dan zeg je dat expliciet met static_cast.
```

## enum class in C++

`enum class Lamp { Green, Amber, Red };` schrijf je altijd met de naam ervoor: `Lamp::Red`, of in de demo `StackLight::Lamp::Red`.

Een `enum class` zet zijn namen niet in de omringende scope en zet niet stil om naar `int`. Wil je het getal toch, dan schrijf je `static_cast<int>(lamp)`.

Let op de `;` na de `}`, net als bij een klasse.

# 27-csharp-const-struct

```yaml step
title: { nl: const en struct in C# }
chapter: { nl: Constanten en struct }
transition: fade
mode: text/x-csharp
languageLabel: C#
typing: { fromCue: 1 }
```

```csharp code
private const float SpawnInterval = 6.0f;

public struct Crate
{
    public Rectangle bounds;
    public bool onBelt;
    public bool gripped;
}
```

```vtt subtitles
1
00:00.400 --> 00:05.376
In C# is een const een veld van een klasse, en een struct een waardetype.
```

## const en struct in C#

- `const` hoort in C# altijd bij een klasse.
- Een `struct` is een **waardetype**, een `class` een **referentietype**.

# 28-cpp-constexpr-struct

```yaml step
title: { nl: "constexpr, anonieme namespace en struct" }
chapter: { nl: Constanten en struct }
transition: morph
mode: text/x-c++src
languageLabel: C++
typing: { fromCue: 1 }
```

```cpp code
namespace {
    constexpr float SpawnInterval = 6.0f;
}

struct Crate {
    Rectangle bounds;
    bool onBelt = true;
    bool gripped = false;
};
```

```vtt subtitles
1
00:00.400 --> 00:03.763
constexpr is een constante die gekend is bij het compileren.

2
00:03.763 --> 00:13.354
Een namespace zonder naam maakt alles erin enkel zichtbaar in dit cpp-bestand. Zo botsen twee hulpfuncties met dezelfde naam niet bij het linken.

3
00:13.354 --> 00:17.770
Een struct is in C++ gewoon een klasse waarin alles standaard public is.

4
00:17.770 --> 00:25.311
In C++ zijn struct en class allebei waardetypes. De demo gebruikt struct voor data zonder gedrag.
```

## constexpr, anonieme namespace en struct

- **`constexpr`**: een constante die gekend is bij het compileren. `Layout.h` bundelt alle posities en snelheden van de cel als `constexpr`.
- **Anonieme namespace**: alles erin is enkel zichtbaar in dit `.cpp`-bestand. Zo botsen 2 hulpfuncties met dezelfde naam in 2 verschillende bestanden niet bij het linken.
- **`struct`**: een klasse waarin alles standaard `public` is. Dat is het enige verschil met `class`.

> In C# is een `struct` een waardetype en een `class` een referentietype. In C++ niet: beide zijn waardetypes, beide kunnen methodes, constructors en overerving hebben. De demo gebruikt `struct` als conventie voor data zonder gedrag.

# 29-main-window

```yaml step
title: { nl: Een venster openen }
chapter: { nl: De raylib game loop }
transition: fade
mode: text/x-c++src
languageLabel: main.cpp
typing: { fromCue: 1 }
```

```cpp code
int main() {
    InitWindow(ScreenWidth, ScreenHeight, "Robotcel (demo)");
    Cell cell;

    while (!WindowShouldClose()) {
    }
    CloseWindow();
}
```

```vtt subtitles
1
00:00.400 --> 00:02.428
Een raylib-programma start in main.

2
00:02.428 --> 00:06.662
Je opent een venster, en dan loopt de game loop tot het venster sluit.

3
00:06.662 --> 00:11.258
Cell cell maakt de hele robotcel, als waarde, zonder new.
```

## Een venster openen

- `InitWindow` opent het venster
- `WindowShouldClose()` wordt `true` als je het venster sluit of op Escape drukt
- `CloseWindow` ruimt op

`Cell cell;` is een waarde: de cel bestaat zolang `main` loopt, en wordt daarna automatisch vernietigd.

# 30-main-loop

```yaml step
title: { nl: Update en draw }
chapter: { nl: De raylib game loop }
languageLabel: main.cpp
typing: { fromCue: 1, toCue: 3 }
```

```cpp code
int main() {
    InitWindow(ScreenWidth, ScreenHeight, "Robotcel (demo)");
    Cell cell;

    while (!WindowShouldClose()) {
        if (IsKeyPressed(KEY_S)) cell.PressStart();
        cell.Update(GetFrameTime());

        BeginDrawing();
        cell.Draw();
        EndDrawing();
    }
    CloseWindow();
}
```

```vtt subtitles
1
00:00.400 --> 00:02.376
Elke frame lees je eerst de input.

2
00:02.376 --> 00:07.609
Dan update je alles. GetFrameTime geeft de seconden sinds de vorige frame, zoals delta in Godot.

3
00:07.609 --> 00:12.756
Daarna teken je alles opnieuw. raylib is immediate mode: er is geen scene tree.

4
00:12.756 --> 00:19.103
De input zit in main, niet in Cell. Zo kan een test op start drukken zonder toetsenbord en zonder venster.
```

## Update en draw

- **`GetFrameTime()`**: seconden sinds de vorige frame. Elke `Update(float dt)` krijgt die door, zoals `_Process(double delta)` in Godot.
- Eerst alles updaten, dan alles tekenen. `Draw() const`: tekenen verandert niets.
- raylib is **immediate mode**: er is geen scene tree. Elke frame teken je alles opnieuw vanuit je eigen data. Daarom heeft elk object een eigen `Draw()`.

De input zit in `main`, niet in `Cell`. `Cell` krijgt enkel `PressStart()`. Zo kan een test een `Cell` aanmaken en "op start drukken" zonder toetsenbord en zonder venster.

# 31-cmake

```yaml step
title: { nl: CMakeLists.txt }
chapter: { nl: CMake en de linker }
transition: fade
mode: text/x-cmake
languageLabel: src/CMakeLists.txt
typing: { fromCue: 1 }
```

```cmake code
add_library(demo_lib
    ArmIkComponent.cpp
    ArmStates.cpp
    Cell.cpp
    CellController.cpp
    GripperComponent.cpp
)
target_link_libraries(demo_lib PUBLIC raylib)

add_executable(demo main.cpp)
target_link_libraries(demo PRIVATE demo_lib)
```

```vtt subtitles
1
00:00.400 --> 00:02.992
CMake beschrijft hoe het project gebouwd wordt.

2
00:02.992 --> 00:08.610
Alles behalve main zit in een library. Het programma en de tests linken allebei met die library.

3
00:08.610 --> 00:13.034
PUBLIC raylib betekent: wie [[demo_lib|demo lib]] linkt, krijgt raylib er automatisch bij.

4
00:13.034 --> 00:20.760
Voeg elk nieuw cpp-bestand toe aan add_library. Anders krijg je undefined reference bij het linken.
```

## CMakeLists.txt

Alles behalve `main.cpp` zit in een library. Het programma **en** de tests linken met die library, zodat elke `.cpp` maar één keer gecompileerd wordt.

- `PUBLIC raylib`: wie `demo_lib` linkt, krijgt raylib er automatisch bij.
- raylib en Catch2 komen binnen via `FetchContent` in de `CMakeLists.txt` in de root. Daarom duurt de eerste build een paar minuten.

> Voeg elk nieuw `.cpp`-bestand toe aan `add_library` in `src/CMakeLists.txt`. Anders krijg je `undefined reference to ...` bij het linken.

# 32-linker-error

```yaml step
title: { nl: undefined reference }
chapter: { nl: CMake en de linker }
transition: fade
mode: text/x-c++src
languageLabel: SensorComponent.cpp
typing: { fromCue: 1 }
```

```cpp code
#include "SensorComponent.h"

void Update(float dt) {
    // sensor uitlezen
}
```

```vtt subtitles
1
00:00.400 --> 00:03.087
Nog een klassieke oorzaak van undefined reference.

2
00:03.087 --> 00:10.638
Hier staat Update zonder de naam van de klasse ervoor. Dat is een losse functie, en de methode van SensorComponent blijft zonder code.
```

## undefined reference

Een fout van de **compiler** en een fout van de **linker** zien er gelijkaardig uit, maar betekenen iets anders:

- `was not declared in this scope`, `does not name a type`: **compiler**. Een ontbrekende `#include` of forward declaration.
- `undefined reference to ...`: **linker**. De declaratie is gevonden, de code niet.

Een `undefined reference` heeft bijna altijd een van deze oorzaken:

1. Het `.cpp`-bestand staat niet in `add_library`.
2. In de `.cpp` staat `void Update(float dt)` in plaats van `void SensorComponent::Update(float dt)`. Dat definieert een losse functie, en de methode blijft leeg.
3. Een methode staat gedeclareerd in de `.h`, maar is nooit geïmplementeerd.
4. Een template-body staat in een `.cpp`.

# 33-linker-fix

```yaml step
title: { nl: De methode van de klasse }
chapter: { nl: CMake en de linker }
languageLabel: SensorComponent.cpp
typing: { fromCue: 1, toCue: 1 }
```

```cpp code
#include "SensorComponent.h"

void SensorComponent::Update(float dt) {
    // sensor uitlezen
}
```

```vtt subtitles
1
00:00.400 --> 00:04.179
Met [[SensorComponent::|sensor component en twee dubbele punten]] ervoor is het de methode.

2
00:04.179 --> 00:08.681
Kort samengevat: de compiler mist een declaratie, de linker mist de code.
```

## De methode van de klasse

`void SensorComponent::Update(float dt)` is de methode `Update` van `SensorComponent`. Nu vindt de linker de code van de methode die in de header gedeclareerd staat.

> **Compilerfout**: een `#include` of declaratie ontbreekt. **Linkerfout**: de declaratie is gevonden, de code niet.

# 34-csharp-mstest

```yaml step
title: { nl: Een test in MSTest }
chapter: { nl: Tests met Catch2 }
transition: fade
mode: text/x-csharp
languageLabel: CellTests.cs
typing: { fromCue: 1 }
```

```csharp code
[TestMethod]
public void CelStartGepauzeerd()
{
    Cell cell = new Cell();

    Assert.AreEqual(StepId.Paused, cell.GetStep());
    Assert.AreEqual("Gepauzeerd", cell.GetStatusText());
    Assert.AreEqual(0, cell.GetCycleCount());
}
```

```vtt subtitles
1
00:00.400 --> 00:04.215
Een test met MSTest, zoals je die kent uit C#.
```

## Een test in MSTest

`[TestMethod]` markeert een test, `Assert.AreEqual(verwacht, werkelijk)` controleert een waarde.

# 35-cpp-catch2

```yaml step
title: { nl: Een test in Catch2 }
chapter: { nl: Tests met Catch2 }
transition: morph
mode: text/x-c++src
languageLabel: CellTests.cpp
typing: { fromCue: 1 }
```

```cpp code
TEST_CASE("De cel start gepauzeerd", "[cel]") {
    Cell cell;

    REQUIRE(cell.GetStep() == StepId::Paused);
    REQUIRE(cell.GetStatusText() == "Gepauzeerd");
    REQUIRE(cell.GetCycleCount() == 0);
}
```

```vtt subtitles
1
00:00.400 --> 00:02.867
In C++ gebruiken we Catch2.

2
00:02.867 --> 00:06.994
[[TEST_CASE|test case]] krijgt een beschrijving, en tags tussen vierkante haken.

3
00:06.994 --> 00:12.119
REQUIRE stopt de test bij de eerste fout, zoals Assert. CHECK gaat verder en meldt alle fouten.

4
00:12.119 --> 00:17.499
De tests gebruiken enkel publieke methodes. Ze beschrijven wat de cel doet, niet hoe.
```

## Een test in Catch2

De tests gebruiken [Catch2 v3](https://github.com/catchorg/Catch2), zoals in het vak C++ Programming.

- `TEST_CASE("beschrijving", "[tag]")`: de naam is gewone tekst, tags staan tussen `[]`.
- `REQUIRE(...)` stopt de test bij de eerste fout, zoals `Assert` in MSTest. `CHECK(...)` gaat verder en rapporteert alle fouten.
- Je schrijft gewoon de vergelijking: `REQUIRE(a == b)`. Catch2 toont bij een fout beide waarden.

Net als in blok 1 en 2 gebruiken de tests enkel de publieke methodes van `Cell`. Ze beschrijven **wat** de cel doet, niet **hoe**, en blijven groen vóór, tijdens en na de refactor.
