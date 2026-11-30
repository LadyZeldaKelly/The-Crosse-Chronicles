"""SRT from the exact script wording (dialogue.json) timed to the recorded lines (clip-offsets.json).
Each line is split into sentences/clauses of <= 84 characters (two caption rows of ~42), timed in proportion to their length.
Speaker names are not shown (the brief: never narrate/display speaker names)."""
import json, re, textwrap

off = json.load(open("clip-offsets.json"))["lines"]

def ts(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60)
    return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s - int(s)) * 1000)) % 1000:03d}"

def chunks(text):
    parts = re.split(r"(?<=[.?!])\s+", text.strip())
    out = []
    for p in parts:
        while len(p) > 84:
            cut = p.rfind(", ", 0, 84)
            cut = cut + 1 if cut > 30 else p.rfind(" ", 0, 84)
            out.append(p[:cut].strip()); p = p[cut:].strip()
        if p: out.append(p)
    return out

cues = []
for l in off:
    cs = chunks(l["text"]); total = sum(len(c) for c in cs); t = l["start"]
    for c in cs:
        d = l["dur"] * len(c) / total
        cues.append((t, t + d - 0.04, "\n".join(textwrap.wrap(c, 42))))
        t += d
with open("frederick-captions.srt", "w") as f:
    for i, (a, b, txt) in enumerate(cues, 1):
        f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{txt}\n\n")
print(len(cues), "cues")
