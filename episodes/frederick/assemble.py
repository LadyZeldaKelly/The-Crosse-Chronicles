"""Assemble the Frederick dialogue: each line loudness-normalised (equal level for MATEO and ZELDA),
0.45 s between turns, 3.0 s act breaks. Timeline starts after an OPENING lead-in (title + music, no voice).
Writes work/dialogue.wav, ../../public/frederick/dialogue.mp3, clip-offsets.json."""
import json, os, subprocess
os.makedirs("work", exist_ok=True)
SR = 48000
OPENING, GAP, ACT_GAP, TAIL = 14.0, 0.45, 3.0, 2.0
T = json.load(open("dialogue.json"))

def dur(p):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p],
                                capture_output=True, text=True).stdout)

def silence(sec, path):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "lavfi", "-i", f"anullsrc=r={SR}:cl=mono", "-t", f"{sec:.3f}", path], check=True)

parts, offs, t, act = [], [], OPENING, None
silence(OPENING, "work/sil-open.wav"); parts.append("work/sil-open.wav")
for i, line in enumerate(T):
    if i > 0:
        g = ACT_GAP if line["act"] != act else GAP
        p = f"work/sil-{i:02d}.wav"; silence(g, p); parts.append(p); t += g
    act = line["act"]
    src = f"audio/{line['id']}.mp3"; out = f"work/n-{line['id']}.wav"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", src, "-af", "loudnorm=I=-18:TP=-2:LRA=11,aresample=48000",
                    "-ac", "1", "-ar", str(SR), out], check=True)
    d = dur(out)
    offs.append({"id": line["id"], "sp": line["sp"], "act": act, "start": round(t, 3), "dur": round(d, 3), "text": line["text"]})
    parts.append(out); t += d
silence(TAIL, "work/sil-tail.wav"); parts.append("work/sil-tail.wav"); t += TAIL
open("work/list.txt", "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in parts))
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "work/list.txt", "-c", "copy", "work/dialogue.wav"], check=True)
os.makedirs("../../public/frederick", exist_ok=True)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", "work/dialogue.wav", "-c:a", "libmp3lame", "-b:a", "192k", "../../public/frederick/dialogue.mp3"], check=True)
json.dump({"opening": OPENING, "lines": offs, "total": round(t, 3)}, open("clip-offsets.json", "w"), indent=1, ensure_ascii=False)
acts = {}
for o in offs: acts.setdefault(o["act"], [o["start"], 0]); acts[o["act"]][1] = o["start"] + o["dur"]
for a, (s, e) in acts.items(): print(f"{a}: {s:7.1f} – {e:7.1f}  ({(e-s)/60:.1f} min)")
print(f"total {t:.1f}s = {int(t//60)}:{t%60:04.1f}")
