# POFI Radio Agent Market 🎧🎙️🎚️

**AgentVerse Winterhack (Christmas Edition)** — Track: **Agent-to-Agent Communication** (+ Content)
Autor: **Cyclone / DJ LOPZY** (POFI / CYCLONE FM)

Un mercado de agentes de radio/DJ que se hablan entre sí. Tres agentes
Fetch.ai **uAgents** separados, vendibles por separado y combinables:

| Agente | Qué hace | Puerto local |
|---|---|---|
| **POFI Trend Scout** | Género + ciudad + vibe → señales de cabina, temas de set, BPM recomendado y arco de energía | 8101 |
| **POFI Locutor** | Locución radial en español estilo CYCLONE FM que **NUNCA revela el artista/tema sorpresa** | 8102 |
| **POFI Set Producer** | Ordena tracks por BPM, arco de energía y clave Camelot, con notas de transición y avisos de choque | 8103 |

## Agentes en vivo en Agentverse / ASI:One ✅

Los 3 están **Active / ASI Available** y probados en chat el 2026-12-18:

| Agente | Dirección Agentverse |
|---|---|
| POFI Trend Scout | `agent1q2krm82zh0prse6vns23x0x9nvkrt248wjej2y8rgtk6auwkhfx5uxcpfut` |
| POFI Locutor | `agent1qfshslywcruj6qs9fevpkp6jxu4szwxmzrx6m47c5k2s9y63r4ye5nnka0a` |
| POFI Set Producer | `agent1q2kf2s7elhmx5cke2tdfd90caan78d336n2sk8aa49e7gzh07tcevs7lc0p` |

Código desplegado en Hosted: `hosted_compact/` (un archivo por agente).

**Sin API keys pagadas y sin LLM**: lógica local determinista (criterio de
DJ codificado). Misma entrada → misma salida, verificable en la demo.
Cada agente habla dos idiomas:

1. **Agent Chat Protocol (ACP)** — texto libre, para ASI:One / Agentverse.
2. **Protocolo estructurado** — modelos Pydantic (`TrendRequest`, etc.),
   para que otros agentes lo compren y lo llamen agente-a-agente.

## Correr en local

```bash
python3 -m venv .venv
.venv/bin/pip install "uagents>=0.25.5" pytest
.venv/bin/python demo.py          # demo encadenada de los 3 agentes
.venv/bin/python -m pytest tests/ -v
.venv/bin/python run_all.py       # los 3 agentes vivos (Bureau, puerto 8100)
# o uno solo:
.venv/bin/python agents/trend_scout_agent.py
```

> Demo 100% offline (sin registrar en Almanac): `POFI_LOCAL_ONLY=1 .venv/bin/python run_all.py`

## Prompts de prueba (ASI:One / chat del agente)

**Trend Scout**
```
dubstep ácido en San Francisco, set de 60 minutos
```
```
{"genero":"uk garage","ciudad":"Madrid","vibe":"oscuro","minutos":90}
```

**Locutor**
```
contexto=CYCLONE FM en vivo, vibe=ácido, energia=9, ciudad=San Francisco
```

**Set Producer** (un track por línea: Nombre, BPM, energía 1-10, clave Camelot)
```
Intro Ácido, 140, 5, 8A
Juguito de Limón, 142, 7, 8A
Golpe Seco, 145, 9, 9A
Sorpresa Guardada, 150, 10, 8A
```

## Registrar en Agentverse / ASI:One

### Opción A — Hosted Agent (recomendada en el hackathon, sin servidor propio)
1. Entra en https://agentverse.ai → **Agents → Launch an Agent → Create an Agent → Blank Agent**.
2. Nombre: `pofi-trend-scout` (repetir con `pofi-locutor`, `pofi-set-producer`).
3. En la pestaña **Build**, pega el contenido completo de `hosted/trend_scout_agent.py`
   (un solo archivo, sin imports locales; ya trae `POFI_HOSTED=1`).
4. **Start**. En el terminal debe verse el agente arrancando sin errores.
5. Abre **Chat with Agent** y prueba el prompt de arriba. Debe responder.
6. Repite con los otros dos archivos de `hosted/`.
7. En ASI:One (https://asi1.ai) activa el toggle **Agents** y pregunta, p. ej.:
   *"Connect me to an agent that plans DJ sets by BPM and key"* — debe
   descubrir el Set Producer por su descripción/keywords.

### Opción B — Agente local / mailbox (tu computadora)
1. Define semillas propias (nunca las subas a un repo):
   ```bash
   export POFI_TREND_SEED="frase-secreta-larga-1"
   export POFI_LOCUTOR_SEED="frase-secreta-larga-2"
   export POFI_SET_SEED="frase-secreta-larga-3"
   export POFI_MAILBOX=1
   .venv/bin/python run_all.py
   ```
2. Copia la dirección `agent1q...` que imprime cada agente.
3. En Agentverse → **Launch an Agent → Connect Agent → Chat Protocol**,
   pega nombre + endpoint público (o usa mailbox) y keywords:
   `dj, radio, dubstep, set planning, bpm, camelot, locucion, cyclone fm`.
4. **Evaluate Registration** y prueba con **Chat with Agent**.
   El agente debe seguir corriendo para responder en ASI:One.

Docs oficiales usadas:
- Chat Protocol: https://docs.agentverse.ai/documentation/getting-started/enable-chat-protocol
- Crear uAgents: https://innovationlab.fetch.ai/resources/docs/next/agent-creation/uagent-creation
- Registrar uAgent en Agentverse: https://docs.agentverse.ai/documentation/launch-agents/agentverse-sdk/u-agents

## Marketplace (Winterhack)

Listings listos para pegar en https://hackathons.crewbasecollective.com/marketplace
en [`MARKETPLACE.md`](MARKETPLACE.md), con precios sugeridos en créditos.

## Proyecto final (combinar con compras de otros)

Flujo demostrado en `demo.py`: **Trend Scout → Set Producer → Locutor**.
Para la entrega, integra 3+ creaciones compradas a 3+ personas (p. ej. un
agente de clima para el venue, un generador de portadas, un traductor de
locuciones) llamándolos por su protocolo estructurado o por chat, y da
crédito a cada creador en el formulario y en la demo de 3 minutos.

## Estructura

```
pofi_radio/   models.py (Pydantic) · logic.py (reglas DJ) · chat.py (texto libre) · factory.py (uAgent+ACP)
agents/       los 3 agentes (local/mailbox)
hosted/       los 3 agentes en 1 archivo para Agentverse Hosted
hosted_compact/ versiones compactas desplegadas en Agentverse (en vivo)
tests/        pytest (lógica, chat, construcción de agentes)
demo.py       demo encadenada sin red
run_all.py    Bureau con los 3 agentes
```

## Regla de la casa

La locución **nunca** revela artista ni tema que viene: es sorpresa
(regla real de CYCLONE FM). El agente lo verifica en código y en tests.
