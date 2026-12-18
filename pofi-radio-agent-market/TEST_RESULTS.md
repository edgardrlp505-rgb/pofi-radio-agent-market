# TEST_RESULTS — real evidence (VM, 2026-12-18)

Environment: Python 3.12.3, local `.venv`, `uagents 0.27.0`, `pydantic 2.14.4`
(uAgents `Model` classes are Pydantic v1: use `uagents.Field/Model`, do not mix).

## 1) Tests — 7/7 ✅

```
$ .venv/bin/python -m pytest tests/ -v
tests/test_pofi_radio.py::test_trend_scout_dubstep_sf PASSED
tests/test_pofi_radio.py::test_trend_determinista PASSED
tests/test_pofi_radio.py::test_locutor_nunca_revela_sorpresa PASSED
tests/test_pofi_radio.py::test_set_producer_ordena_y_avisa PASSED
tests/test_pofi_radio.py::test_chat_texto_libre PASSED
tests/test_pofi_radio.py::test_chat_json PASSED
tests/test_pofi_radio.py::test_tres_agentes_se_construyen_con_chat_protocol PASSED
7 passed, 1 warning
```

Coverage: Trend Scout BPM/signals/arc, determinism, the Locutor surprise
rule (the surprise artist/track do NOT appear), Set Producer ordering and
transitions, free-text chat + JSON, and construction of all 3 agents with
2 protocols each (ACP Chat Protocol + structured Pydantic).

## 2) Chained demo ✅

```
$ .venv/bin/python demo.py
1) TREND SCOUT — acid dubstep in San Francisco · BPM 138-150
   booth signals, set themes, energy arc 5→6→8→7, suggested searches
2) SET PRODUCER — order: Acid Intro → Melodic Breath → Lemon Juice
   → Dry Hit → Guarded Surprise (16.8 min, compatibility 91/85/85/78)
3) LOCUTOR — host script in the CYCLONE FM style, quoting the brand line
   "más ácido que el limón por la mañana" (more acidic than lemon in the
   morning); the surprise stays protected and is never named.
   (~14s, surprise protected: yes)
```

## 3) Local Bureau (all 3 agents live) ✅ with a VM network caveat

```
$ POFI_LOCAL_ONLY=1 .venv/bin/python -u run_all.py   # without the VM proxy
pofi-trend-scout:  agent1qdwc8ne7xqvy7wm7vsgzcsvy0dcq3d750grfkfqkqakezks657c0unrva2s
pofi-locutor:      agent1q2nleqh2ut3y8eaydc223gsj7ayt0y59mq3d3fel8cpg526rs88ccfjcyxz
pofi-set-producer: agent1q0n6yd90aeffa58u04q5pnh955xrg39rq832ts96s6cxmmpj8umtyhlqc8h
INFO [bureau]: Starting server on http://0.0.0.0:8100
curl http://127.0.0.1:8100/ -> HTTP 404 (no root route: server is alive)
```

Honest caveats:
- The addresses above come from the default **dev** seeds. With your own
  seeds (`POFI_*_SEED`) the addresses change: use the ones printed by the
  real registration.
- On this VM the proxy breaks httpx (`NO_PROXY` with IPv6) and publishing
  manifests to agentverse.ai fails at the network level
  (`SSL WRONG_VERSION_NUMBER`). That is the environment, not the code: on
  Agentverse Hosted or a normal network it does not apply. That is why the
  local test uses `POFI_LOCAL_ONLY=1`.
- Online registration on Agentverse/ASI:One was **not run** (no credentials,
  by explicit instruction): pending the manual step in README §Register.

## 4) Single-file Hosted agents ✅

```
$ .venv/bin/python tools_build_hosted.py
trend_scout_agent.py 21532 bytes · locutor_agent.py 21518 · set_producer_agent.py 21514
$ .venv/bin/python -m py_compile hosted/*.py agents/*.py pofi_radio/*.py run_all.py demo.py
py_compile OK · no local imports in hosted/
```
Importing each `hosted/*.py`: all 3 agents build with 2 protocols.

## Exact blockers for online registration

1. Cyclone's Agentverse/ASI:One account + signed-in session (no credentials were used).
2. Create 3 Hosted Agents, paste each `hosted/*.py`, Start, Chat with Agent.
3. Copy the 3 real `agent1q...` addresses into MARKETPLACE.md and the
   Crewbase submission form.
4. List all 3 on the marketplace (copy and prices in MARKETPLACE.md).
5. Buy/integrate 3+ creations from 3+ people and credit them (event rule).
