# Writing picture prompts for stills mode

In stills mode the person makes one picture per shot in an image tool (ChatGPT, Midjourney,
Canva, Gemini, Firefly...) and sends them back. The film's quality now depends on two things you
control: **consistency** (the same people look the same in every shot) and **animatability**
(each picture leaves room for the camera to move and for the captions).

## 1. Lock a style line and a cast sheet first

Write one STYLE line and reuse it word for word at the start of every prompt. Build it from the
reference images the person shows you: name the medium, light, texture and palette, not an
artist. Never ask for "in the style of <living artist or studio>": describe the qualities instead.

Example style lines that match common references:
- Painted storybook: "Warm painterly storybook illustration, gouache and grain texture, soft
  brush edges, golden-hour light, ochre wheat fields, teal sky with soft cream clouds,
  simple faces, gentle long shadows, vertical 9:16."
- Stylised 3D-painted feature-film look: "Stylised painted 3D-animation look, chunky expressive
  characters with big hands and heads, soft subsurface skin, painterly brush textures, bright
  clear sky, warm rim light, cinematic depth of field, vertical 9:16."

Then a CAST sheet: one fixed line per character with age, build, face, hair, beard, clothing
colours and one memorable prop. Paste the character's line into every prompt they appear in.
Example: "BIG GUY: huge gentle man in his 30s, broad shoulders, short black curly hair and full
beard, olive-green tunic with a rope belt, always the one carrying things."

Tips that keep a cast consistent across many pictures:
- Ask the person to make the **character sheet picture first** (all characters side by side,
  front view, plain background) and attach it to every later prompt as a reference image, or
  keep all prompts in one chat thread with that tool.
- Keep clothing colours distinct per character; colour is what viewers track.
- Jesus: describe respectfully and consistently (e.g. "Jesus: kind, warm face, shoulder-length
  dark brown hair and short beard, cream tunic with a dusty-red cloak"). Never comedic at his
  expense; joy, warmth and laughter are welcome.
- Never base a character on a real living person or an existing franchise character.

## 2. One prompt per shot

Template:
```
[STYLE line]
Shot NN — [framing: extreme close-up / close-up / medium / wide / overhead / low angle].
[What is happening, in present tense, one moment only.] [CAST lines of everyone visible.]
[Setting + time of day + light direction.]
Composition: main subject in the upper two-thirds; keep the bottom fifth simple (captions go
there); leave ~10% extra margin on all sides for camera moves. No text, no letters, no logos.
Vertical 9:16, high resolution.
```

Why the composition line matters: captions sit at y≈1500 of 1920, and every camera move zooms
up to ~1.16x, so anything at the very edge gets cropped.

## 3. Parallax (optional, a big quality jump)

For hero shots, ask for two pictures: the background alone ("...empty scene, no people") and the
characters alone "on a plain flat background" (remove the background in Canva / remove.bg /
Photoshop, export PNG with transparency). In the film data use the background as `img` and the
cut-out as `layers: [{img, depth: 1.5}]`, so the people move faster than the scenery.

## 4. Anachronism gags (modern items in Bible times)

Describe generic lookalikes rather than brands: "a black game console with a glowing green
light and white controllers", "a bright orange sports-drink bottle", "a yellow bag of potato
chips". Image tools often refuse or distort logos, and a film posted publicly is safer
without real trademarks. Everyone still gets the joke.

## 5. Checking what comes back

Before animating, put all pictures in a contact sheet (ffmpeg tile, see SKILL.md) and check:
same faces and clothes across shots, nothing important at the edges or under the caption band,
no stray text, hands and feet not mangled. Ask for re-rolls of the worst two or three only.
