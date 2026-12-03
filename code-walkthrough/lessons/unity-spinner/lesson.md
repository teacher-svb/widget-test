---
title: "Unity: a spinning object"
languageLabel: C#
mode: text/x-csharp
preview: null
lang: nl-NL
tabSize: 4
cps: 15
audio: audio/{step}.mp3
---

# 01-component

```yaml step
title: An empty component
typing: { fromCue: 1, toCue: 3 }
```

```csharp code
using UnityEngine;

public class Spinner : MonoBehaviour
{
    void Update()
    {
    }
}
```

```vtt subtitles
1
00:00.400 --> 00:05.995
Elk script dat je in Unity aan een GameObject koppelt, is een klasse die erft van MonoBehaviour.

2
00:05.995 --> 00:11.492
De klassenaam moet overeenkomen met de bestandsnaam, dus dit bestand heet Spinner punt cs.

3
00:11.492 --> 00:16.303
Unity roept Update één keer per frame aan. Daar komt onze rotatie.
```

## An empty component

A component is a C# class that derives from `MonoBehaviour`. Unity finds the special methods by name and calls them for you:

- `Awake` and `Start` once, when the object is created
- `Update` every frame
- `FixedUpdate` every physics step

> The class name must match the file name exactly, including capitals. Otherwise Unity cannot add the script to a GameObject.

# 02-rotate

```yaml step
title: Rotate every frame
typing: { fromCue: 1, toCue: 2 }
```

```csharp code
using UnityEngine;

public class Spinner : MonoBehaviour
{
    public float speed = 90f;

    void Update()
    {
        transform.Rotate(0f, speed, 0f);
    }
}
```

```vtt subtitles
1
00:00.400 --> 00:07.120
We voegen een public float toe met de naam speed. Public velden verschijnen in de Inspector, zodat designers ze kunnen aanpassen.

2
00:07.120 --> 00:11.714
In Update roepen we transform punt Rotate aan, zodat het object om zijn Y-as draait.

3
00:11.714 --> 00:18.008
Druk in Unity op play en het draait. Maar er is een probleem: op een snellere computer draait het sneller.
```

## Rotate every frame

`transform.Rotate(x, y, z)` adds a rotation in degrees to the object's current rotation.

This version has a bug that is easy to miss: it rotates `speed` degrees **per frame**.

With `speed = 90` the object turns 2700 degrees per second at 30 fps, and 12960 degrees per second at 144 fps. The game feels different on every machine.

# 03-deltatime

```yaml step
title: Frame rate independent
typing: { fromCue: 1, toCue: 4 }
```

```csharp code
using UnityEngine;

public class Spinner : MonoBehaviour
{
    [SerializeField] private Vector3 axis = Vector3.up;
    [SerializeField] private float degreesPerSecond = 90f;

    void Update()
    {
        transform.Rotate(axis, degreesPerSecond * Time.deltaTime);
    }
}
```

```vtt subtitles
1
00:00.400 --> 00:06.342
We lossen het op door te vermenigvuldigen met Time punt deltaTime, het aantal seconden sinds het vorige frame.

2
00:06.342 --> 00:12.050
Nu betekent de waarde echt graden per seconde, dus we geven hem een nieuwe naam die dat duidelijk maakt.

3
00:12.050 --> 00:18.499
SerializeField met private houdt het veld zichtbaar in de Inspector, zonder het bloot te stellen aan andere scripts.

4
00:18.499 --> 00:23.451
En met een axis-veld kun je het object in elke gewenste richting laten draaien.
```

## Frame rate independent

Multiplying by `Time.deltaTime` turns "per frame" into "per second":

```csharp
transform.Rotate(axis, degreesPerSecond * Time.deltaTime);
```

At 30 fps `deltaTime` is about 0.033, at 144 fps about 0.007. The object now turns the same amount every second on every machine.

### Public or SerializeField?

`[SerializeField] private` gives you the Inspector field without letting any other script change the value. Prefer it over `public` unless another script really needs access.
