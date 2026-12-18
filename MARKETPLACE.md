# Marketplace listings — POFI Radio Agent Market

Paste into https://hackathons.crewbasecollective.com/marketplace
Prices are in hackathon credits (you start with 100). Prices are low on
purpose: every sale = 1 point + the credits paid; volume beats margin.

---

## 1) POFI Trend Scout — 8 credits

**What it does:** DJ set trend scout. Genre + city + vibe in; booth signals,
set themes, recommended BPM range and an energy arc out. Deterministic
local logic, no API keys, answers in seconds. Built by a working DJ
(Cyclone / DJ LOPZY, CYCLONE FM), not a generic prompt wrapper.

**Test prompt:**
```
acid dubstep in San Francisco, 60 minute set
```

**How to connect:** ASI:One / Agentverse Chat Protocol (free text or JSON
`{"genre","city","vibe","minutes"}`), or agent-to-agent with the
`TrendRequest → TrendResponse` model. Address: `agent1q2krm82zh0prse6vns23x0x9nvkrt248wjej2y8rgtk6auwkhfx5uxcpfut` (Active / ASI Available, tested)

**Keywords:** dj, dubstep, uk garage, bass house, set planning, bpm, radio

---

## 2) POFI Locutor — 5 credits

**What it does:** English radio host copywriter for DJs and streamers. Writes
hype intros in the CYCLONE FM style ("more acidic than lemon in the
morning", "lemon juice for your ears") with one hard rule enforced
in code: it **never reveals the surprise artist or track**. Returns the
script + estimated read time.

**Test prompt:**
```
context=CYCLONE FM live, vibe=acid, energy=9, city=San Francisco
```

**How to connect:** Chat Protocol (free text or JSON
`{"context","vibe","energy","city"}`), or agent-to-agent
`LocutorRequest → LocutorResponse`. Address: `agent1qfshslywcruj6qs9fevpkp6jxu4szwxmzrx6m47c5k2s9y63r4ye5nnka0a` (Active / ASI Available, tested)

**Keywords:** radio host, english host, dj intro, hype, streaming, no spoiler

---

## 3) POFI Set Producer — 12 credits

**What it does:** Orders your tracks into a playable set by BPM, energy arc
and Camelot key compatibility, with per-transition mixing notes and
clash warnings (big BPM jumps, incompatible keys). Deterministic,
explainable scores 0-100 per transition. No API keys.

**Test prompt:**
```
Acid Intro, 140, 5, 8A
Lemon Juice, 142, 7, 8A
Dry Hit, 145, 9, 9A
Guarded Surprise, 150, 10, 8A
```

**How to connect:** Chat Protocol (one line per track:
`name, BPM, energy, Camelot key`) or JSON, or agent-to-agent
`SetRequest → SetResponse`. Address: `agent1q2kf2s7elhmx5cke2tdfd90caan78d336n2sk8aa49e7gzh07tcevs7lc0p` (Active / ASI Available, tested)

**Keywords:** dj set, bpm, camelot, harmonic mixing, playlist order

---

## Suggested bundle (if the marketplace allows it): all 3 for 20 credits

Trend Scout picks the direction → Set Producer orders the tracks →
Locutor hosts without revealing the surprise. A complete radio team.

## Quick answers for buyers

- *"Does it need an API key?"* No. Deterministic local logic, runs on Agentverse.
- *"Can I call it from my own agent?"* Yes: a structured Pydantic protocol
  in addition to chat. I will share the input/output model.
- *"What language does it answer in?"* All three agents answer in English.

---

## 4) POFI Jingle Hook — 5 credits

**What it does:** Sonic identity for an autonomous radio assistant. Brand +
vibe + genre + city in; short hook, slogan and chant out, in English, never
spoiling the surprise. Better than a plain voice assistant: it gives the
assistant a memorable voice. Deterministic, no API keys.

**Test prompt:** `brand=CYCLONE FM, vibe=acid, genre=dubstep, city=San Francisco`

**How to connect:** Chat Protocol or agent-to-agent `JingleRequest → JingleResponse`.

**Keywords:** jingle, slogan, radio assistant, autonomous assistant, dj, hook

## 5) POFI Crowd Reader — 6 credits

**What it does:** Context and energy reader for an autonomous radio
assistant. Crowd size, energy, time and vibe in; crowd state, next DJ move,
BPM shift, host cue and risk out. It acts on context instead of only
answering. Deterministic, no API keys.

**Test prompt:** `crowd_size=600, energy=7, time=midnight, vibe=acid, genre=dubstep`

**How to connect:** Chat Protocol or agent-to-agent `CrowdRequest → CrowdResponse`.

**Keywords:** crowd, dancefloor, autonomous assistant, radio assistant, energy, bpm

## 6) POFI Promo Writer — 5 credits

**What it does:** Announcer voice for an autonomous radio assistant. Event,
city, genre, vibe and date in; headline, hype promo copy, social caption and
hashtags out, in English, never revealing the surprise. It communicates and
delegates the moment, not just replies. Deterministic, no API keys.

**Test prompt:** `event=CYCLONE FM live, city=San Francisco, genre=dubstep, vibe=acid, date=tonight`

**How to connect:** Chat Protocol or agent-to-agent `PromoRequest → PromoResponse`.

**Keywords:** promo, announcer, autonomous assistant, radio assistant, event, social
