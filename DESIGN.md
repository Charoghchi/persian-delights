# Persian Delights — Design

A Minecraft content mod about Iranian food, tea, herbs and craft.
The rule of the project: **if a thing can't be felt, it isn't done.**
Tea must steam, the samovar must whistle, the hookah must gurgle and blow
smoke rings, the kebab must sizzle on the mangal. Every feature gets a
sensory moment first, numbers second.

## 1. Identity

- Mod ID: `persian-delights` · package `com.haku.persian_delights` · class prefix `PD`
- License: MIT · environment: `*` (client + server)
- HakuLib: soft dependency (`suggests` only, never `depends`)
- Cars (Paykan, Pride, Samand) are a **separate mod** and never mixed in here.

## 2. Stack

- Fabric Loom 1.19.7 · Gradle 9.9.3 · JDK 25
- Compile against Minecraft 26.3; jar range `>=26.1 <26.4`
- Fabric API 0.169.0+26.3 (26.3) / 0.161.1+26.2 (26.2) / 0.155.4+26.1.2 (26.1.2)
- One source, three builds: CI matrix over 26.3 / 26.2 / 26.1.2

## 3. Code rules

- No mixin. One documented exception: a client-only mixin for the hookah
  puff animation, behind a config flag, built last; the mod must stay
  complete without it.
- No reflection, no name-based tricks.
- Boring, simple, version-pinned code. If something is not identical across
  all three versions, it does not go in.
- Code, commits and docs in English; conversation with the author in Persian.

## 4. Taste rules (decisions that do not get reopened)

1. Tea and hookah come **before** dishes: 0.2.0a drinks, 0.3.0a food table.
2. The hookah works with **fruit and herb mixes** (pomegranate, rose water,
   mint). No tobacco, no nicotine, no content warnings needed on platforms.
3. Haft-Sin and Nowruz are 0.7.0b, not now.
4. The project will be **published on GitHub** once it is complete: keep the
   history clean (small imperative commits), the README ready for outsiders.
5. The final release of 0.1.0a adds **immersive animations** for eating and
   for hookah puffing. These are the documented reason the single client-side
   mixin exception exists (Camera / HeldItemRenderer); they ship last, behind
   a config flag, and the mod must remain complete without them.
6. Work slowly: one small step per session, build green before the next step.
   Nothing new gets written while the previous step is unverified.

## 5. Milestones

### 0.1.0a — Pantry (done, in this tree)
- 7 grocery items: saffron, barberry, pistachio, pomegranate, date, rose_water, sumac
- Creative tab `persian-delights:main`, saffron icon, title «خوشمزه‌های ایرانی»
- Item models in both formats: `items/*.json` (26.x) + `models/item/*.json` (legacy)
- Lang: `en_us` + `fa_ir`, 16×16 textures, 128×128 icon, README, DESIGN, CI

### 0.2.0a — Tea & hookah
**Samovar** — tall block with a BlockEntity.
- States: water 0..8, heat 0..8, blockstate `stage` = cold/heating/boiling
- Right-click with water → fill; charcoal/charcoal dust/blaze powder → heat;
  boiling + empty estekan → chai (water and heat both drop by one);
  tea leaves → steam colour and tank water colour change
- Feel: kettle whistle on entering boiling, steam from the tap and tank top,
  tank water colour rendered from the BlockEntity

**Estekan / chai / chai with nabat** — drinkables with DRINK animation,
steam while held, empty estekan returned after drinking, short warmth effect
(stronger for chai with nabat).

**Hookah** — one block, glass visible.
- States: water 0..4, coal 0..3, flavour none/pomegranate/rose/mint
- Right-click with water/coal/flavour/flint-and-steel
- While burning: gurgle every ~2 s, bubbles in the glass (BlockEntity
  renderer), smoke, a smoke ring every few seconds; with the hose in lit
  mode: puff — camera eases in, smoke fills the screen, then a puff blows
  out in front of the player; 3 s cooldown, no buffs; burns out by itself
  and leaves ash at the bottom of the glass

**Doogh** — drinkable, low saturation, puts out fire, fizz particles.

#### 0.2.0a — immersion pass (final release of the milestone)

The *final* 0.2.0a release turns the two signature actions into moments.
This is deliberately a separate pass, done after the logic above is green.

*Eating/drinking (requires the hand/held-item view)*
- Eating a dish and drinking chai both play with the hand raised into view:
  a small lift + tilt of the held item, synchronized with chewing/sipping
  sound; optional crumbs/steam particles at the mouth area
- Chai: estekan raises, tea-level in the glass drops, empty estekan returns
- Requires the single client-side mixin (HeldItemRenderer). Behind a config
  flag: enabled by default in the final release, and the mod still loads
  and plays fine with the flag off.

*Hookah puff*
- Camera eases toward the hookah mouthpiece, smoke fills the screen edge,
  a slow inhale (lowpass-ish sound pitch sweep on the vanilla gurgle layer),
  then the puff blows out in front of the player with a smoke ring
- Requires the single client-side mixin (GameRenderer/Camera) — same flag
- Everything else (gurgle, bubbles, smoke ring particles) stays mixin-free

### 0.3.0a — The table
Koobideh, joojeh kabab, ghormeh sabzi, fesenjan, ash reshteh, tahchin,
dolmeh, sangak, halva.

### 0.4.0a — Mangal
Raw skewer in, cooked skewer out, smoke and sizzle.

### 0.5.0a — The orchard
Saffron crocus, pomegranate tree, pistachio tree, rosa damascena.

### 0.6.0a — The home
Carpet, tile, pottery, sofreh, candle.

### 0.7.0b — Nowruz & Haft-Sin

### 1.0.0 — Polish
Advancements, full fa/en text, Modrinth & CurseForge pages.

## 6. Techniques for "feel" without mixins

1. Animated textures: `.png` + `.png.mcmeta` → steam, glowing coal, boiling, rose water glint
2. BlockEntityRenderer each frame → smoke column, bubbles, smoke ring
3. Custom ParticleType + client-side factory → smoke, saffron pollen, steam, ash, fizz
4. Custom sound_event on .ogg → kettle whistle, gurgle, sizzle, sip; until the
   files exist, use vanilla sounds with pitch
5. Use animations: getUseAnimation / getMaxUseTime (EAT, DRINK) → estekan and
   skewer in hand
6. Fabric HUD layer → soft overlay (warmth near the samovar), optional, off by default

What is impossible without a mixin: the player's hand animation and camera
(HeldItemRenderer / GameRenderer). That is why the single mixin exception is
the hookah puff.
