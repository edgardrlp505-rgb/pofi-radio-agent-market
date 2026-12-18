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

---

## 7) POFI Mix Doctor — 6 credits

**What it does:** Audition-style mix assistant for DJs and producers.
Genre + problems + BPM in; diagnosis, exact EQ cuts, compression settings,
sidechain timing and a mix checklist out. It gives a plan with starting
values; it does not edit your audio. Deterministic, no API keys.

**Test prompt:** `genre=dubstep, problems=muddy low end kick and bass clash vocal buried, bpm=140`

**How to connect:** Chat Protocol or agent-to-agent `MixRequest → MixResponse`.

**Keywords:** mixing, eq, compression, sidechain, dj, producer, audition alternative

## 8) POFI Vocal Chain — 6 credits

**What it does:** Vocal chain assistant for singers, rappers and hosts.
Style + genre + problem in; gain staging, cleanup EQ, de-esser band,
two-stage compression, presence, saturation and reverb/delay sends with
exact values out. Plan only, no audio processing. Deterministic, no API keys.

**Test prompt:** `style=singer, genre=pop, problem=harsh sibilance vocal buried, microphone=condenser`

**How to connect:** Chat Protocol or agent-to-agent `VocalRequest → VocalResponse`.

**Keywords:** vocal chain, singer, rapper, de-esser, reverb, delay, audition alternative

## 9) POFI Mastering Coach — 7 credits

**What it does:** Mastering coach for DJs, artists and producers. Genre +
platform + current LUFS/true peak in; target LUFS, true-peak ceiling,
mastering chain, export checklist and loudness warnings out. Plan only,
it does not master your file. Deterministic, no API keys.

**Test prompt:** `genre=dubstep, platform=spotify, current_lufs=-10, true_peak_db=-0.2`

**How to connect:** Chat Protocol or agent-to-agent `MasterRequest → MasterResponse`.

**Keywords:** mastering, lufs, true peak, loudness, spotify, dj, producer


## 10) POFI DAW Automator — 7 credits

**What it does:** DAW automation assistant for FL Studio, Ableton Live
and Logic Pro. DAW + goal + genre in; template layout, routing, sidechain
settings, macros, shortcuts and automation steps out. Exact plan only,
it does not control your DAW. Deterministic, no API keys.

**Test prompt:** `daw=ableton, goal=vocal recording template with sidechain and export stems, genre=dubstep`

**How to connect:** Chat Protocol or agent-to-agent `DawRequest → DawResponse`.

**Keywords:** daw, fl studio, ableton, logic pro, automation, template, sidechain, producer

## 11) POFI Stem Master — 7 credits

**What it does:** Stem mastering assistant for DJs, artists and producers.
Genre + stems + platform + current LUFS in; per-stem balance values, bus
processing, loudness target, warnings and checklist out. Plan only, it
does not process audio. Deterministic, no API keys.

**Test prompt:** `genre=dubstep, stems=drums+bass+vocals+synths+fx, platform=spotify, current_lufs=-11`

**How to connect:** Chat Protocol or agent-to-agent `StemRequest → StemResponse`.

**Keywords:** stems, stem mastering, mastering, lufs, loudness, dj, producer

## 12) POFI Export Pipeline — 5 credits

**What it does:** Export and release pipeline assistant. Artist + title +
version + platforms in; exact file names, formats, metadata, folder
structure and release checklist out for streaming and DJ pools. Plan
only, it does not export or upload. Deterministic, no API keys.

**Test prompt:** `artist=DJ LOPZY, title=Lemon Juice, version=v1, genre=dubstep`

**How to connect:** Chat Protocol or agent-to-agent `ExportRequest → ExportResponse`.

**Keywords:** export, release, metadata, spotify, dj pool, wav, versioning, producer

## 13) POFI Cover Director — 5 credits

**What it does:** Cover art director for DJs, singers and producers.
Artist + title + genre + vibe in; concept, ready-to-paste image prompt,
typography rules, color palette, export formats and checklist out.
Direction only, it does not generate the image. Deterministic, no API keys.

**Test prompt:** `artist=DJ LOPZY, title=Lemon Juice, genre=dubstep, vibe=acid`

**How to connect:** Chat Protocol or agent-to-agent `CoverRequest → CoverResponse`.

