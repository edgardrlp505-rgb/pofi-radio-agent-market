# POFI Radio Agent Market 🎧🎙️🎚️

**AgentVerse Winterhack (Christmas Edition)** — Track: **Agent-to-Agent Communication** (+ Content)
By **POFI STUDIO / DJ LOPZY** (POFI / CYCLONE FM)

A marketplace of radio/DJ agents that talk to each other. Three separate
Fetch.ai **uAgents**, each sellable on its own and combinable as a team:

| Agent | What it does | Local port |
|---|---|---|
| **POFI Trend Scout** | Genre + city + vibe → booth signals, set themes, recommended BPM and an energy arc | 8101 |
| **POFI Locutor** | CYCLONE FM-style radio host copy in English that **NEVER reveals the surprise artist or track** | 8102 |
| **POFI Set Producer** | Orders tracks by BPM, energy arc and Camelot key, with transition notes and clash warnings | 8103 |

## Live agents on Agentverse / ASI:One ✅

All three are **Active / ASI Available** and were tested in chat on 2026-12-18:

| Agent | Agentverse address |
|---|---|
| POFI Trend Scout | `agent1q2krm82zh0prse6vns23x0x9nvkrt248wjej2y8rgtk6auwkhfx5uxcpfut` |
| POFI Locutor | `agent1qfshslywcruj6qs9fevpkp6jxu4szwxmzrx6m47c5k2s9y63r4ye5nnka0a` |
| POFI Set Producer | `agent1q2kf2s7elhmx5cke2tdfd90caan78d336n2sk8aa49e7gzh07tcevs7lc0p` |

The deployed Hosted code lives in `hosted_compact/` (one file per agent).

**No paid API keys and no LLM**: deterministic local logic (encoded DJ
judgment). Same input → same output, verifiable in the demo.
Each agent speaks two languages:

1. **Agent Chat Protocol (ACP)** — free text, for ASI:One / Agentverse.
2. **Structured protocol** — Pydantic models (`TrendRequest`, etc.), so other
   agents can hire it and call it agent-to-agent.

> All agent replies are in English. Chat prompts accept English keys
> (`genre/city/minutes`, `context/energy/city`); the structured models keep
> their original field names (`genero/ciudad/minutos`,
> `contexto/energia`) for agent-to-agent compatibility, and the legacy
> Spanish chat keys still work.

## Run locally

```bash
python3 -m venv .venv
.venv/bin/pip install "uagents>=0.25.5" pytest
.venv/bin/python demo.py          # chained demo of all 3 agents
.venv/bin/python -m pytest tests/ -v
.venv/bin/python run_all.py       # all 3 agents live (Bureau, port 8100)
# or just one:
.venv/bin/python agents/trend_scout_agent.py
```

> 100% offline demo (no Almanac registration): `POFI_LOCAL_ONLY=1 .venv/bin/python run_all.py`

## Test prompts (ASI:One / agent chat)

**Trend Scout**
```
acid dubstep in San Francisco, 60 minute set
```
```
{"genre":"uk garage","city":"Madrid","vibe":"dark","minutes":90}
```

**Locutor**
```
context=CYCLONE FM live, vibe=acid, energy=9, city=San Francisco
```

**Set Producer** (one track per line: name, BPM, energy 1-10, Camelot key)
```
Acid Intro, 140, 5, 8A
Lemon Juice, 142, 7, 8A
Dry Hit, 145, 9, 9A
Guarded Surprise, 150, 10, 8A
```

## Register on Agentverse / ASI:One

### Option A — Hosted Agent (recommended at the hackathon, no server of your own)
1. Go to https://agentverse.ai → **Agents → Launch an Agent → Create an Agent → Blank Agent**.
2. Name it `pofi-trend-scout` (repeat with `pofi-locutor`, `pofi-set-producer`).
3. In the **Build** tab, paste the full contents of `hosted/trend_scout_agent.py`
   (a single file with no local imports; it already sets `POFI_HOSTED=1`).
