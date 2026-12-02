# Code-drawn mode: building the film page by hand

Use when the person wants a fully automatic film with no image tool, or a bold graphic look
(flat cartoon, anime). Start from one of the two working examples rather than a blank page:

- `assets/example-flat-cartoon.html`: thick uneven ink lines, flat fills, 8-colour locked
  palette, paper grain and "line boil" (a displacement filter whose seed changes every 2 frames),
  12 fps for a hand-drawn feel.
- `assets/example-anime.html`: thin clean lines, cel shading (hard shadow shapes, not opacity),
  big eyes with gradient irises and two highlights, gradient skies, god rays, embers, focus
  lines, impact frames, rim light, silhouettes; smooth 24 fps.

Both expose the same contract the renderer needs: `window.renderAt(t)`, `window.DURATION`,
`window.exportWav()`, a `<svg id="stage">` 1080x1920 and the `#ui` / `#count` play overlay.
Copy one, delete its `shots` array contents, keep the engine (helpers, DEFS, renderAt,
captionSVG, buildAudio, player) and write new character functions and shots.

## How a shot is written
```js
{ d: 3.5, caps: ['His name:', 'Goliath.'], sfx: 'stomp',
  cam: u => ({ s: lerp(1, 1.08, ease(u)), cx: 540, cy: 960, shake: 0, rot: 0 }),
  draw: (t, u, f) => background + g('translate(500,1790) scale(1.0)', character({...})) }
```
`t` = seconds into the shot, `u` = 0..1 progress, `f` = 12 fps frame index (use it for anything
that should "re-roll" like speed lines or shake, so it flickers like drawn animation).

## Lessons learned (the things that went wrong the first time)
- Draw characters as functions with mood/pose parameters (`mouth`, `eyes`, `walk`, `armL`...),
  feet at (0,0), so one design is reused across every shot. Mirror with `scale(-1,1)`.
- Captions: measure with `getComputedTextLength()` after rendering and shrink to ≤ 880 px wide,
  or long lines run off the edge. Keep 2 to 4 words per chunk, lower third (y≈1470 to 1500).
- A light object on a light sky disappears: give key props (the stone!) a dark outline,
  larger size and speed lines.
- Falls and impacts read better with an ease-in (`easeIn`) then a shake that decays, dust that
  expands, and a shockwave ring. An "impact frame" (posterised black/white filter for 2 to 3
  frames) then a white flash is the anime trick.
- Comedy timing: hold a reaction for half a second longer than feels natural; a sweat drop or
  a sound effect (boing, pop, pause jingle) sells it.
- Don't depict violence beyond the scripture's minimum for a church audience (no gore,
  no beheading).
- Check frames before the full render with `render.js --stills` and tile them into a contact
  sheet. A full HD render of 60 s takes about 8 to 10 minutes.
