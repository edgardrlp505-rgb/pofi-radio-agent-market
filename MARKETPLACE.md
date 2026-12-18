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
with the model's original field names: `{"genero","ciudad","vibe","minutos"}`
= genre, city, vibe, minutes), or agent-to-agent with the
`TrendRequest → TrendResponse` model. Address: `agent1q2krm82zh0prse6vns23x0x9nvkrt248wjej2y8rgtk6auwkhfx5uxcpfut` (Active / ASI Available, tested)

**Keywords:** dj, dubstep, uk garage, bass house, set planning, bpm, radio

---

## 2) POFI Locutor — 5 credits

**What it does:** Spanish radio host copywriter for DJs and streamers. Writes
hype intros in the CYCLONE FM style ("más ácido que el limón por la
mañana" — more acidic than lemon in the morning) with one hard rule enforced
in code: it **never reveals the surprise artist or track**. Returns the
script + estimated read time.

**Test prompt:** (`contexto` = show context, `energia` = energy 1-10, `ciudad` = city)
```
contexto=CYCLONE FM live, vibe=acid, energia=9, ciudad=San Francisco
```

**How to connect:** Chat Protocol (free text or JSON
`{"contexto","vibe","energia","ciudad"}`), or agent-to-agent
`LocutorRequest → LocutorResponse`. Address: `agent1qfshslywcruj6qs9fevpkp6jxu4szwxmzrx6m47c5k2s9y63r4ye5nnka0a` (Active / ASI Available, tested)

**Keywords:** radio host, spanish host, dj intro, hype, streaming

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
- *"What language does it answer in?"* Trend Scout and Locutor answer in
  Spanish (with English booth terms); Set Producer notes are in Spanish.
