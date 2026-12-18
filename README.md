# POFI Radio Agent Market 🎧🎙️🎚️

**AgentVerse Winterhack (Christmas Edition)** — Track: **Agent-to-Agent Communication** (+ Content)
By **Cyclone / DJ LOPZY** (POFI / CYCLONE FM)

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
