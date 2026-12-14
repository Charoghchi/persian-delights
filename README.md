# Persian Delights

An Iranian food & craft content mod for Minecraft Java Edition (Fabric).

> Groceries first. Tea, hookah and full dishes come next.

## Current release: 0.1.0a — Pantry

Seven pantry items and one creative tab:

| Item | Persian | ID |
|---|---|---|
| Saffron | زعفران | `persian-delights:saffron` |
| Barberry | زرشک | `persian-delights:barberry` |
| Pistachio | پسته | `persian-delights:pistachio` |
| Pomegranate | انار | `persian-delights:pomegranate` |
| Date | خرما | `persian-delights:date` |
| Rose Water | گلاب | `persian-delights:rose_water` |
| Sumac | سماق | `persian-delights:sumac` |

Creative tab: **Persian Delights** / «خوشمزه‌های ایرانی» (ID `persian-delights:main`, saffron icon).

## Supported versions

| Minecraft | Fabric API | Status |
|---|---|---|
| 26.3 | 0.169.0+26.3 | compile target, CI matrix |
| 26.2 | 0.161.1+26.2 | CI matrix, jar range `>=26.1 <26.4` |
| 26.1.2 | 0.155.4+26.1.2 | CI matrix, jar range `>=26.1 <26.4` |

Requires: Fabric Loader ≥ 0.20.1, Java 25. Works on dedicated servers (`environment: "*"`).

## Build

```bash
gradle build            # or: ./gradlew build
```

The output jar lands in `build/libs/`. HakuLib is a **soft** dependency: nothing
here needs it, and the build stays green with or without `libs/hakulib.jar`.

## Roadmap

| Version | Theme |
|---|---|
| 0.1.0a | Pantry — 7 grocery items, creative tab ✅ |
| 0.2.0a | Tea & hookah — samovar, estekan, chai, chai with rock candy, hookah, doogh |
| 0.3.0a | The table — koobideh, joojeh kabab, ghormeh sabzi, fesenjan, ash reshteh, tahchin, dolmeh, sangak, halva |
| 0.4.0a | Mangal — skewers in, grilled out, smoke and sizzle |
| 0.5.0a | The orchard — saffron crocus, pomegranate tree, pistachio tree, rosa damascena |
| 0.6.0a | The home — carpet, tile, pottery, sofreh, candle |
| 0.7.0b | Nowruz & Haft-Sin |
| 1.0.0 | Polish, advancements, full fa/en text, Modrinth & CurseForge pages |

## License

MIT — see [LICENSE](LICENSE).
