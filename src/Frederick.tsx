import type React from "react";
import { AbsoluteFill, Easing, Img, interpolate, Sequence, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Audio, Video } from "@remotion/media";
import { loadFont } from "@remotion/fonts";
import plan from "./frederick-shots.json";

// The Chronicles of Ravenscroft — "Frederick: The Man Before the Monster" (Conversations with Lord Greggor).
// Timeline from episodes/frederick/shotplan.py (anchored to the recorded dialogue). Stills get slow push-ins / pans,
// every shot dissolves in, act ends dip to black. No lip sync; both storytellers are off screen.

loadFont({ family: "Cinzel", url: staticFile("fonts/Cinzel-400.woff2"), weight: "400" });
loadFont({ family: "Cinzel", url: staticFile("fonts/Cinzel-700.woff2"), weight: "700" });
loadFont({ family: "Cormorant", url: staticFile("fonts/Cormorant-600.woff2"), weight: "600" });
loadFont({ family: "Cormorant", url: staticFile("fonts/Cormorant-500-italic.woff2"), weight: "500", style: "italic" });

type Shot = {
  i: number; kind: string; src: string; start: number; end: number; zoom: number[] | null; focus: number[] | null;
  title?: string; warm?: boolean; cold?: boolean; blue?: boolean; memory?: boolean; fadeOut?: boolean; pan?: number[]; trim?: number;
};
const P = plan as { fps: number; total: number; voiceEnd: number; opening: number; shots: Shot[] };
export const FPS = P.fps;
export const FREDERICK_FRAMES = Math.round(P.total * FPS);
const GOLD = "#D9B46A";
const IVORY = "#F1E9DA";
const XF = 1.0; // dissolve length (s)

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

const Grade: React.FC<{ s: Shot }> = ({ s }) => {
  // colour grade per act/mood: warm golden memories, cold muted war, blue supernatural
  const tint = s.warm ? "rgba(255,190,110,0.10)" : s.cold ? "rgba(70,95,125,0.16)" : s.blue ? "rgba(70,120,200,0.14)" : "rgba(0,0,0,0)";
  return (
    <>
      <AbsoluteFill style={{ background: tint, mixBlendMode: "soft-light" }} />
      {s.memory ? <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 50%, rgba(255,230,190,0.0) 55%, rgba(255,225,180,0.22) 100%)" }} /> : null}
      <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 50%, rgba(0,0,0,0.55) 100%)" }} />
    </>
  );
};

const Still: React.FC<{ s: Shot }> = ({ s }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const p = interpolate(f, [0, durationInFrames], [0, 1], { ...clamp, easing: Easing.inOut(Easing.sin) });
  const z = s.zoom ? s.zoom[0] + (s.zoom[1] - s.zoom[0]) * p : 1;
  let fx = s.focus ? s.focus[0] : 0.5;
  const fy = s.focus ? s.focus[1] : 0.5;
  if (s.pan) fx = s.pan[0] + (s.pan[1] - s.pan[0]) * p;
  // translate so the focus point stays centred as far as the zoom allows (never shows an edge)
  const maxOff = (z - 1) / 2;
  const tx = Math.max(-maxOff, Math.min(maxOff, (0.5 - fx) * z)) * 100;
  const ty = Math.max(-maxOff, Math.min(maxOff, (0.5 - fy) * z)) * 100;
  return (
    <AbsoluteFill style={{ overflow: "hidden", backgroundColor: "#000" }}>
      <AbsoluteFill style={{ transform: `translate(${tx}%, ${ty}%) scale(${z})`, transformOrigin: "50% 50%" }}>
        <Img src={staticFile(`frederick/img/${s.src}.png`)} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
      </AbsoluteFill>
      <Grade s={s} />
    </AbsoluteFill>
  );
};

