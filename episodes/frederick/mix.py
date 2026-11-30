"""Frederick soundtrack: dialogue + music + ambience -> ../../public/frederick/soundtrack.mp3 (-16 LUFS).
Music (user's Suno tracks): Elegy for a Fading Crown under Acts I–II, Throne of Ash for Act III and the ending.
Each track repeats whole (its natural ending crossfades 3 s into its own soft opening), so nothing is cut off;
the Elegy -> Throne change is a 4 s crossfade inside the Act II/III break. Music is ducked under speech and rises
in pauses. Ambience: short beds per the script's cues (countryside, wind, fire, encampment, supernatural)."""
import json, subprocess
import numpy as np

SR = 48000
off = json.load(open("clip-offsets.json"))
L = off["lines"]
ENDING = 36.0                    # logo + closing statements + end clip + credits after the last line
VOICE_END = L[-1]["start"] + L[-1]["dur"]
TOTAL = VOICE_END + ENDING
act3 = next(l["start"] for l in L if "Act III" in l["act"])
SWITCH = act3 - 2.0              # Throne of Ash fully in 2 s before Act III's first line

def load(path, ch=2):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, ch).copy()

def looped(track, length, xf=3.0):
    """Repeat a whole track with an xf-second crossfade from its ending into its own beginning."""
    n, x = int(length * SR), int(xf * SR)
    out = track.copy()
    while len(out) < n:
        ramp = np.linspace(0, 1, x)[:, None]
        out[-x:] = out[-x:] * (1 - ramp) + track[:x] * ramp
        out = np.concatenate([out, track[x:]])
    return out[:n]

elegy = load("../../public/frederick/music/elegy-for-a-fading-crown.mp3")
throne = load("../../public/frederick/music/throne-of-ash.mp3")
t = np.arange(int(TOTAL * SR)) / SR
music = np.zeros((len(t), 2), np.float32)
e = looped(elegy, SWITCH + 4)
music[:len(e)] += e * np.clip((SWITCH + 2 - t[:len(e)]) / 4, 0, 1)[:, None]      # Elegy fades out over 4 s
th = looped(throne, TOTAL - (SWITCH - 2))
s0 = int((SWITCH - 2) * SR)
music[s0:s0 + len(th)] += th * np.clip((t[s0:s0 + len(th)] - (SWITCH - 2)) / 4, 0, 1)[:, None]

# speech activity envelope (lines + 0.3 s release), smoothed -> ducking
speech = np.zeros(len(t), np.float32)
for l in L:
    a, b = int((l["start"] - 0.15) * SR), int((l["start"] + l["dur"] + 0.3) * SR)
    speech[max(0, a):b] = 1
k = int(0.6 * SR)
speech = np.convolve(speech, np.ones(k) / k, mode="same")
db = -16 + (-8) * speech                       # music bed ~-16 dB in pauses, ~-24 dB under voice
db[t < off["opening"]] = -6                    # opening title: music forward
db[t > VOICE_END + 1] = -6                     # ending: music forward
fade_in = np.clip(t / 3, 0, 1); fade_out = np.clip((TOTAL - t) / 5, 0, 1)
music *= (10 ** (db / 20) * fade_in * fade_out)[:, None]

# ambience beds (start, end, file, dB) — follow the script's sound cues
def at(text_start):
    return next(l["start"] for l in L if l["text"].startswith(text_start))
AMB = [
    (at("Indeed. And though Frederick"), at("And then came the war"), "amb-countryside", -30),
    (at("Exactly. Whilst Frederick"), at("Some men return"), "amb-fire", -27),
    (at("Exactly. Whilst Frederick"), at("No. And that is where"), "amb-wind", -24),
    (at("Now, something that I found"), at("So, essentially"), "amb-wind", -26),
    (at("It was. But unlike"), at("And somewhere along the way"), "amb-encampment", -30),
    (at("Yes, my lady. For they are"), at("They intended to imprison"), "amb-supernatural", -30),
    (at("Indeed. The witch and the vampire devised"), at("And for those of you"), "amb-supernatural", -28),
    (at("No, imprisonment did not"), at("But as we now know"), "amb-supernatural", -32),
    (at("Before we finish"), VOICE_END, "amb-countryside", -32),
]
amb = np.zeros((len(t), 2), np.float32)
for a, b, name, gain in AMB:
    src = load(f"../../public/frederick/sfx/{name}.mp3")
    seg = looped(src, b - a + 3, xf=1.0)
    i0 = int(a * SR); seg = seg[: len(amb) - i0]
    env = np.clip(np.minimum(np.arange(len(seg)) / (2 * SR), (len(seg) - np.arange(len(seg))) / (2 * SR)), 0, 1)
    amb[i0:i0 + len(seg)] += seg * (10 ** (gain / 20) * env)[:, None]

voice = load("work/dialogue.wav", 1)
voice = np.pad(voice, ((0, max(0, len(t) - len(voice))), (0, 0)))[: len(t)]
MUSIC = False  # user 1 Dec 2026: no music in the delivered mix — she adds her own
mixed = (music if MUSIC else 0) + amb + np.repeat(voice, 2, axis=1)
open("work/mix.f32", "wb").write(mixed.astype(np.float32).tobytes())
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "work/mix.f32",
                "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", str(SR), "-c:a", "libmp3lame", "-b:a", "256k",
                "../../public/frederick/soundtrack.mp3"], check=True)
json.dump({"total": round(TOTAL, 3), "voice_end": round(VOICE_END, 3), "music_switch": round(SWITCH, 3)},
          open("work/mix-info.json", "w"))
print(f"total {TOTAL:.1f}s ({int(TOTAL//60)}:{TOTAL%60:04.1f}); Throne of Ash from {SWITCH:.1f}s")
