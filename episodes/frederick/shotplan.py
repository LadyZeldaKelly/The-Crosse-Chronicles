"""Frederick shot plan -> ../../src/frederick-shots.json (seconds; 24 fps applied in Remotion).
Each entry: (anchor, kind, src, zoom(from,to), focus(x,y), opts)
  anchor: "open" = 0 s, "Lnn" = start of dialogue line nn, "Lnn+0.5" = halfway through line nn, "end+X" = X s after the last line.
  kind: img (still with slow move), video (clip; opts.trim = start offset), card (title/closing text), black.
Every shot dissolves in over 1 s (natural dissolves); act ends dip to black (opts.fadeOut).
Banners are kept out of frame by the zoom/focus choices (user, 30 Nov 2026)."""
import json

off = json.load(open("clip-offsets.json"))
L = {l["id"][:2]: l for l in off["lines"]}
VOICE_END = off["lines"][-1]["start"] + off["lines"][-1]["dur"]

PLAN = [
    # ---------------- ACT I — Before the Darkness ----------------
    ("open", "img", "p10-army-of-sorrow", (1.0, 1.12), (0.22, 0.3), {"title": "opening"}),
    ("01", "img", "p01-frederick-master", (1.95, 2.15), (0.44, 0.24), {}),          # tight on his face, wolf banners out of frame
    ("02", "img", "p02-family-portrait", (1.3, 1.36), (0.6, 0.46), {"warm": True}),
    ("02+0.55", "img", "p04-peaceful-existence", (1.0, 1.08), (0.6, 0.5), {"warm": True}),
    ("03", "img", "p12-frederick-the-great", (1.05, 1.15), (0.35, 0.35), {}),
    ("03+0.4", "img", "p08-surviving-warriors", (1.0, 1.1), (0.55, 0.35), {}),
    ("03+0.82", "img", "n01-supper", (1.0, 1.08), (0.5, 0.45), {"warm": True}),
    ("04", "img", "p03-devoted-father", (1.0, 1.1), (0.45, 0.4), {"warm": True}),
    ("05+0.4", "img", "n03-shoulders", (1.0, 1.1), (0.4, 0.35), {"warm": True}),
    ("06", "img", "n02-wooden-sword", (1.0, 1.08), (0.45, 0.45), {"warm": True}),
    ("06+0.5", "img", "p04-peaceful-existence", (1.45, 1.55), (0.77, 0.42), {"warm": True}),   # the wife in the doorway
    ("07", "img", "p02-family-portrait", (1.4, 1.3), (0.6, 0.46), {"warm": True}),
    ("08", "img", "p22-greatest-prison", (1.0, 1.1), (0.45, 0.45), {"warm": True}),
    ("09+0.8", "img", "n04-farewell", (1.0, 1.08), (0.55, 0.4), {"cold": True}),
    ("11", "img", "n05-march", (1.0, 1.1), (0.4, 0.45), {"cold": True}),
    ("11+0.6", "img", "p05-summons-to-war", (1.75, 1.9), (0.5, 0.3), {"cold": True}),    # tight: lion banners out of frame
    ("12", "img", "p10-army-of-sorrow", (1.05, 1.15), (0.5, 0.45), {"cold": True}),
    ("13", "img", "p06-kingdom-falls", (1.0, 1.15), (0.45, 0.35), {"cold": True}),
    ("14", "img", "n06-ruined-village", (1.0, 1.1), (0.5, 0.5), {"cold": True}),
    ("16", "img", "p07-everything-lost", (1.0, 1.1), (0.5, 0.4), {"warm": True, "memory": True}),
    ("18", "img", "n12-empty-cottage", (1.0, 1.1), (0.4, 0.45), {}),
    ("19", "img", "p09-aftermath", (1.0, 1.1), (0.3, 0.35), {"cold": True}),
    ("19+0.5", "img", "n07-graves", (1.0, 1.1), (0.45, 0.4), {"cold": True}),
    ("20", "video", "f5", None, None, {"trim": 3.0}),                                 # starts after the banner leaves the frame
    ("21+0.25", "img", "p08-surviving-warriors", (1.1, 1.22), (0.5, 0.3), {"cold": True, "fadeOut": True}),
    # ---------------- ACT II — When Justice Became Vengeance ----------------
    ("22", "img", "p06-kingdom-falls", (1.15, 1.05), (0.4, 0.4), {"cold": True}),
    ("23", "img", "p09-aftermath", (1.12, 1.02), (0.5, 0.4), {"cold": True}),
    ("23+0.6", "img", "n01-supper", (1.15, 1.22), (0.45, 0.4), {"warm": True, "memory": True}),
    ("24", "img", "n06-ruined-village", (1.15, 1.05), (0.45, 0.45), {"cold": True}),
    ("25", "img", "p10-army-of-sorrow", (1.15, 1.15), (0.25, 0.45), {"cold": True, "pan": (0.25, 0.75)}),
    ("26", "img", "n05-march", (1.15, 1.25), (0.3, 0.4), {"cold": True}),
    ("28", "img", "p11-transformation", (1.0, 1.1), (0.45, 0.35), {}),
    ("29+0.5", "img", "n08-war-council", (1.0, 1.1), (0.5, 0.35), {}),
    ("29+0.85", "img", "x-tyrant-castle-gate", (2.1, 2.25), (0.5, 0.22), {"cold": True}),   # tight on his face: no sword, no fallen men, no flag
    ("30", "img", "p12-frederick-the-great", (1.0, 1.1), (0.4, 0.35), {"cold": True}),
    ("31+0.5", "img", "p14-surrounding-kingdoms", (1.0, 1.08), (0.5, 0.45), {}),
    ("32", "img", "x-tyrant-burning-closeup", (1.55, 1.65), (0.34, 0.42), {}),             # banners on the right kept out of frame
    ("34", "img", "n07-graves", (1.2, 1.3), (0.4, 0.4), {"cold": True}),
    ("35+0.55", "img", "n03-shoulders", (1.2, 1.3), (0.42, 0.4), {"warm": True, "memory": True}),
    ("36", "img", "p13-man-he-once-was", (1.15, 1.25), (0.45, 0.4), {}),           # framed away from the far-corner flags
    ("38", "img", "p14-surrounding-kingdoms", (1.15, 1.25), (0.5, 0.5), {}),
    ("39", "img", "n10-crypt", (1.0, 1.1), (0.5, 0.45), {"blue": True}),
    ("40", "img", "p15-supernatural-alliance", (1.0, 1.1), (0.5, 0.4), {"blue": True}),
    ("41", "img", "p17-dangerous-bargain", (1.3, 1.38), (0.62, 0.4), {}),                  # lion hanging (top-left) out of frame
    ("42+0.5", "img", "ref/reynard", (1.0, 1.08), (0.45, 0.4), {}),
    ("43", "img", "p17-dangerous-bargain", (1.5, 1.4), (0.68, 0.3), {}),
    ("43+0.75", "img", "n09-witch-hands", (1.2, 1.3), (0.55, 0.4), {"blue": True}),           # skull (bottom-left) out of frame
    ("45", "img", "p16-the-vessel", (1.25, 1.4), (0.47, 0.5), {"blue": True, "fadeOut": True}),  # tight on the bottle, label text minimised
    # ---------------- ACT III — The Imprisonment of a Soul ----------------
    ("46", "img", "p15-supernatural-alliance", (1.15, 1.05), (0.5, 0.45), {"blue": True}),
    ("47+0.5", "img", "n10-crypt", (1.15, 1.25), (0.6, 0.4), {"blue": True}),
    ("48", "img", "p18-final-confrontation", (1.05, 1.15), (0.5, 0.4), {"cold": True}),
    ("49", "img", "n09-witch-hands", (1.35, 1.45), (0.5, 0.55), {"blue": True}),
    ("49+0.5", "img", "p16-the-vessel", (1.1, 1.25), (0.47, 0.5), {"blue": True}),
    ("50", "img", "p20-spirit-returns", (1.0, 1.1), (0.5, 0.35), {"blue": True}),
    ("51+0.35", "video", "freddie-end", None, None, {"trim": 0.0}),
    ("52", "img", "n11-spirit-manor", (1.0, 1.12), (0.45, 0.45), {"blue": True}),
    ("53", "img", "p23-frederick-the-man", (1.2, 1.3), (0.52, 0.35), {}),
    ("56", "img", "ref/reynard", (1.08, 1.0), (0.5, 0.4), {}),
    ("56+0.5", "img", "p21-connection-to-reynard", (1.22, 1.3), (0.42, 0.4), {}),
    ("57", "img", "n11-spirit-manor", (1.3, 1.4), (0.47, 0.4), {"blue": True}),
    ("58", "img", "p04-peaceful-existence", (1.0, 1.1), (0.5, 0.5), {"warm": True, "memory": True}),
    ("59+0.6", "img", "p22-greatest-prison", (1.15, 1.25), (0.35, 0.4), {"warm": True}),
    ("60", "img", "p02-family-portrait", (1.3, 1.38), (0.6, 0.46), {"warm": True, "memory": True}),
    ("60+0.3", "img", "p20-spirit-returns", (1.25, 1.35), (0.5, 0.3), {"blue": True}),
    ("60+0.68", "img", "p23-frederick-the-man", (1.32, 1.45), (0.5, 0.3), {"fadeOut": True}),
    # ---------------- ENDING (no narration) ----------------
    ("end+1.0", "card", "logo", None, None, {}),
    ("end+7.0", "card", "statements", None, None, {}),
    ("end+18.0", "video", "end", None, None, {"trim": 0.0}),
    ("end+28.0", "card", "credits", None, None, {}),
]
END = VOICE_END + 36.0