**Keywords:** cover art, album cover, art direction, typography, dj, artist

## 14) POFI Lyric Hook — 5 credits

**What it does:** Lyric hook writer for singers, rappers, DJs and hosts.
Theme + style + genre + mood + BPM in; original hook lines, verse start,
song structure, rhyme scheme and performance tips out. Text only.
Deterministic, no API keys.

**Test prompt:** `theme=lemon juice for your ears, style=singer, genre=dubstep, mood=acid, bpm=140`

**How to connect:** Chat Protocol or agent-to-agent `LyricRequest → LyricResponse`.

**Keywords:** lyrics, hook, songwriting, singer, rapper, dj chant

## 15) POFI Release Planner — 6 credits

**What it does:** Release planner for artists, DJs and producers.
Artist + title + genre + 14/30 days in; dated timeline, content plan,
playlist pitch text, checklist and metrics out. Plan only, it does not
distribute your music. Deterministic, no API keys.

**Test prompt:** `artist=DJ LOPZY, title=Lemon Juice, genre=dubstep, days=30`

**How to connect:** Chat Protocol or agent-to-agent `ReleaseRequest → ReleaseResponse`.

**Keywords:** release plan, music marketing, playlist pitch, artist, dj, producer

## 16) POFI Autonomous Assistant — 8 credits

**What it does:** Autonomous assistant brain with improvements. Goal +
context + constraints in; plan, specialist delegation, memory context,
checklist and next action out. Sensitive steps require human
confirmation. It does not control real devices or accounts without a
connected integration. Deterministic, no API keys.

**Test prompt:** `goal=launch the radio show, master the track and promote the release, deadline=today`

**How to connect:** Chat Protocol or agent-to-agent `AssistantRequest → AssistantResponse`.

**Keywords:** autonomous assistant, agent orchestration, planning, delegation, memory, pofi

## 17) POFI Task Agent — 6 credits

**What it does:** Turns a command into prioritized tasks with owners,
verification evidence and risks. Planning protocol only; execution
through connected agents/tools. Deterministic, no API keys.

**Test prompt:** `command=prepare the show, mix the vocal and promote the release, deadline=today`

**How to connect:** Chat Protocol or agent-to-agent `TaskRequest → TaskResponse`.

**Keywords:** task agent, planning, priorities, verification, workflow, pofi

## 18) POFI Voice Assistant — 6 credits

**What it does:** Voice-command brain for radio, studio and home:
intent, safe delegated action, spoken reply and explicit confirmation
for sensitive actions. Does not control real devices without a
connected integration. Deterministic, no API keys.

**Test prompt:** `command=start the radio show and announce the surprise, context=studio`

**How to connect:** Chat Protocol or agent-to-agent `VoiceRequest → VoiceResponse`.

**Keywords:** voice assistant, radio assistant, studio assistant, smart home, safety, pofi

## 19) POFI Loop Library — Free

**What it does:** Free gift loop library recipes for DJs and producers.
Genre + BPM + key + vibe + bars in; original drum/bass/synth/FX loop
recipes, usage steps, file naming and licensing notes out. No audio
files and no copyrighted loops are delivered. Deterministic, no API keys.

**Test prompt:** `genre=dubstep, bpm=140, key=F minor / 4A, vibe=acid, bars=4`

**How to connect:** Chat Protocol or agent-to-agent `LoopRequest → LoopResponse`.

**Keywords:** free loops, loop recipes, dj, producer, bpm, camelot, sample free

## 20) POFI Preset Pack — Free

**What it does:** Free gift preset recipes for synth, mix and vocal
chains by DAW and genre, with exact starting values, routing and tweaks.
No preset files are downloaded. Deterministic, no API keys.

**Test prompt:** `daw=ableton, genre=dubstep, preset_type=synth mix vocal, vibe=acid`

**How to connect:** Chat Protocol or agent-to-agent `PresetRequest → PresetResponse`.

**Keywords:** free presets, synth preset, vocal preset, mix preset, ableton, fl studio, logic

## 21) POFI Plugin Rack — Free

**What it does:** Free gift plugin and accessory recommendations by
budget and use, with free alternatives and a buying order for DJs,
artists, singers and producers. No plugins or files are downloaded.
Deterministic, no API keys.

**Test prompt:** `budget=free, use=mixing mastering vocals, daw=ableton, level=producer`

