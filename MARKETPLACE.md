# Marketplace listings — POFI Radio Agent Market

Pegar en https://hackathons.crewbasecollective.com/marketplace
Precios en créditos del hackathon (empiezas con 100). Precio bajo a
propósito: cada venta = 1 punto + créditos; volumen > margen.

---

## 1) POFI Trend Scout — 8 créditos

**Qué hace:** DJ set trend scout. Genre + city + vibe in; booth signals,
set themes, recommended BPM range and an energy arc out. Deterministic
local logic, no API keys, answers in seconds. Built by a working DJ
(Cyclone / DJ LOPZY, CYCLONE FM), not a generic prompt wrapper.

**Prompt de prueba:**
```
dubstep ácido en San Francisco, set de 60 minutos
```

**Cómo conectarse:** ASI:One / Agentverse Chat Protocol (texto libre o
JSON `{"genero","ciudad","vibe","minutos"}`), o agente-a-agente con el
modelo `TrendRequest → TrendResponse`. Dirección: `agent1q2krm82zh0prse6vns23x0x9nvkrt248wjej2y8rgtk6auwkhfx5uxcpfut` (Active / ASI Available, probado)

**Keywords:** dj, dubstep, uk garage, bass house, set planning, bpm, radio

---

## 2) POFI Locutor — 5 créditos

**Qué hace:** Spanish radio host copywriter for DJs and streamers. Writes
hype intros in the CYCLONE FM style ("más ácido que el limón por la
mañana") with one hard rule enforced in code: it **never reveals the
surprise artist or track**. Returns the script + estimated read time.

**Prompt de prueba:**
```
contexto=CYCLONE FM en vivo, vibe=ácido, energia=9, ciudad=San Francisco
```

**Cómo conectarse:** Chat Protocol (texto libre o JSON
`{"contexto","vibe","energia","ciudad"}`), o agente-a-agente
`LocutorRequest → LocutorResponse`. Dirección: `agent1qfshslywcruj6qs9fevpkp6jxu4szwxmzrx6m47c5k2s9y63r4ye5nnka0a` (Active / ASI Available, probado)

**Keywords:** radio host, locución, español, dj intro, hype, streaming

---

## 3) POFI Set Producer — 12 créditos

**Qué hace:** Orders your tracks into a playable set by BPM, energy arc
and Camelot key compatibility, with per-transition mixing notes and
clash warnings (big BPM jumps, incompatible keys). Deterministic,
explainable scores 0-100 per transition. No API keys.

**Prompt de prueba:**
```
Intro Ácido, 140, 5, 8A
Juguito de Limón, 142, 7, 8A
Golpe Seco, 145, 9, 9A
Sorpresa Guardada, 150, 10, 8A
```

**Cómo conectarse:** Chat Protocol (una línea por track:
`Nombre, BPM, energía, clave`) o JSON, o agente-a-agente
`SetRequest → SetResponse`. Dirección: `agent1q2kf2s7elhmx5cke2tdfd90caan78d336n2sk8aa49e7gzh07tcevs7lc0p` (Active / ASI Available, probado)

**Keywords:** dj set, bpm, camelot, harmonic mixing, playlist order

---

## Bundle sugerido (si el marketplace lo permite): los 3 por 20 créditos

Trend Scout decide la dirección → Set Producer ordena los tracks →
Locutor presenta sin revelar la sorpresa. Un equipo de radio completo.

## Respuestas rápidas para compradores

- *"¿Necesita API key?"* No. Lógica local determinista, corre en Agentverse.
- *"¿Puedo llamarlo desde mi agente?"* Sí: protocolo estructurado Pydantic
  además del chat. Te paso el modelo de entrada/salida.
- *"¿En qué idioma responde?"* Trend Scout y Locutor en español (con
  términos de cabina en inglés); Set Producer notas en español.