def t(anchor):
    if anchor == "open":
        return 0.0
    if anchor.startswith("end+"):
        return VOICE_END + float(anchor[4:])
    n, _, frac = anchor.partition("+")
    l = L[n]
    return l["start"] - 0.25 + (float(frac) * l["dur"] if frac else 0.0)

shots = []
for i, (a, kind, src, zoom, focus, opts) in enumerate(PLAN):
    start = t(a)
    end = t(PLAN[i + 1][0]) if i + 1 < len(PLAN) else END
    shots.append({"i": i, "kind": kind, "src": src, "start": round(start, 3), "end": round(end, 3),
                  "zoom": list(zoom) if zoom else None, "focus": list(focus) if focus else None, **opts})
json.dump({"fps": 24, "total": round(END, 3), "voiceEnd": round(VOICE_END, 3), "opening": off["opening"], "shots": shots},
          open("../../src/frederick-shots.json", "w"), indent=1)
lens = [s["end"] - s["start"] for s in shots]
print(f"{len(shots)} shots, total {END:.1f}s, avg {sum(lens)/len(lens):.1f}s, min {min(lens):.1f}, max {max(lens):.1f}")
for s in shots:
    if s["end"] - s["start"] > 40 or s["end"] <= s["start"]:
        print("  check", s["i"], s["src"], round(s["end"] - s["start"], 1))
print("missing:", sorted({s["src"] for s in shots if s["kind"] == "missing"}))