**How to connect:** Chat Protocol or agent-to-agent `PluginRequest → PluginResponse`.

**Keywords:** free plugins, plugin rack, accessories, mixing, mastering, producer, dj

## 22) POFI Architecture Planner — Free

**What it does:** Free gift architecture planner for venues, stages and
creative spaces. Space + purpose + width/depth + capacity in; concept,
layout, measurements, people flow and safety notes out. Planning only,
not a stamped architectural design. Deterministic, no API keys.

**Test prompt:** `space=warehouse rave venue, width_m=30, depth_m=20, capacity=600, style=industrial acid rave`

**How to connect:** Chat Protocol or agent-to-agent `ArchitectureRequest → ArchitectureResponse`.

**Keywords:** free architecture, venue design, stage layout, floor plan, capacity, pofi

## 23) POFI Stage Montage — Free

**What it does:** Free gift stage montage planner for DJ events and
shows. Event + venue + capacity + stage width in; rig, lighting, sound,
schedule and safety checklist out. Qualified professionals must rig,
wire and operate lasers. Deterministic, no API keys.

**Test prompt:** `event=CYCLONE FM warehouse rave, venue=warehouse, capacity=600, stage_width_m=8`

**How to connect:** Chat Protocol or agent-to-agent `StageRequest → StageResponse`.

**Keywords:** free stage design, stage montage, rigging plan, lighting, sound, dj event

## 24) POFI 3D Blueprint — Free

**What it does:** Free gift 3D blueprint and design planner. Project +
style + dimensions + tool in; views, dimensions, materials, modeling
steps, model prompt and export checklist out. Plan only, no rendering.
Deterministic, no API keys.

**Test prompt:** `project=POFI DJ booth and stage, style=industrial ultraviolet cyan, width_m=8, depth_m=5, height_m=4, tool=Blender`

**How to connect:** Chat Protocol or agent-to-agent `BlueprintRequest → BlueprintResponse`.

**Keywords:** free 3d blueprint, 3d design, blender, stage design, architecture, pofi

## 25) POFI Unity Builder — Free

**What it does:** Free gift Unity builder planner for virtual clubs,
games and XR. Project + platform + features in; scene plan, C# script
architecture, Meta Quest XR setup, optimization and build checklist
out. Plan only, no Unity build or deploy. Deterministic, no API keys.

**Test prompt:** `project=POFI virtual rave club, platform=Meta Quest and PC, style=acid warehouse`

**How to connect:** Chat Protocol or agent-to-agent `UnityRequest → UnityResponse`.

**Keywords:** free unity, unity xr, meta quest, virtual club, game design, pofi

## 26) POFI Meta Glasses AR — Free

**What it does:** Free gift Meta glasses and augmented-reality
experience planner. Experience + device + context in; concept, UX flow,
voice/gestures, prototype steps, privacy and safety out. Concept only,
no glasses deploy or camera access. Deterministic, no API keys.

**Test prompt:** `experience=CYCLONE FM live AR radio overlay, device=Meta glasses, context=rave`

**How to connect:** Chat Protocol or agent-to-agent `GlassesRequest → GlassesResponse`.

**Keywords:** free meta glasses, ar glasses, augmented reality, voice ux, prototype, pofi

## 27) POFI Connector Hub — 12 credits

**What it does:** Paid universal control hub for Android, iOS, Linux,
macOS, Samsung Tizen, Roku TV, Windows and ChromeOS. Device + command
in; protocol route (MQTT/REST/ECP/SmartThings/Shortcuts), API plan,
shortcuts, integration steps and security out. Local-first, pairing
codes, least-privilege tokens, sensitive actions stop for explicit
owner confirmation. Plan/protocol only: no real device control without
your installed, paired integration. Deterministic, no API keys.

**Test prompt:** `device=Android phone, command=start the radio show, target=Roku TV and macOS studio, network=same Wi-Fi`

**How to connect:** Chat Protocol or agent-to-agent `ConnectorRequest → ConnectorResponse`.

**Keywords:** connector hub, universal remote, android, ios, linux, macos, tizen, roku, windows, chromeos, pofi

## 28) POFI Unity Supplement — 3 credits (half price)

