# POFI Radio — Hosted compact tests

Versiones de un solo archivo para pegar en Agentverse Hosted (Blank).
Sin imports locales, sin API keys ni secretos. Cada agente incluye
`Agent(name=..., description=..., metadata={"keywords": [...]})`,
Agent Chat Protocol con `publish_manifest=True` (ASI:One) y un protocolo
estructurado Pydantic/uAgents agente-a-agente.

## Tamaños

| Archivo | Caracteres/bytes | Agente |
|---|---:|---|
| `trend_scout.py` | 6,971 | `pofi-trend-scout` |
| `locutor.py` | 6,279 | `pofi-locutor` |
| `set_producer.py` | 6,935 | `pofi-set-producer` |

Todos quedan por debajo de ~7,000 caracteres.

## Pruebas ejecutadas con `.venv` del proyecto

- Compilación: `py_compile` de los 3 archivos — OK.
- Importación/construcción: los 3 módulos se importaron y construyeron su
  `Agent` con nombre, descripción, keywords en metadata y 2 protocolos
  (chat + estructurado) — OK.
- Trend Scout: dubstep/San Francisco/ácido/60 min → BPM `138-150`, 5 señales
  (incluye nota de ciudad), arco 5→6→8→7; texto libre UK garage/Miami y
  entrada JSON techno/Madrid — OK.
- Locutor: locución generada con `sorpresa_protegida=True`; con artista/tema
  sorpresa de prueba no aparecen en la salida; si el texto pide revelar
  (“revela quien viene…”) responde que no revela la sorpresa y entrega la
  locución sin spoiler; secretos escondidos en contexto/ciudad también se
  sustituyen por “la sorpresa” — OK.
- Set Producer: 5 tracks de ejemplo ordenados Intro Ácido → Respiro
  Melódico → Juguito de Limón → Golpe Seco → Sorpresa Guardada, con notas de
  transición BPM/Camelot/energía; caso estructurado A→B con compatibilidad
  alta — OK.
- Resultado final del script de prueba: `ALL_COMPACT_OK`.

Nota de entorno: al importar, uAgents avisó `Ledger unavailable` por el
proxy de la VM; no afectó compilación, construcción ni lógica. Las
direcciones generadas en esa importación local no son las de Agentverse
Hosted: usar las que asigne la plataforma al crear cada agente.

No se publicó nada.