const Missing: React.FC<{ s: Shot }> = ({ s }) => (
  <AbsoluteFill style={{ background: "#14181f", display: "flex", alignItems: "center", justifyContent: "center" }}>
    <div style={{ fontFamily: "Cinzel", color: "#8a8f99", fontSize: 44, letterSpacing: 4 }}>AWAITING IMAGE · {s.src.toUpperCase()}</div>
  </AbsoluteFill>
);

const Clip: React.FC<{ s: Shot }> = ({ s }) => (
  <AbsoluteFill style={{ backgroundColor: "#000" }}>
    <Video src={staticFile(`frederick/video/${s.src}.mp4`)} trimBefore={Math.round((s.trim ?? 0) * FPS)} muted
      style={{ width: "100%", height: "100%", objectFit: "cover" }} />
    <Grade s={{ ...s, cold: s.src === "f5", blue: s.src === "freddie-end" }} />
  </AbsoluteFill>
);

const Rule: React.FC<{ w: number }> = ({ w }) => (
  <div style={{ width: w, height: 2, background: `linear-gradient(90deg, rgba(217,180,106,0), ${GOLD}, rgba(217,180,106,0))` }} />
);
const fadeAt = (f: number, a: number, len = 18) => interpolate(f, [a, a + len], [0, 1], clamp);

const OpeningTitle: React.FC = () => {
  const f = useCurrentFrame();
  const out = interpolate(f, [12 * FPS, 13.5 * FPS], [1, 0], clamp);
  const lift = (a: number) => ({ opacity: fadeAt(f, a, 24) * out, transform: `translateY(${(1 - fadeAt(f, a, 24)) * 14}px)` });
  return (
    <AbsoluteFill style={{ display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 18,
      background: "radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0.35) 0%, rgba(0,0,0,0.6) 70%)", textAlign: "center" }}>
      <div style={{ ...lift(1.5 * FPS), fontFamily: "Cinzel", fontWeight: 400, fontSize: 40, letterSpacing: 10, color: GOLD }}>THE CHRONICLES OF RAVENSCROFT</div>
      <div style={{ opacity: fadeAt(f, 2.5 * FPS) * out }}><Rule w={620} /></div>
      <div style={{ ...lift(3.5 * FPS), fontFamily: "Cinzel", fontWeight: 700, fontSize: 150, letterSpacing: 14, color: IVORY, textShadow: "0 6px 40px rgba(0,0,0,0.8)" }}>FREDERICK</div>
      <div style={{ ...lift(5.5 * FPS), fontFamily: "Cormorant", fontStyle: "italic", fontWeight: 500, fontSize: 64, color: IVORY }}>The Man Before the Monster</div>
      <div style={{ opacity: fadeAt(f, 7 * FPS) * out }}><Rule w={420} /></div>
      <div style={{ ...lift(7.5 * FPS), fontFamily: "Cinzel", fontWeight: 400, fontSize: 30, letterSpacing: 6, color: GOLD }}>CONVERSATIONS WITH LORD GREGGOR</div>
    </AbsoluteFill>
  );
};