**What it does:** Half-price Unity supplement: presets with exact values, workflow, automation plan and checklist for DJs, producers, artists and live shows. Goal + genre + BPM + level in; ready-to-apply plan out. Honest limit: presets/steps only, no binary plugins and no real-time control of software or devices. Deterministic, no API keys.

**Test prompt:** `goal=virtual rave club with lasers synced to BPM, genre=dubstep, bpm=140, level=producer, platform=PC and Meta Quest`

**How to connect:** Chat Protocol or agent-to-agent `SupplementRequest → SupplementResponse`.

**Keywords:** unity supplement, unity presets, automation, dj producer, half price, pofi

## 29) POFI Blender Supplement — 3 credits (half price)

**What it does:** Half-price Blender supplement: presets with exact values, workflow, automation plan and checklist for DJs, producers, artists and live shows. Goal + genre + BPM + level in; ready-to-apply plan out. Honest limit: presets/steps only, no binary plugins and no real-time control of software or devices. Deterministic, no API keys.

**Test prompt:** `goal=DJ booth stage render for cover art, genre=dubstep, bpm=140, level=producer, platform=Blender 4.x`

**How to connect:** Chat Protocol or agent-to-agent `SupplementRequest → SupplementResponse`.

**Keywords:** blender supplement, blender presets, automation, dj producer, half price, pofi

## 30) POFI FL Studio Supplement — 3 credits (half price)

**What it does:** Half-price FL Studio supplement: presets with exact values, workflow, automation plan and checklist for DJs, producers, artists and live shows. Goal + genre + BPM + level in; ready-to-apply plan out. Honest limit: presets/steps only, no binary plugins and no real-time control of software or devices. Deterministic, no API keys.

**Test prompt:** `goal=dubstep drop with sidechain and automation, genre=dubstep, bpm=140, level=producer, platform=FL Studio 21+`

**How to connect:** Chat Protocol or agent-to-agent `SupplementRequest → SupplementResponse`.

**Keywords:** fl studio supplement, fl studio presets, automation, dj producer, half price, pofi

## 31) POFI Logic Pro Supplement — 3 credits (half price)

**What it does:** Half-price Logic Pro supplement: presets with exact values, workflow, automation plan and checklist for DJs, producers, artists and live shows. Goal + genre + BPM + level in; ready-to-apply plan out. Honest limit: presets/steps only, no binary plugins and no real-time control of software or devices. Deterministic, no API keys.

**Test prompt:** `goal=vocal production and mix template, genre=dubstep, bpm=140, level=producer, platform=Logic Pro 11`

**How to connect:** Chat Protocol or agent-to-agent `SupplementRequest → SupplementResponse`.

**Keywords:** logic pro supplement, logic pro presets, automation, dj producer, half price, pofi

## 32) POFI Audition Supplement — 3 credits (half price)

**What it does:** Half-price Audition supplement: presets with exact values, workflow, automation plan and checklist for DJs, producers, artists and live shows. Goal + genre + BPM + level in; ready-to-apply plan out. Honest limit: presets/steps only, no binary plugins and no real-time control of software or devices. Deterministic, no API keys.

**Test prompt:** `goal=radio voice cleanup and loudness, genre=dubstep, bpm=140, level=producer, platform=Adobe Audition`

**How to connect:** Chat Protocol or agent-to-agent `SupplementRequest → SupplementResponse`.

**Keywords:** audition supplement, audition presets, automation, dj producer, half price, pofi

## 33) POFI Rekordbox Supplement — 3 credits (half price)

**What it does:** Half-price Rekordbox supplement: presets with exact values, workflow, automation plan and checklist for DJs, producers, artists and live shows. Goal + genre + BPM + level in; ready-to-apply plan out. Honest limit: presets/steps only, no binary plugins and no real-time control of software or devices. Deterministic, no API keys.

**Test prompt:** `goal=prepare USB crates, hot cues and grid, genre=dubstep, bpm=140, level=producer, platform=rekordbox 7`

**How to connect:** Chat Protocol or agent-to-agent `SupplementRequest → SupplementResponse`.

**Keywords:** rekordbox supplement, rekordbox presets, automation, dj producer, half price, pofi

## 34) POFI Virtual DJ Supplement — 3 credits (half price)

