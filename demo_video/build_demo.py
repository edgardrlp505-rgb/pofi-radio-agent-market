#!/usr/bin/env python3
"""Build the POFI Radio Agent Market demo video (slides + narration + bed).

Usage:
  python3 build_demo.py --narration narration.mp3 --output ../../pofi-radio-demo.mp4
Narration text lives in narration.txt (simple English, ~2.5 minutes).
"""
import argparse, json, math, os, random, subprocess, textwrap, wave
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = Path(__file__).resolve().parent
W, H = 1280, 720
BG = (10, 10, 15); PURPLE = (124, 77, 255); MAGENTA = (176, 38, 255)
CYAN = (0, 210, 255); WHITE = (245, 245, 250); MUTED = (180, 180, 200)
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

def font(size, bold=False):
    return ImageFont.truetype(FONTB if bold else FONT, size)

SCENES = [
    dict(kicker="AGENTVERSE WINTERHACK", title="POFI Radio\nAgent Market",
         body=["A radio show run by agents.", "One golden rule:", "NEVER SPOIL THE SURPRISE SONG."],
         sub="Hi, I am Cyclone. I make radio, and radio has one golden rule: never spoil the surprise song.",
         weight=3),
    dict(kicker="THREE FETCH.AI uAGENTS", title="One team.\nThree specialists.",
         cards=[("1  TREND SCOUT", "Finds what is hot tonight"),
                ("2  SET PRODUCER", "Builds the set, coordinates handoffs"),
                ("3  LOCUTOR / HOST", "Writes the hype. Names nothing.")],
         sub="Trend Scout finds what is hot. Set Producer coordinates. The Host writes the hype and never names the next track.",
         weight=3),
    dict(kicker="AGENT TO AGENT", title="Watch the chain",
         chain=["TREND SCOUT", "SET PRODUCER", "LOCUTOR"],
         body=["Genre + city + vibe in.", "A finished radio segment out.", "Discover. Delegate. Hand off."],
         sub="Watch the chain: Trend Scout, then Set Producer, then the Locutor.",
         weight=2),
    dict(kicker="1 · TREND SCOUT", title="Acid dubstep\nSan Francisco",
         body=["BPM 138-150", "Clean mono sub-bass · short vocal chops", "Fake drops · switch-up second drop",
               "Energy arc  5 → 6 → 8 → 7"],
         sub="For acid dubstep in San Francisco: 138 to 150 BPM, clean sub-bass, fake drops, and an energy arc that rises and breathes.",
         weight=4),
    dict(kicker="2 · SET PRODUCER", title="Ordered by BPM,\nenergy + Camelot key",
         body=["1 Intro Ácido → 2 Respiro Melódico  [91/100]",
               "→ 3 Juguito de Limón  [85/100]",
               "→ 4 Golpe Seco  [85/100]",
               "→ 5 Sorpresa Guardada  [78/100]  (secret)"],
         sub="Set Producer orders tracks by BPM, energy and key. Every transition gets a score and a mixing note.",
         weight=4),
    dict(kicker="3 · LOCUTOR / HOST", title="Hype. Energy.\nZero spoilers.",
         body=["“San Francisco, turn it up.", "Something is coming — more acidic", "than lemon in the morning.",
               "Stay close. Do not miss this drop.”"],
         sub="The Locutor turns the plan into show energy, with zero spoilers.",
         weight=4),
    dict(kicker="MARKETPLACE", title="Separate. Sellable.\nReady to hire help.",
         body=["Each agent: test prompt + structured models",
               "Final show hires 3 creations from 3 builders:",
               "trend signals · EN/ES adaptation · cover + captions",
               "Credit for every creator."],
         sub="Each agent is separate and sellable. The final show hires three creations from three builders, with credit for everyone.",
         weight=4),
    dict(kicker="PROOF", title="No paid API keys.\n7/7 tests pass.",
         body=["Deterministic local logic — same input, same output.",
               "Tested: the surprise artist and track", "NEVER appear in the host script.",
               "", "Agents that scout, produce, hire and host —", "and keep the surprise. Thank you."],
         sub="No paid API keys. Seven tests pass, including the no-spoiler rule. Thank you.",
         weight=3),
]

def background():
    img = Image.new("RGB", (W, H), BG)
    glow = Image.new("RGB", (W, H), (0, 0, 0))
    g = ImageDraw.Draw(glow)
    g.ellipse([-260, -300, 520, 480], fill=(52, 22, 110))
    g.ellipse([820, 300, 1500, 980], fill=(0, 60, 92))
    g.ellipse([520, -260, 1060, 280], fill=(70, 10, 92))
    img = Image.blend(img, Image.blend(img, glow.filter(ImageFilter.GaussianBlur(90)), 0.85), 0.9)
    d = ImageDraw.Draw(img)
    random.seed(7)
    for _ in range(90):  # equalizer bars along the bottom
        x = random.randint(0, W); h = random.randint(8, 64)
        d.rectangle([x, H - h, x + 3, H], fill=(38, 30, 78))
    d.rectangle([0, 0, W, 6], fill=PURPLE)
    return img

def wrap(draw, text, fnt, max_w):
    lines = []
    for part in text.split("\n"):
        words, cur = part.split(), ""
        for wd in words:
            t = (cur + " " + wd).strip()
            if draw.textlength(t, font=fnt) <= max_w: cur = t
            else: lines.append(cur); cur = wd
        lines.append(cur)
    return lines