const Card: React.FC<{ s: Shot }> = ({ s }) => {
  const f = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const out = interpolate(f, [durationInFrames - 18, durationInFrames], [1, 0], clamp);
  const box: React.CSSProperties = { display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 26, textAlign: "center", opacity: out,
    background: "radial-gradient(ellipse at 50% 45%, #1a1d26 0%, #07080b 75%)" };
  if (s.src === "logo") {
    return (
      <AbsoluteFill style={box}>
        <div style={{ opacity: fadeAt(f, 6, 30), fontFamily: "Cinzel", fontSize: 34, letterSpacing: 12, color: GOLD }}>THE CHRONICLES OF</div>
        <div style={{ opacity: fadeAt(f, 18, 30), fontFamily: "Cinzel", fontWeight: 700, fontSize: 128, letterSpacing: 10, color: IVORY, textShadow: "0 0 50px rgba(217,180,106,0.35)" }}>RAVENSCROFT</div>
        <div style={{ opacity: fadeAt(f, 30, 30) }}><Rule w={560} /></div>
      </AbsoluteFill>
    );
  }
  if (s.src === "statements") {
    const lines = ["EVERY CHARACTER HAS A HISTORY.", "EVERY LEGEND HAS A BEGINNING.", "EVERY CURSE HAS A PRICE."];
    return (
      <AbsoluteFill style={{ ...box, gap: 40 }}>
        {lines.map((l, i) => (
          <div key={l} style={{ opacity: fadeAt(f, 12 + i * 60, 30), fontFamily: "Cinzel", fontWeight: 700, fontSize: 64, letterSpacing: 6, color: i === 2 ? GOLD : IVORY }}>{l}</div>
        ))}
      </AbsoluteFill>
    );
  }
  // credits
  return (
    <AbsoluteFill style={{ ...box, gap: 22 }}>
      <div style={{ opacity: fadeAt(f, 6), fontFamily: "Cormorant", fontStyle: "italic", fontSize: 44, color: IVORY }}>Created, Written and Produced by</div>
      <div style={{ opacity: fadeAt(f, 12), fontFamily: "Cinzel", fontWeight: 700, fontSize: 64, letterSpacing: 4, color: GOLD }}>LADY ZELDA VON GORLITZ</div>
      <div style={{ opacity: fadeAt(f, 24) }}><Rule w={480} /></div>
      <div style={{ opacity: fadeAt(f, 30), fontFamily: "Cinzel", fontSize: 36, letterSpacing: 4, color: IVORY }}>AN ORIGINAL VALE HAVEN PRODUCTIONS FILM</div>
      <div style={{ opacity: fadeAt(f, 54), fontFamily: "Cinzel", fontSize: 34, letterSpacing: 3, color: GOLD, marginTop: 30 }}>SUBSCRIBE TO THE CHRONICLES OF RAVENSCROFT</div>
      <div style={{ opacity: fadeAt(f, 66), fontFamily: "Cormorant", fontWeight: 600, fontSize: 40, color: IVORY }}>Join us on Kick: kick.com/Lady_Zelda_Kelly</div>
      <div style={{ opacity: fadeAt(f, 90), fontFamily: "Cormorant", fontStyle: "italic", fontSize: 40, color: GOLD, marginTop: 24 }}>Until next time…</div>
    </AbsoluteFill>
  );
};

const ShotView: React.FC<{ s: Shot; dur: number }> = ({ s, dur }) => {
  const f = useCurrentFrame();
  const inF = s.i === 0 ? 1.5 * FPS : XF * FPS;
  const fin = interpolate(f, [0, inF], [0, 1], clamp);
  const fout = s.fadeOut ? interpolate(f, [dur - 2 * FPS, dur], [1, 0], clamp) : 1;
  let body: React.ReactNode;
  if (s.kind === "img") body = <Still s={s} />;
  else if (s.kind === "video") body = <Clip s={s} />;
  else if (s.kind === "card") body = <Card s={s} />;
  else body = <Missing s={s} />;
  return (
    <AbsoluteFill style={{ opacity: fin * fout }}>
      {body}
      {s.title === "opening" ? <OpeningTitle /> : null}
    </AbsoluteFill>
  );
};

export const Frederick: React.FC = () => (
  <AbsoluteFill style={{ backgroundColor: "#000" }}>
    {P.shots.map((s) => {
      const from = Math.round(s.start * FPS);
      const last = s.i === P.shots.length - 1;
      const dur = Math.round(s.end * FPS) - from + (last || s.fadeOut ? 0 : Math.round(XF * FPS)); // overlap into the next shot for the dissolve
      return (
        <Sequence key={s.i} name={`${s.i} ${s.src}`} from={from} durationInFrames={dur} premountFor={FPS}>
          <ShotView s={s} dur={dur} />
        </Sequence>
      );
    })}
    <Audio src={staticFile("frederick/soundtrack.mp3")} />
  </AbsoluteFill>
);