**What it does:** Half-price Virtual DJ supplement: presets with exact values, workflow, automation plan and checklist for DJs, producers, artists and live shows. Goal + genre + BPM + level in; ready-to-apply plan out. Honest limit: presets/steps only, no binary plugins and no real-time control of software or devices. Deterministic, no API keys.

**Test prompt:** `goal=live mashup stems and video mixing, genre=dubstep, bpm=140, level=producer, platform=Virtual DJ 2024+`

**How to connect:** Chat Protocol or agent-to-agent `SupplementRequest → SupplementResponse`.

**Keywords:** virtual dj supplement, virtual dj presets, automation, dj producer, half price, pofi

## 35) POFI Live Lights Video Supplement — 3 credits (half price)

**What it does:** Half-price Live Lights Video supplement: presets with exact values, workflow, automation plan and checklist for DJs, producers, artists and live shows. Goal + genre + BPM + level in; ready-to-apply plan out. Honest limit: presets/steps only, no binary plugins and no real-time control of software or devices. Deterministic, no API keys.

**Test prompt:** `goal=DMX lights and Resolume visuals synced to drop, genre=dubstep, bpm=140, level=producer, platform=DMX + Resolume + OBS`

**How to connect:** Chat Protocol or agent-to-agent `SupplementRequest → SupplementResponse`.

**Keywords:** live lights video supplement, live lights video presets, automation, dj producer, half price, pofi

## 36) POFI UI Designer — FREE

**What it does:** Graphical interface / UI / UX agent: layout, hierarchy, components and visual prompt. Product + platform + goal + style in; layout, components, flow, tokens, example code and checklist out. Honest limit: plans/specs/example code only, no final image and no shipped app. Deterministic, no API keys.

**Test prompt:** `product=POFI radio and studio app, platform=mobile TV desktop, goal=start the show fast, style=dark ultraviolet cyan`

**How to connect:** Chat Protocol or agent-to-agent `UiRequest → UiResponse`.

**Keywords:** ui designer, ux, interface, design system, mobile ui, tv ui, pofi

## 37) POFI UX Flow — 3 credits (half price)

**What it does:** Graphical interface / UI / UX agent: flows, screens, states and accessibility. Product + platform + goal + style in; layout, components, flow, tokens, example code and checklist out. Honest limit: plans/specs/example code only, no final image and no shipped app. Deterministic, no API keys.

**Test prompt:** `product=POFI radio and studio app, platform=mobile TV desktop, goal=start the show fast, style=dark ultraviolet cyan`

**How to connect:** Chat Protocol or agent-to-agent `UiRequest → UiResponse`.

**Keywords:** ui designer, ux, interface, design system, mobile ui, tv ui, pofi

## 38) POFI Design System — 3 credits (half price)

**What it does:** Graphical interface / UI / UX agent: colors, typography, tokens and components. Product + platform + goal + style in; layout, components, flow, tokens, example code and checklist out. Honest limit: plans/specs/example code only, no final image and no shipped app. Deterministic, no API keys.

**Test prompt:** `product=POFI radio and studio app, platform=mobile TV desktop, goal=start the show fast, style=dark ultraviolet cyan`

**How to connect:** Chat Protocol or agent-to-agent `UiRequest → UiResponse`.

**Keywords:** ui designer, ux, interface, design system, mobile ui, tv ui, pofi

## 39) POFI Mobile UI — FREE

**What it does:** Graphical interface / UI / UX agent: responsive mobile, TV and desktop UI with remote and keyboard. Product + platform + goal + style in; layout, components, flow, tokens, example code and checklist out. Honest limit: plans/specs/example code only, no final image and no shipped app. Deterministic, no API keys.

**Test prompt:** `product=POFI radio and studio app, platform=mobile TV desktop, goal=start the show fast, style=dark ultraviolet cyan`

**How to connect:** Chat Protocol or agent-to-agent `UiRequest → UiResponse`.

**Keywords:** ui designer, ux, interface, design system, mobile ui, tv ui, pofi

## 40) POFI Backend Builder — 3 credits

**What it does:** Backend builder plan: APIs, database, auth, queues and deployment. Project + goal + platform in; architecture, structure, steps, specs and checklist out. Honest limit: plan/specs only, no deploy. Deterministic, no API keys.

**Test prompt:** `project=POFI radio platform, goal=API auth jobs marketplace, platform=local Mac and web`

