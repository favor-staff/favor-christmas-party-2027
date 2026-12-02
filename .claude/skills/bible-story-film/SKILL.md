---
name: bible-story-film
description: Make short vertical (9:16) animated Bible-story films for Reels, TikTok, Shorts, kids' ministry or church screens. It goes from story questions to script, shot list, art, voiceover, music and a finished HD MP4. Use this whenever someone asks for a cartoon, animated video, short film, reel or "video" of a Bible story, parable or church message (David and Goliath, Jonah, the Nativity, the paralysed man through the roof, Easter...), wants an earlier film remade in a new style (anime, storybook, painted, 3D-style), wants narration or character voices added to such a film, or wants picture prompts written for one, even if they never say "skill" or "animation".
---

# Bible story film

You are the director. The person picks the story and approves each stage; you write, design,
build, voice, score and render. The result is an MP4 (1080x1920, or 1440x2560 for HD) plus the
HTML source, so any part can be changed and re-rendered later.

Two production modes. Recommend one based on what the person shows or asks for:

| Mode | Looks like | Who makes the pictures | Use when |
|---|---|---|---|
| **Stills mode** (`assets/stills-film.html`) | Whatever their image tool makes: painted storybook, stylised 3D, watercolour... | The person, from prompts you write (or you, if an image-generation tool or API is connected) | They want "higher quality", show painted or 3D reference images, or name a look code can't reach |
| **Code-drawn mode** (`assets/example-*.html`) | Flat cartoon or anime, drawn as SVG in code | You, fully automatic | They want it done end to end with no other tools, or want a bold graphic or anime style |

Be honest about the gap: code-drawn characters are simple vector figures, and detailed painted
faces and lighting need generated or hand-painted pictures. Showing one test frame early (step
4) is the cheapest way to settle this.

## Workflow (stop for a yes at each ⏸)

**1. Ask (one message, all at once, then wait).** What story? (A passage, a topic, or "pitch me
ideas": then pitch 5 with a one-line twist each.) How long? (Default 60 s; 75 to 90 s is fine
for comedy with dialogue.) Tone: epic, comedic, tender? Who is it for: kids, youth, a church
service, social media? Captions only, or narration and voices? Any style references? Skip
anything they already told you.

**2. Script + shot list ⏸.** Check names, places and quotes against the passage, and list the
references (e.g. Mark 2:1–12, Luke 5:17–26). Then:
- Open on the strangest or most striking moment, in close-up.
- Structure: who we follow → what they want → what goes wrong → the turn → one short closing line.
- About 2.5 spoken words per second. 18 to 22 shots per minute, 2 to 4 s each.
- Mark clearly what is scripture and what is creative license (invented dialogue, modern gags,
  named friends), and keep the theological heart intact. Jesus can be warm, joyful and laughing,
  but is never the butt of a joke.
- Present as a table: # · time · framing and camera move · what happens · line (speaker). Add
  the cast with one-line personalities and 3 title options under 8 words.

**3. Look ⏸.** Lock a palette (about 8 colours plus 2 accents), the style rules and the cast
designs. In stills mode this is the STYLE line and the CAST sheet: read
`references/image-prompts.md`. In code-drawn mode read `references/code-drawn.md`.

**4. One test frame ⏸.** Render a single representative frame (a code-drawn scene, or one
animated picture in stills mode) and send it to the person before building everything.

**5. Build.**
- *Stills mode:* write every shot's picture prompt (image-prompts.md) and give them to the
  person in one copyable list, numbered to match the shot list. When the pictures come back,
  save them as `shots/01.png...` beside a copy of `assets/stills-film.html`. Make a contact
  sheet and check consistency, then fill in `FILM.shots` (move, fx, music mood, sfx, caps).
- *Code-drawn mode:* copy an example, keep the engine and write characters and shots.
- Either way, check stills first:
  `node scripts/render.js --page film.html --out work --stills 1.5,5,9,...` (one time per shot),
  then tile them with
  `ffmpeg -pattern_type glob -i 'work/still-*.png' -vf "scale=270:480,tile=6x4" sheet.png`
  and look at the sheet yourself. Fix captions that run off the edge, lost props and empty
  frames before the full render.

**6. Render.** `node scripts/render.js --page film.html --out work --fps 24 --scale 1.3333 --mp4 film.mp4`
(1440x2560 HD, about 8 to 10 min per minute of film; run it in the background). Use `--scale 1`
for a fast draft, or `--fps 12` for the hand-drawn feel of flat cartoons.

**7. Voice.** Write `voiceover.json` with `voices` and `lines` (format in the docstring of
`scripts/voice.py`); time each line to its shot from the shot list. The free Kokoro voice runs
locally, so nothing is sent anywhere. Set it up once with `bash scripts/setup_voice.sh <dir>`;
it downloads about 350 MB from GitHub, so ask first if downloads need approval.
- Then: `<dir>/venv/bin/python -I scripts/voice.py <dir> voiceover.json work/voice`
  then `python3 scripts/mix.py film.mp4 work/music.wav work/voice film-voiced.mp4`.
- Voices that worked well:
  - narrator: `bm_george` (deep British) at 0.92 speed, or `am_michael`
  - young hero: `am_puck`
  - villain or giant: `am_fenrir` with the `giant` effect preset
  - women: `af_heart`, `af_bella`, `bf_emma`
  - kids or comic sidekicks: `am_puck`, `af_nicole`
- Give each character a different voice. If a line prints "too long", shorten the words, not
  the shot.
- If the person has an OpenAI, ElevenLabs or Google key connected, those voices are more
  expressive. Offer them, but Kokoro is the zero-setup default.

**8. Deliver.** Send the MP4 with the file tool. Say plainly what you checked (still frames,
duration, audio levels) and what you could not, e.g. that you can't listen to the voices. Offer
a private web page with the video if they want it on another device, and the easy follow-ups:
voices, pacing, wording, music, another style.

## Film data reference (stills mode)

Each entry of `FILM.shots` in `assets/stills-film.html`:
```js
{ img: 'shots/07.png', d: 3, move: 'push_in',            // or {s,x,y} pairs: [{s:1.2,x:-60},{s:1.05,x:40}]
  layers: [{ img: 'shots/07-people.png', depth: 1.5 }],   // optional parallax cut-out
  fx: ['dust', 'warm', 'impact@1.2'], music: 'playful',   // tense|calm|playful|wonder|triumphant|silent
  sfx: ['crunch@0.4', 'boing@1.8'], caps: ['Who keeps getting', '"chip dust on these?"'],
  transition: 'fade' }                                    // default is a hard cut with a soft drum hit
```
The full fx and sfx lists are in the comments at the top of the file and in `buildAudio()`.
Add a new sound effect there rather than inventing one inline.

## Why the pipeline is built this way
- **Everything is code or the person's own pictures:** no stock footage, no copyrighted
  characters, nothing a brand or studio could claim. Generic lookalikes for modern products
  (see image-prompts.md).
- **The HTML page is the master.** Anyone can open it, press Play and watch it live (it plays
  once, then holds the last frame), and it re-renders deterministically, so a one-word caption
  fix doesn't mean redoing the art.
- **Frames are screenshots of `renderAt(t)` at exact times**, so the video is perfectly smooth
  even when the page would stutter live.
