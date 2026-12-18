# Crewbase submission fields — POFI Radio Agent Market

> **Estado honesto:** los 3 agentes están registrados en Agentverse,
> **Active / ASI Available** y probados en chat (2026-12-18). Quedan
> placeholders solo de compras, GitHub URL y demo URL; reemplázalos con el
> dato real verificado antes de enviar (deadline hoy 18:00 PST).
> Formulario: https://hackathons.crewbasecollective.com/h/14/submit

## Project title

```
POFI Radio Agent Market
```

## Tagline

```
Three Fetch.ai agents run a radio show — scout, produce, hire, host — and never spoil the surprise track.
```

## Description

```
Radio has one golden rule: never spoil the surprise song. POFI Radio Agent Market is a radio show run by three Fetch.ai uAgents that discover, delegate and hand off work agent-to-agent.

1) POFI Trend Scout takes a genre, city and vibe and returns booth signals, set themes, a recommended BPM range and an energy arc. Example: acid dubstep in San Francisco -> 138-150 BPM, clean mono sub-bass, short vocal chops, fake drops, energy 5 -> 6 -> 8 -> 7.

2) POFI Set Producer orders tracks by BPM, energy arc and Camelot key compatibility, with an explainable 0-100 score and a mixing note for every transition.

3) POFI Locutor (Host) writes natural radio hype in the CYCLONE FM style with one hard rule enforced in code and tests: it never reveals the surprise artist or track.

Each agent speaks the Agent Chat Protocol for ASI:One/Agentverse and a structured Pydantic protocol so other agents can hire it agent-to-agent. No paid API keys: deterministic local DJ logic, same input -> same output, 7/7 automated tests passing.

Marketplace integration (fill in only what was really bought and integrated): {{PURCHASE_1_NAME}} by {{PURCHASE_1_CREATOR}} feeds trend signals to the Scout; {{PURCHASE_2_NAME}} by {{PURCHASE_2_CREATOR}} adapts the host script EN/ES; {{PURCHASE_3_NAME}} by {{PURCHASE_3_CREATOR}} provides cover art/captions. Three creations, three different builders, credited here and in the demo. Thank you!

Built by Cyclone / DJ LOPZY (POFI / CYCLONE FM).
```

## Track (elegir uno)

```
Agent-to-Agent
```

> En el formulario Crewbase la opción se llama **Agent-to-Agent** (otras
> opciones: Agent Marketplace, Consumer Agents, Enterprise Agents, Creative
> Agents, Open Track). Ángulo secundario Content/Video solo en la descripción.

## Sponsor challenges (marcar solo los que apliquen de verdad)

- [x] Fetch.ai Best Use — 3 uAgents con Chat Protocol, registrados en Agentverse, Active / ASI Available.
- [x] Fetch.ai Most Popular Agent — Locutor a 5 créditos, prompt de prueba de 10 segundos.
- [ ] BAND Agent-to-Agent Communication — marcar **solo si** la sala BAND con los 3 agentes y handoffs por @mentions quedó funcionando y verificada.
- [ ] Best Skill in Finch — marcar **solo si** la skill "No-Spoiler Radio Host" quedó publicada en Finch (ojo: puede implicar wallet/firma; no firmar sin entender).
- [ ] Runware — marcar **solo si** se usó con key/créditos del evento (p. ej. portada del set). Sin key del evento, no marcar.

## Fetch.ai / Agentverse agent addresses (reales, Active / ASI Available)

```
Trend Scout:  agent1q2krm82zh0prse6vns23x0x9nvkrt248wjej2y8rgtk6auwkhfx5uxcpfut
Locutor:      agent1qfshslywcruj6qs9fevpkp6jxu4szwxmzrx6m47c5k2s9y63r4ye5nnka0a
Set Producer: agent1q2kf2s7elhmx5cke2tdfd90caan78d336n2sk8aa49e7gzh07tcevs7lc0p
```

## Marketplace purchases (vincular en la sección del formulario + texto de crédito)

```
1. {{PURCHASE_1_NAME}} by {{PURCHASE_1_CREATOR}} — {{PURCHASE_1_CREDITS}} credits — trend/search signals for Trend Scout
2. {{PURCHASE_2_NAME}} by {{PURCHASE_2_CREATOR}} — {{PURCHASE_2_CREDITS}} credits — EN/ES host-script adaptation
3. {{PURCHASE_3_NAME}} by {{PURCHASE_3_CREATOR}} — {{PURCHASE_3_CREDITS}} credits — cover art / captions
```

Regla a cumplir: **3+ creaciones de 3+ personas distintas** (la más estricta
de las dos versiones publicadas), integradas de verdad y acreditadas. Nada de
trades falsos, segundas cuentas ni comprarse a uno mismo.

## Demo video URL

```
{{DEMO_VIDEO_URL}}
```

Archivo local ya generado: `pofi-radio-demo.mp4` (2:21, 1280×720, H.264/AAC,
subtítulos EN quemados + pista mov_text). Falta subirlo a una URL pública
(YouTube/Vimeo/Drive público) y pegar el enlace. Si las compras se integran
después, actualizar la escena Marketplace con nombres reales y re-renderizar
con `demo_video/build_demo.py` antes de subir la versión final.

## GitHub repo URL

```
{{GITHUB_REPO_URL}}
```

Repo local listo para publicar: `pofi-radio-agent-market/` (git inicializado,
commit inicial, `.gitignore` sin `.venv`/`private_keys`/`.env`). Falta crear el
repo remoto y hacer push con la cuenta de Cyclone; no se subió nada todavía.

## Live URL (opcional)

```
https://agentverse.ai/agents/details/agent1qfshslywcruj6qs9fevpkp6jxu4szwxmzrx6m47c5k2s9y63r4ye5nnka0a/playground/chat
```

## Team members

```
Cyclone / DJ LOPZY (solo)
```

## Checklist antes de pulsar "Submit project"

- [x] 3 agentes registrados en Agentverse, Active / ASI Available, probados en chat.
- [x] 3 direcciones reales pegadas (sin placeholders).
- [ ] 3 compras reales de 3 creadores distintos, vinculadas y acreditadas con créditos pagados.
- [ ] Vídeo subido a URL pública y enlace probado en ventana privada.
- [ ] Repo público con README y enlace probado.
- [ ] Challenges marcados solo si se cumplieron de verdad (BAND/Finch/Runware).
- [ ] Enviar antes de las 18:00 PST (objetivo interno 17:30) y guardar captura de confirmación.
- [ ] Agentes en línea durante demos/juzgamiento 18:00–19:30.
