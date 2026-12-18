# Crewbase submission fields — POFI Radio Agent Market

> **Honest status:** all 3 agents are registered on Agentverse,
> **Active / ASI Available** and tested in chat (2026-12-18). Only the
> purchases, GitHub URL and demo URL placeholders remain; replace them with
> the real verified values before submitting (deadline today, 18:00 PST).
> Form: https://hackathons.crewbasecollective.com/h/14/submit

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

## Track (pick one)

```
Agent-to-Agent
```

> In the Crewbase form the option is called **Agent-to-Agent** (other
> options: Agent Marketplace, Consumer Agents, Enterprise Agents, Creative
> Agents, Open Track). The secondary Content/Video angle goes only in the
> description.

## Sponsor challenges (tick only the ones that truly apply)

- [x] Fetch.ai Best Use — 3 uAgents with Chat Protocol, registered on Agentverse, Active / ASI Available.
- [x] Fetch.ai Most Popular Agent — Locutor at 5 credits, 10-second test prompt.
- [ ] BAND Agent-to-Agent Communication — tick **only if** the BAND room with all 3 agents and @mention handoffs ended up working and verified.
- [ ] Best Skill in Finch — tick **only if** the "No-Spoiler Radio Host" skill was actually published on Finch (careful: it may involve a wallet/signature; do not sign anything you do not understand).
- [ ] Runware — tick **only if** it was used with an event key/credits (e.g. set cover art). No event key, do not tick.

## Fetch.ai / Agentverse agent addresses (real, Active / ASI Available)

```
Trend Scout:  agent1q2krm82zh0prse6vns23x0x9nvkrt248wjej2y8rgtk6auwkhfx5uxcpfut
Locutor:      agent1qfshslywcruj6qs9fevpkp6jxu4szwxmzrx6m47c5k2s9y63r4ye5nnka0a
Set Producer: agent1q2kf2s7elhmx5cke2tdfd90caan78d336n2sk8aa49e7gzh07tcevs7lc0p
```

## Marketplace purchases (link them in the form section + credit text)

```
1. {{PURCHASE_1_NAME}} by {{PURCHASE_1_CREATOR}} — {{PURCHASE_1_CREDITS}} credits — trend/search signals for Trend Scout
2. {{PURCHASE_2_NAME}} by {{PURCHASE_2_CREATOR}} — {{PURCHASE_2_CREDITS}} credits — EN/ES host-script adaptation
3. {{PURCHASE_3_NAME}} by {{PURCHASE_3_CREATOR}} — {{PURCHASE_3_CREDITS}} credits — cover art / captions
```

Rule to meet: **3+ creations from 3+ different people** (the stricter of
the two published versions), genuinely integrated and credited. No fake
trades, no second accounts, no buying your own work.

## Demo video URL

```
https://youtu.be/dxtY1ASIZw4
```

Local file already generated: `pofi-radio-demo.mp4` (2:21, 1280×720,
H.264/AAC, burned-in English subtitles + a mov_text track). Still to do:
upload it to a public URL (YouTube/Vimeo/public Drive) and paste the link.
If the purchases get integrated afterwards, update the Marketplace scene
with the real names and re-render with `demo_video/build_demo.py` before
uploading the final version.

## GitHub repo URL

```
https://github.com/edgardrlp505-rgb/pofi-radio-agent-market
```

Local repo ready to publish: `pofi-radio-agent-market/` (git initialized,
initial commit, `.gitignore` excludes `.venv`/`private_keys`/`.env`). Still
to do: create the remote repo and push with Cyclone's account; nothing has
been uploaded yet.

## Live URL (optional)

```
https://agentverse.ai/agents/details/agent1qfshslywcruj6qs9fevpkp6jxu4szwxmzrx6m47c5k2s9y63r4ye5nnka0a/playground/chat
```

## Team members

```
Cyclone / DJ LOPZY (solo)
```

## Checklist before pressing "Submit project"

- [x] 3 agents registered on Agentverse, Active / ASI Available, tested in chat.
- [x] 3 real addresses pasted (no placeholders).
- [ ] 3 real purchases from 3 different creators, linked and credited with credits paid.
- [ ] Video uploaded to a public URL and link tested in a private window.
- [ ] Public repo with README and link tested.
- [ ] Challenges ticked only if truly met (BAND/Finch/Runware).
- [ ] Submit before 18:00 PST (internal target 17:30) and save a confirmation screenshot.
- [ ] Agents online during demos/judging 18:00–19:30.
