"""Mix voice lines over the film's music (music ducks under speech) and put it on the video.

usage: python3 mix.py <video.mp4> <music.wav> <voice-out-dir> <final.mp4>
<voice-out-dir> is the folder voice.py wrote (it holds lines.json).
Effect presets: narrator (light room reverb), character (short slap echo),
giant (pitch down ~18% + big echo).
"""
import json, subprocess, sys

video, music, vdir, final = sys.argv[1:5]
lines = json.load(open(f"{vdir}/lines.json"))
FX = {
    "narrator":  "aresample=48000,aecho=0.8:0.5:80:0.12",
    "character": "aresample=48000,aecho=0.8:0.6:60:0.15,volume=1.1",
    "giant":     "asetrate={sr}*0.82,aresample=48000,aecho=0.8:0.7:120|240:0.35|0.2,volume=1.6",
}
args = ["ffmpeg", "-loglevel", "error", "-y", "-i", video, "-i", music]
graph = []
for i, l in enumerate(lines):
    args += ["-i", l["file"]]
    ms = int(l["at"] * 1000)
    graph.append(f"[{i + 2}:a]{FX.get(l['fx'], FX['character']).format(sr=l['sr'])},aformat=channel_layouts=stereo,adelay={ms}|{ms}[v{i}]")
n = len(lines)
graph.append("".join(f"[v{i}]" for i in range(n)) + f"amix=inputs={n}:normalize=0,volume=1.35,apad,asplit=2[vox][key]")
graph.append("[1:a]aresample=48000,volume=0.8[mus]")
graph.append("[mus][key]sidechaincompress=threshold=0.03:ratio=6:attack=30:release=400[duck]")
graph.append("[duck][vox]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.95[out]")
args += ["-filter_complex", ";".join(graph), "-map", "0:v", "-map", "[out]",
         "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", final]
subprocess.run(args, check=True)
print("wrote", final)