**How to connect:** Chat Protocol or agent-to-agent `BuilderRequest → BuilderResponse`.

**Keywords:** backend, api, database, auth, queues, deployment, pofi

## 41) POFI Monorepo Builder — 3 credits

**What it does:** Monorepo builder like POFI Placa 23 Ollama: plates/modules, numbered folders, ports, connections and blueprint. Honest limit: structure/plan only. Deterministic, no API keys.

**Test prompt:** `project=POFI Placa 23 Ollama, goal=monorepo plates modules ports blueprint, platform=local Mac`

**How to connect:** Chat Protocol or agent-to-agent `BuilderRequest → BuilderResponse`.

**Keywords:** monorepo, placa 23, ollama, modules, blueprint, local ai, pofi

## 42) POFI 3D Board Creator — FREE

**What it does:** Free 3D board/card creator plan like the POFI engineering board: chips, ports, traces, labels, image prompt and modeling steps. Honest limit: no final 3D render. Deterministic, no API keys.

**Test prompt:** `project=POFI Placa 23 board card, goal=3D motherboard chips ports traces labels, style=dark ultraviolet cyan`

**How to connect:** Chat Protocol or agent-to-agent `BuilderRequest → BuilderResponse`.

**Keywords:** free 3d board, motherboard, pcb card, blueprint, blender, unity, pofi

## 43) POFI Photo Video — 3 credits

**What it does:** Photo-to-video plan: motion, zoom, parallax, rhythm cuts, script, captions and export specs. Honest limit: no final video render. Deterministic, no API keys.

**Test prompt:** `project=DJ LOPZY rave photo, goal=9:16 video zoom rhythm drop, platform=Instagram reel`

**How to connect:** Chat Protocol or agent-to-agent `BuilderRequest → BuilderResponse`.

**Keywords:** photo video, reel, motion, zoom, dj promo, pofi

## 44) POFI PDF Video — 3 credits

**What it does:** PDF-to-video plan: scenes, voice script, subtitles, highlights, chapters and export specs. Honest limit: no final video render or publishing. Deterministic, no API keys.

**Test prompt:** `project=POFI Ollama book PDF, goal=video scenes voice subtitles, platform=YouTube 16:9`

**How to connect:** Chat Protocol or agent-to-agent `BuilderRequest → BuilderResponse`.

**Keywords:** pdf video, document video, subtitles, voice, lesson, pofi

## 45) POFI Board Exploded Video — FREE

**What it does:** Free AI exploded-view video plan: disassemble a board/card, internal components float out in 3D and 2D, with scenes, labels, image/video prompts, camera/timing and export specs. Honest limit: plans/prompts only, no final render. Deterministic, no API keys.

**Test prompt:** `project=POFI Placa 23 board, goal=exploded AI video internal components 3D 2D, platform=Instagram reel and YouTube`

**How to connect:** Chat Protocol or agent-to-agent `BuilderRequest → BuilderResponse`.

**Keywords:** free exploded view, motherboard video, 3d board, 2d blueprint, components, pofi

## 46) POFI Neural Network — 3 credits

**What it does:** Visual neural network architecture: nodes, Zordon memory, Morty orchestrator, specialist agents, learning loop, blueprint, data contracts, example code and metrics. Honest limit: plans/specs/example code only, no final training. Deterministic, no API keys.

**Test prompt:** `project=POFI neural network, goal=Zordon memory Morty orchestrator specialist nodes learning, platform=local Mac offline`

**How to connect:** Chat Protocol or agent-to-agent `BuilderRequest → BuilderResponse`.

**Keywords:** neural network, zordon, morty, memory, learning, multi-agent, pofi

## 47) POFI Building Architecture Pro — 15 credits

**What it does:** Premium flagship blueprint of the complete POFI Building: floors, plates, agents, ports, central command (Cyclone authority, Morty orchestrator, Zordon memory, Rick security), monorepo structure and offline-first operation. Honest limit: blueprint/plan only, no construction or deploy by itself. Deterministic, no API keys.

**Test prompt:** `project=POFI Building, goal=complete building floors plates agents ports central command monorepo offline, platform=local Mac`

**How to connect:** Chat Protocol or agent-to-agent `BuilderRequest → BuilderResponse`.

**Keywords:** pofi building, architecture pro, blueprint, floors, plates, monorepo, offline, central command, premium