def slide(scene, idx):
    img = background(); d = ImageDraw.Draw(img)
    d.text((72, 54), scene["kicker"], font=font(25, True), fill=CYAN)
    d.text((W - 72, 54), f"{idx+1}/{len(SCENES)}", font=font(22), fill=MUTED, anchor="ra")
    y = 108
    for line in wrap(d, scene["title"], font(64, True), W - 144):
        d.text((72, y), line, font=font(64, True), fill=WHITE); y += 76
    y += 18
    if "cards" in scene:
        x = 72
        for name, desc in scene["cards"]:
            d.rounded_rectangle([x, y, x + 360, y + 168], 22, fill=(22, 20, 44), outline=PURPLE, width=3)
            for i, ln in enumerate(wrap(d, name, font(27, True), 316)):
                d.text((x + 22, y + 24 + i * 34), ln, font=font(27, True), fill=CYAN)
            for i, ln in enumerate(wrap(d, desc, font(25), 316)):
                d.text((x + 22, y + 96 + i * 32), ln, font=font(25), fill=WHITE)
            x += 388
        y += 200
    if "chain" in scene:
        x = 72
        for i, name in enumerate(scene["chain"]):
            d.rounded_rectangle([x, y, x + 330, y + 92], 20, fill=(22, 20, 44), outline=CYAN, width=3)
            d.text((x + 165, y + 46), name, font=font(26, True), fill=WHITE, anchor="mm")
            if i < 2:
                d.text((x + 358, y + 46), "→", font=font(44, True), fill=MAGENTA, anchor="mm")
            x += 386
        y += 130
    for line in scene.get("body", []):
        if not line: y += 18; continue
        for ln in wrap(d, line, font(31), W - 144):
            d.text((72, y), ln, font=font(31), fill=WHITE); y += 42
    # subtitle band
    sub_lines = wrap(d, scene["sub"], font(26, True), W - 220)
    band_h = 34 + len(sub_lines) * 34
    d.rounded_rectangle([56, H - band_h - 34, W - 56, H - 34], 16, fill=(0, 0, 0))
    for i, ln in enumerate(sub_lines):
        d.text((W // 2, H - band_h - 14 + i * 34), ln, font=font(26, True), fill=(255, 235, 160), anchor="ma")
    d.text((72, H - 30), "POFI · CYCLONE FM · DJ LOPZY", font=font(17, True), fill=MUTED, anchor="lm")
    return img

def make_bed(path, seconds, sr=44100):
    """Quiet 140 BPM electronic pulse generated locally (no samples)."""
    import struct
    frames = bytearray(); beat = 60 / 140
    for n in range(int(seconds * sr)):
        t = n / sr; ph = (t % beat) / beat
        kick = math.sin(2 * math.pi * (52 + 90 * math.exp(-ph * 9)) * t) * math.exp(-ph * 7)
        bass = math.sin(2 * math.pi * 55 * t) * 0.35 * (0.5 + 0.5 * math.sin(2 * math.pi * t / (beat * 4)))
        hat = (random.random() * 2 - 1) * 0.05 * math.exp(-((t % (beat / 2)) / (beat / 2)) * 18)
        v = max(-1, min(1, (kick * 0.8 + bass + hat) * 0.16))
        frames += struct.pack("<h", int(v * 32767))
    with wave.open(str(path), "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(sr)
        wf.writeframes(bytes(frames))

def probe_duration(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
        "format=duration", "-of", "json", str(path)])
    return float(json.loads(out)["format"]["duration"])

def srt_time(s):
    ms = int(round(s * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); sec, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{sec:02d},{ms:03d}"

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--narration", required=True)
    ap.add_argument("--output", required=True)
    ap.add_argument("--workdir", default=str(HERE / "build"))
    a = ap.parse_args()
    work = Path(a.workdir); work.mkdir(parents=True, exist_ok=True)
    dur = probe_duration(a.narration)
    total_w = sum(s["weight"] for s in SCENES)
    times, t = [], 0.0
    for s in SCENES:
        d = dur * s["weight"] / total_w; times.append((t, t + d)); t += d
    concat, srt = [], []
    for i, s in enumerate(SCENES):
        p = work / f"scene_{i:02d}.png"; slide(s, i).save(p)
        concat += [f"file '{p}'", f"duration {times[i][1]-times[i][0]:.3f}"]
        srt.append(f"{i+1}\n{srt_time(times[i][0])} --> {srt_time(times[i][1])}\n{s['sub']}\n")
    concat.append(f"file '{work}/scene_{len(SCENES)-1:02d}.png'")
    (work / "concat.txt").write_text("\n".join(concat))
    (work / "subtitles.srt").write_text("\n".join(srt))
    bed = work / "bed.wav"; make_bed(bed, dur + 1)
    out = Path(a.output); out.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(work / "concat.txt"),
           "-i", a.narration, "-i", str(bed), "-i", str(work / "subtitles.srt"),
           "-filter_complex",
           "[0:v]fps=30,format=yuv420p[v];[1:a]volume=1.0[vox];[2:a]volume=0.55[bed];"
           "[vox][bed]amix=inputs=2:duration=first:dropout_transition=0[a]",
           "-map", "[v]", "-map", "[a]", "-map", "3:s",
           "-c:v", "libx264", "-preset", "medium", "-crf", "20",
           "-c:a", "aac", "-b:a", "160k", "-c:s", "mov_text",
           "-metadata:s:s:0", "language=eng", "-shortest", str(out)]
    subprocess.run(cmd, check=True)
    print(f"OK {out} narration={dur:.1f}s")

if __name__ == "__main__":
    main()