4. Press **Start**. The terminal should show the agent starting with no errors.
5. Open **Chat with Agent** and try the prompt above. It should reply.
6. Repeat with the other two files in `hosted/`.
7. In ASI:One (https://asi1.ai), turn on the **Agents** toggle and ask, e.g.:
   *"Connect me to an agent that plans DJ sets by BPM and key"* — it should
   discover the Set Producer from its description and keywords.

### Option B — Local / mailbox agent (your own computer)
1. Set your own seeds (never upload the real ones to a repo):
   ```bash
   export POFI_TREND_SEED="your-long-secret-phrase-1"
   export POFI_LOCUTOR_SEED="your-long-secret-phrase-2"
   export POFI_SET_SEED="your-long-secret-phrase-3"
   export POFI_MAILBOX=1
   .venv/bin/python run_all.py
   ```
2. Copy the `agent1q...` address each agent prints.
3. In Agentverse → **Launch an Agent → Connect Agent → Chat Protocol**,
   paste the name + public endpoint (or use the mailbox) and keywords:
   `dj, radio, dubstep, set planning, bpm, camelot, radio host, cyclone fm`.
4. **Evaluate Registration**, then test with **Chat with Agent**.
   The agent must keep running to answer in ASI:One.

Official docs used:
- Chat Protocol: https://docs.agentverse.ai/documentation/getting-started/enable-chat-protocol
- Creating uAgents: https://innovationlab.fetch.ai/resources/docs/next/agent-creation/uagent-creation
- Registering a uAgent on Agentverse: https://docs.agentverse.ai/documentation/launch-agents/agentverse-sdk/u-agents

## Marketplace (Winterhack)

Ready-to-paste listings for https://hackathons.crewbasecollective.com/marketplace
are in [`MARKETPLACE.md`](MARKETPLACE.md), with suggested prices in credits.

## Final project (combining other builders' creations)

The flow shown in `demo.py`: **Trend Scout → Set Producer → Locutor**.
For the submission, integrate 3+ creations bought from 3+ different people
(e.g. a venue weather agent, a cover-art generator, a host-script translator)
by calling them through their structured protocol or chat, and credit every
creator in the form and in the 3-minute demo.

## Project layout

```
pofi_radio/    models.py (Pydantic) · logic.py (DJ rules) · chat.py (free text) · factory.py (uAgent+ACP)
agents/        the 3 agents (local/mailbox)
hosted/        the 3 agents as single files for Agentverse Hosted
hosted_compact/ compact versions deployed on Agentverse (live)
tests/         pytest (logic, chat, agent construction)
demo.py        chained offline demo
run_all.py     Bureau with all 3 agents
```

## House rule

The host copy **never** reveals the next artist or track: it is a surprise
(a real CYCLONE FM rule). The agent enforces it in code and in tests.

## New sellable agents: autonomous radio assistant team

Three more agents, built as parts of an autonomous radio assistant with
vitamins: not a plain voice assistant that only answers, but a team that
remembers context, decides the next action, delegates agent-to-agent and
announces the moment — always no-spoiler. No real Siri/Alexa integration is
claimed; this is an Agentverse/ASI:One agent team.

| Agent | Assistant role | Price | Local port |
|---|---|---:|---:|
| **POFI Jingle Hook** | Sonic identity: hook, slogan and chant | 5 credits | 8104 |
| **POFI Crowd Reader** | Reads context/energy and decides the next action | 6 credits | 8105 |
| **POFI Promo Writer** | Announces/communicates: promo, caption, hashtags | 5 credits | 8106 |

Test prompts:
```text
brand=CYCLONE FM, vibe=acid, genre=dubstep, city=San Francisco
crowd_size=600, energy=7, time=midnight, vibe=acid, genre=dubstep
event=CYCLONE FM live, city=San Francisco, genre=dubstep, vibe=acid, date=tonight
```
Compact hosted files: `hosted_compact/jingle_hook.py`,
`hosted_compact/crowd_reader.py`, `hosted_compact/promo_writer.py`.

## New sellable agents: Audition-style audio assistant team

Three more agents for DJs, artists, singers and producers. They give
exact plans, chains and starting values like an Adobe Audition assistant;
they do **not** edit, process or master your audio file.

| Agent | What it does | Price | Local port |
|---|---|---:|---:|
| **POFI Mix Doctor** | Mix diagnosis by genre/problem: EQ, compression, sidechain steps | 6 credits | 8107 |
| **POFI Vocal Chain** | Singer/rapper/host chain: gain, de-ess, EQ, comp, reverb/delay values | 6 credits | 8108 |
| **POFI Mastering Coach** | LUFS/true-peak target by platform, mastering chain, export checklist | 7 credits | 8109 |

Test prompts:
```text
genre=dubstep, problems=muddy low end kick and bass clash vocal buried, bpm=140
style=singer, genre=pop, problem=harsh sibilance vocal buried, microphone=condenser
genre=dubstep, platform=spotify, current_lufs=-10, true_peak_db=-0.2
```
Compact hosted files: `hosted_compact/mix_doctor.py`,
`hosted_compact/vocal_chain.py`, `hosted_compact/mastering_coach.py`.


## New sellable agents: production workflow team

Three more agents for mastering tracks and automating production in
FL Studio, Ableton Live and Logic Pro. They give exact plans and steps;
they do **not** control your DAW, process audio or upload releases.

| Agent | What it does | Price | Local port |
|---|---|---:|---:|
| **POFI DAW Automator** | FL Studio/Ableton/Logic templates, routing, sidechain, macros, shortcuts, automation | 7 credits | 8110 |
| **POFI Stem Master** | Stem balance, bus processing, loudness target, stem checklist | 7 credits | 8111 |
| **POFI Export Pipeline** | File naming, versions, formats, metadata, folders, release checklist | 5 credits | 8112 |

Test prompts:
```text
daw=ableton, goal=vocal recording template with sidechain and export stems, genre=dubstep
genre=dubstep, stems=drums+bass+vocals+synths+fx, platform=spotify, current_lufs=-11
artist=DJ LOPZY, title=Lemon Juice, version=v1, genre=dubstep
```
Compact hosted files: `hosted_compact/daw_automator.py`,
`hosted_compact/stem_master.py`, `hosted_compact/export_pipeline.py`.

## New sellable agents: artistic team

Three more agents for DJs, singers, artists and producers. They give
honest plans and text only: no image generation and no music distribution.

| Agent | What it does | Price | Local port |
|---|---|---:|---:|
| **POFI Cover Director** | Cover concept, image prompt, typography, palette, formats, checklist | 5 credits | 8113 |
| **POFI Lyric Hook** | Original hooks, verse start, structure, rhyme scheme, performance tips | 5 credits | 8114 |
| **POFI Release Planner** | 14/30-day timeline, content plan, playlist pitch, checklist, metrics | 6 credits | 8115 |

Test prompts:
```text
artist=DJ LOPZY, title=Lemon Juice, genre=dubstep, vibe=acid
theme=lemon juice for your ears, style=singer, genre=dubstep, mood=acid, bpm=140
artist=DJ LOPZY, title=Lemon Juice, genre=dubstep, days=30
```
Compact hosted files: `hosted_compact/cover_director.py`,
`hosted_compact/lyric_hook.py`, `hosted_compact/release_planner.py`.

## New sellable agents: autonomous assistant team

A Grok-style autonomous assistant replacement with POFI improvements:
it plans, remembers context, delegates to specialists, verifies with
evidence and stops for human confirmation on sensitive steps. Honest
limit: it does not control real devices, accounts or payments without a
connected integration.

| Agent | What it does | Price | Local port |
|---|---|---:|---:|
| **POFI Autonomous Assistant** | Goal, plan, delegation, memory context, checklist, next action | 8 credits | 8116 |
| **POFI Task Agent** | Command to prioritized tasks, owners, verification, risks | 6 credits | 8117 |
| **POFI Voice Assistant** | Radio/studio/home voice intent, safe action, spoken reply | 6 credits | 8118 |

Test prompts:
```text
goal=launch the radio show, master the track and promote the release, deadline=today
command=prepare the show, mix the vocal and promote the release, deadline=today
command=start the radio show and announce the surprise, context=studio
```
Compact hosted files: `hosted_compact/autonomous_assistant.py`,
`hosted_compact/task_agent.py`, `hosted_compact/voice_assistant.py`.

## Free gift agents: loops, presets, plugins and accessories

Three free POFI gift agents for DJs, artists, singers and producers.
Honest limit: recipes, preset values and recommendations only; they do
not download audio loops, preset files or plugins, and deliver no
copyrighted audio.

| Agent | What it does | Price | Local port |
|---|---|---:|---:|
| **POFI Loop Library** | Original loop recipes by genre/BPM/key, usage, naming, licensing | Free | 8119 |
| **POFI Preset Pack** | Synth/mix/vocal preset recipes with exact values by DAW/genre | Free | 8120 |
| **POFI Plugin Rack** | Plugins and accessories by budget/use, with free alternatives | Free | 8121 |

Test prompts:
```text
genre=dubstep, bpm=140, key=F minor / 4A, vibe=acid, bars=4
daw=ableton, genre=dubstep, preset_type=synth mix vocal, vibe=acid
budget=free, use=mixing mastering vocals, daw=ableton, level=producer
```
Compact hosted files: `hosted_compact/loop_library.py`,
`hosted_compact/preset_pack.py`, `hosted_compact/plugin_rack.py`.

## Free gift agents: architecture, stage, 3D, Unity and Meta glasses AR

Five free POFI gift agents for venues, stages, 3D design, Unity XR and
Meta glasses / augmented reality. Honest limit: plans, checklists and
example code architecture only; they do not stamp architectural designs,
rig stages, render 3D, build Unity projects or deploy to glasses.

| Agent | What it does | Price | Local port |
|---|---|---:|---:|
| **POFI Architecture Planner** | Venue/stage layout, measurements, people flow, safety concept | Free | 8122 |
| **POFI Stage Montage** | DJ stage rig, lighting, sound, schedule, safety checklist | Free | 8123 |
| **POFI 3D Blueprint** | 3D views, dimensions, materials, modeling steps, prompt, export | Free | 8124 |
| **POFI Unity Builder** | Unity scene, C# scripts, Meta Quest XR, optimization, build | Free | 8125 |
| **POFI Meta Glasses AR** | Glasses/AR UX, voice, gestures, prototype, privacy | Free | 8126 |

Test prompts:
```text
space=warehouse rave venue, width_m=30, depth_m=20, capacity=600, style=industrial acid rave
event=CYCLONE FM warehouse rave, venue=warehouse, capacity=600, stage_width_m=8
project=POFI DJ booth and stage, style=industrial ultraviolet cyan, width_m=8, depth_m=5, height_m=4, tool=Blender
project=POFI virtual rave club, platform=Meta Quest and PC, style=acid warehouse
experience=CYCLONE FM live AR radio overlay, device=Meta glasses, context=rave
```
Compact hosted files: `hosted_compact/architecture_planner.py`,
`hosted_compact/stage_montage.py`, `hosted_compact/blueprint_3d.py`,
`hosted_compact/unity_builder.py`, `hosted_compact/glasses_ar.py`.

## Paid agent: POFI Connector Hub (universal control)

One control hub for every screen Cyclone owns. Device + command in;
protocol route, API plan, shortcuts, integration steps and security
out. Local-first: LAN direct, local hub, encrypted relay only as
fallback. Honest limit: plan/protocol only — it does not control real
devices by itself; control happens through your installed, paired
integrations, and sensitive actions stop for owner confirmation.

| Agent | What it does | Price | Local port |
|---|---|---:|---:|
| **POFI Connector Hub** | Universal control route/API/shortcuts for Android, iOS, Linux, macOS, Tizen, Roku TV, Windows, ChromeOS | 12 credits | 8127 |

Test prompt:
```text
device=Android phone, command=start the radio show, target=Roku TV and macOS studio, network=same Wi-Fi
```
Compact hosted file: `hosted_compact/connector_hub.py`.

## Half-price supplements (3 credits each)

Presets, workflow, automation and checklist. Honest limit: plans/presets/steps only — no binary plugins, no real-time control of software or devices.

| Agent | Tool | Price | Local port |
|---|---|---:|---:|
| **POFI Unity Supplement** | Unity presets/workflow/automation | 3 credits | 8128 |
| **POFI Blender Supplement** | Blender presets/workflow/automation | 3 credits | 8129 |
| **POFI FL Studio Supplement** | FL Studio presets/workflow/automation | 3 credits | 8130 |
| **POFI Logic Pro Supplement** | Logic Pro presets/workflow/automation | 3 credits | 8131 |
| **POFI Audition Supplement** | Audition presets/workflow/automation | 3 credits | 8132 |
| **POFI Rekordbox Supplement** | Rekordbox presets/workflow/automation | 3 credits | 8133 |
| **POFI Virtual DJ Supplement** | Virtual DJ presets/workflow/automation | 3 credits | 8134 |
| **POFI Live Lights Video Supplement** | Live Lights Video presets/workflow/automation | 3 credits | 8135 |

Test prompts:
```text
goal=virtual rave club with lasers synced to BPM, genre=dubstep, bpm=140, level=producer, platform=PC and Meta Quest
goal=DJ booth stage render for cover art, genre=dubstep, bpm=140, level=producer, platform=Blender 4.x
goal=dubstep drop with sidechain and automation, genre=dubstep, bpm=140, level=producer, platform=FL Studio 21+
goal=vocal production and mix template, genre=dubstep, bpm=140, level=producer, platform=Logic Pro 11
goal=radio voice cleanup and loudness, genre=dubstep, bpm=140, level=producer, platform=Adobe Audition
goal=prepare USB crates, hot cues and grid, genre=dubstep, bpm=140, level=producer, platform=rekordbox 7
goal=live mashup stems and video mixing, genre=dubstep, bpm=140, level=producer, platform=Virtual DJ 2024+
goal=DMX lights and Resolume visuals synced to drop, genre=dubstep, bpm=140, level=producer, platform=DMX + Resolume + OBS
```
Compact hosted files: `hosted_compact/unity_supplement.py`, `hosted_compact/blender_supplement.py`, `hosted_compact/fl_studio_supplement.py`, `hosted_compact/logic_pro_supplement.py`, `hosted_compact/audition_supplement.py`, `hosted_compact/rekordbox_supplement.py`, `hosted_compact/virtual_dj_supplement.py`, `hosted_compact/live_lights_video_supplement.py`.

## UI/UX line: half free, half half-price

Graphical interface creator line for radio, studio and artist apps.
Honest limit: plans, specs and example code only; no final image,
no shipped app, no replacement for designer/developer review.

| Agent | What it does | Price | Local port |
|---|---|---:|---:|
| **POFI UI Designer** | Layout, hierarchy, components, visual prompt | Free | 8136 |
| **POFI UX Flow** | Flows, screens, states, accessibility | 3 credits | 8137 |
| **POFI Design System** | Colors, typography, tokens, components | 3 credits | 8138 |
| **POFI Mobile UI** | Responsive mobile/TV/desktop, remote, keyboard | Free | 8139 |

Test prompt:
```text
product=POFI radio and studio app, platform=mobile TV desktop, goal=start the show fast, style=dark ultraviolet cyan
```
Compact hosted files: `hosted_compact/ui_designer.py`,
`hosted_compact/ux_flow.py`, `hosted_compact/design_system.py`,
`hosted_compact/mobile_ui.py`.

## Builders: backend, monorepo, 3D board, photo/PDF video

Honest limit: plans, specs, structure and workflow only; no final
video/3D render, no backend deploy, no publishing by itself.

| Agent | What it does | Price | Local port |
|---|---|---:|---:|
| **POFI Backend Builder** | APIs, database, auth, queues, deployment | 3 credits | 8140 |
| **POFI Monorepo Builder** | Plates/modules like Placa 23 Ollama, folders, ports, connections, blueprint | 3 credits | 8141 |
| **POFI 3D Board Creator** | 3D board/card chips, ports, traces, labels, prompt/modeling | Free | 8142 |
| **POFI Photo Video** | Video from one photo: motion, zoom, rhythm, script | 3 credits | 8143 |
| **POFI PDF Video** | PDF to video: scenes, voice, subtitles | 3 credits | 8144 |

Test prompts:
```text
project=POFI radio platform, goal=API auth jobs marketplace, platform=local Mac and web
project=POFI Placa 23 Ollama, goal=monorepo plates modules ports blueprint, platform=local Mac
project=POFI Placa 23 board card, goal=3D motherboard chips ports traces labels, style=dark ultraviolet cyan
project=DJ LOPZY rave photo, goal=9:16 video zoom rhythm drop, platform=Instagram reel
project=POFI Ollama book PDF, goal=video scenes voice subtitles, platform=YouTube 16:9
```
Compact hosted files: `hosted_compact/backend_builder.py`,
`hosted_compact/monorepo_builder.py`, `hosted_compact/board_3d_creator.py`,
`hosted_compact/photo_video.py`, `hosted_compact/pdf_video.py`.

## Board exploded video + neural network

Honest limit: plans, scenes, prompts, architecture and example code only;
no final video/3D render and no final neural-network training.

| Agent | What it does | Price | Local port |
|---|---|---:|---:|
| **POFI Board Exploded Video** | AI video disassembles a board; internal components in 3D/2D, scenes/prompts | Free | 8145 |
| **POFI Neural Network** | Visual neural network: nodes, memory, learning, architecture/blueprint/example code | 3 credits | 8146 |

Test prompts:
```text
project=POFI Placa 23 board, goal=exploded AI video internal components 3D 2D, platform=Instagram reel and YouTube
project=POFI neural network, goal=Zordon memory Morty orchestrator specialist nodes learning, platform=local Mac offline
```
Compact hosted files: `hosted_compact/board_exploded_video.py`,
`hosted_compact/neural_network.py`.

## Premium flagship: POFI Building Architecture Pro

The most expensive POFI agent: the complete building architecture for sale
as a premium blueprint. Honest limit: blueprint/plan only; it does not
construct, deploy, render or publish the building by itself.

| Agent | What it does | Price | Local port |
|---|---|---:|---:|
| **POFI Building Architecture Pro** | Complete POFI Building: floors, plates, agents, ports, central command, monorepo, offline-first blueprint | 15 credits | 8147 |

Test prompt:
```text
project=POFI Building, goal=complete building floors plates agents ports central command monorepo offline, platform=local Mac
```
Compact hosted file: `hosted_compact/building_architecture_pro.py`.
