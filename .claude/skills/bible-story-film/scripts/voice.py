"""Generate every voiceover line with Kokoro, fitted to its time slot.

usage: <tts-dir>/venv/bin/python -I voice.py <tts-dir> voiceover.json <out-dir>

voiceover.json:
{
  "voices": {"narrator": ["bm_george", "en-gb", 0.92],      # voice id, language, base speed
             "david":    ["am_puck",   "en-us", 1.0],
             "goliath":  ["am_fenrir", "en-us", 0.92, "giant"]},  # optional 4th item: effect preset
  "lines": [ {"at": 0.2, "end": 3.5, "voice": "narrator", "line": "Every morning..."}, ... ]
}
"at"/"end" are seconds in the film. A line that runs long is sped up (never past ~1.5x)
until it fits; check the printout and shorten the text if a line needed more than ~1.25x.
Writes l00.wav, l01.wav ... and lines.json (with the effect preset of each line) to <out-dir>.
"""
import json, sys, os
import soundfile as sf
from kokoro_onnx import Kokoro

tts, spec_path, out = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(out, exist_ok=True)
spec = json.load(open(spec_path))
k = Kokoro(f"{tts}/models/kokoro-v1.0.onnx", f"{tts}/models/voices-v1.0.bin")
meta = []
for i, e in enumerate(spec["lines"]):
    v = spec["voices"][e["voice"]]
    vid, lang, speed = v[0], v[1], (v[2] if len(v) > 2 else 1.0)
    fx = v[3] if len(v) > 3 else ("narrator" if e["voice"] == "narrator" else "character")
    stretch = 1.22 if fx == "giant" else 1.0          # the giant preset lowers pitch, which lengthens audio
    slot = e["end"] - e["at"]
    for _ in range(8):
        audio, sr = k.create(e["line"], voice=vid, speed=speed, lang=lang)
        dur = len(audio) / sr * stretch
        if dur <= slot or speed >= 1.5:
            break
        speed = min(1.5, speed * min(1.25, dur / slot * 1.03))
    f = f"{out}/l{i:02d}.wav"
    sf.write(f, audio, sr)
    meta.append({"file": f, "at": e["at"], "fx": fx, "sr": sr})
    flag = "  <-- too long, shorten the line" if dur > slot else ("  <-- fast" if speed > 1.25 else "")
    print(f"{i:02d} {e['voice']:9s} speed={speed:.2f} {dur:4.1f}s/{slot:4.1f}s  {e['line']}{flag}")
json.dump(meta, open(f"{out}/lines.json", "w"), indent=1)
