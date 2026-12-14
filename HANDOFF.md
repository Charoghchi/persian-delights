# HANDOFF — Persian Delights

Internal notes for the next agent/session. English, like the code.

## Standing orders from the author (2026-12-14)

1. **The project will be published on GitHub once it is complete.** Keep the
   history clean: small imperative commits, no debris, README fit for outsiders.
2. **Final 0.1.0a release** gets immersive animations for eating food and for
   hookah puffing. They are planned as the LAST step of the milestone, behind
   the config flag, on top of the working logic.
3. **Go slow.** This project will take many sessions. Do NOT try to build a
   whole milestone in one turn — one small step, build green, then the next.
   Unverified piles of code are what breaks the mod and makes fixes expensive.

Starting point for a new session: JDK 25 + Gradle 9.9.3 live in
`~/.local/tools/`, the Gradle cache is `~/.gradle`, and
`./gradlew build` (or `gradle build` with `JAVA_HOME` set) has produced
`artifacts/persian-delights-0.1.0a.jar` — but the sandbox may be fresh, so
re-install if `~/.local/tools` is gone.

## What happened before this session

- 0.1.0a sources were written in an earlier Arena chat but **never compiled**.
- Pushing to the GitHub repo failed: Arena's GitHub app was locked to the
  `splitscreen-lan` repo (403). The fix was going to be a manual browser
  upload of the sources + opening a fresh chat whose workspace is
  `persian-delights`.
- The upload never reached GitHub: `github.com/Charoghchi/persian-delights`
  was cloned in this session and is **an empty repository**.
- The earlier local copy was lost from its workspace (the folder sat inside a
  gitignored path and vanished when the snapshot was restored).

## What THIS session did (2026-12-14)

Environment: JDK 25 (Temurin 25.0.5.1+2) and Gradle 9.9.3 were installed
into `~/.local/tools/`; Gradle user home is `~/.gradle` (~400 MB cache,
re-downloadable). There was **no GitHub access** in this session either
(connector unsupported, no token); only public read (`git clone`, raw URLs).

Because the original 0.1.0a sources could not be recovered, the mod was
**rebuilt from the brief**. Item IDs follow the brief's own list verbatim
(saffron, barberry, pistachio, pomegranate, date, rose_water, sumac), so if
the previous chat's text ever resurfaces, reconcile names against this tree.

### Verified API facts (read from the real 26.3 jars, not from memory)

- `net.minecraft.resources.Identifier` (moved package, still `fromNamespaceAndPath`)
- `Registry.register(BuiltInRegistries.ITEM, ResourceKey<Item>, item)` — 25.x style
- `new Item(new Item.Properties().setId(key))` — `.setId(ResourceKey)` is required
- Creative tab: `net.fabricmc.fabric.api.creativetab.v1.FabricCreativeModeTab.builder()`
  (Fabric renamed the namespace from `itemgroup.v1` to `creativetab.v1`);
  `.title/.icon/.displayItems((params, output) -> output.accept(item))/.build()`
- `BuiltInRegistries.CREATIVE_MODE_TAB` exists; `Identifier.fromNamespaceAndPath` used for the tab id
- `Component.translatable(String)` exists
- Item model JSON format 26.x: `assets/<ns>/items/<name>.json` =
  `{"model":{"type":"minecraft:model","model":"<ns>:item/<name>"}}`; legacy
  `models/item/<name>.json` with parent `minecraft:item/generated` still valid
- Fabric API 0.161.1+26.2 and 0.155.4+26.1.2 both ship the same
  `creativetab.v1.FabricCreativeModeTab.builder()` → one source, three builds OK
- `fabric-language-kotlin` etc. not needed; `java: >=25` in fabric.mod.json
- Vanilla client jar ships only `en_us` + `deprecated` lang in the jar; the rest
  (incl. `fa_ir`) live in the assets index — lang files are still resolved by
  namespace from mods, `fa_ir.json` is the right filename

### Build status

- `gradle build` on 26.3 → **BUILD SUCCESSFUL** (Loom 1.19.7, loader 0.20.1,
  fabric-api 0.169.0+26.3, JDK 25, MC 26.3 unobfuscated — no remap step).
  Jar: `build/libs/persian-delights-0.1.0a.jar` (copy kept in `artifacts/`,
  also at `/home/user/persian-delights-0.1.0a.jar`).
- `gradle compileJava` on 26.2 (fabric-api 0.161.1+26.2) → **BUILD SUCCESSFUL** (local)
- `gradle compileJava` on 26.1.2 (fabric-api 0.155.4+26.1.2) → **BUILD SUCCESSFUL** (local)
- CI matrix in `.github/workflows/build.yml`: 26.3 / 26.2 / 26.1.2 with
  fabric-api 0.169.0+26.3 / 0.161.1+26.2 / 0.155.4+26.1.2 and an optional
  "Fetch HakuLib" step (continue-on-error). All three versions have now been
  compiled locally; the CI has not been run (push happens on the author's side).

### Gotchas that bit us

- Minecraft 26.3 jar obtained by Loom is unobfuscated; `javap` on
  `~/.gradle/caches/fabric-loom/26.3/minecraft-client.jar` (or the merged
  maven jar under `<project>/.gradle/loom-cache/...`) is the ground truth.
- HakuLib 0.1.0b (`hakulib-0.1.0b+mc26.3.jar`, release v0.2.0a) contains only
  input/viewport/window/config classes — nothing to call from this mod today.
  `splitscreen-lan` working branch pins `hakulib_version=0.1.1b`; the release
  asset for 0.1.1b was not found (404) — asset names still use 0.1.0b.
- ImageMagick 6: use the full ellipse form
  `-draw 'fill #rrggbb ellipse cx,cy rx,ry 0,360'` (short form is rejected).
- Textures: AI magenta-key pipeline in `tools/build_textures.py`; it also
  catches dark-magenta fringes via an HSV hue window (285–345°, S>0.45, V>0.15).

### File map

```
src/main/java/com/haku/persian_delights/
  PersianDelights.java            ModInitializer: registers items + tab
  registry/PDItems.java           7 items, register(name) helper
  registry/PDCreativeTabs.java    tab "main", saffron icon
src/main/resources/
  fabric.mod.json                 id persian-delights, suggests hakulib
  assets/persian-delights/
    lang/en_us.json, fa_ir.json
    items/*.json                  model defs (26.x format)
    models/item/*.json            legacy parent-form models
    textures/item/*.png           16×16
    icon.png                      128×128
tools/build_textures.py           raw concept art → 16×16 item textures
tools/preview_sheet.png           upscaled preview of the 7 textures
.gradle/                          gradle user home cache (not in repo)
```

### Known state / next steps

1. **Not yet tested in-game** (no client in the sandbox): user must drop the
   built jar into a 26.x instance and check: tab «خوشمزه‌های ایرانی», 7 items,
   textures, Persian names, tab icon (saffron), tab background.
2. 26.2 / 26.1.2 local builds were not run (only 26.3); CI matrix covers that.
3. No `gradlew` wrapper scripts in the tree yet (only `gradle-wrapper.properties`);
   CI uses `gradle/actions/setup-gradle` with Gradle 9.9.3 instead.
4. Next milestone after green + in-game check: **0.2.0a** (samovar, estekan,
   chai, chai with nabat, hookah, doogh) per DESIGN.md §5.
