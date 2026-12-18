# TEST_RESULTS — evidencia real (VM, 2026-12-18)

Entorno: Python 3.12.3, venv local `.venv`, `uagents 0.27.0`, `pydantic 2.14.4`
(los `Model` de uAgents son Pydantic v1: se usa `uagents.Field/Model`, no mezclar).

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

Cubre: BPM/señales/arco del Trend Scout, determinismo, regla de sorpresa
del Locutor (artista/tema sorpresa NO aparecen), orden y transiciones del
Set Producer, chat texto libre + JSON, y construcción de los 3 agentes
con 2 protocolos cada uno (Chat Protocol ACP + estructurado Pydantic).

## 2) Demo encadenada ✅

```
$ .venv/bin/python demo.py
1) TREND SCOUT — dubstep en San Francisco, vibe ácido · BPM 138-150
   señales, temas de set, arco de energía 5→6→8→7, búsquedas sugeridas
2) SET PRODUCER — orden: Intro Ácido → Respiro Melódico → Juguito de Limón
   → Golpe Seco → Sorpresa Guardada (16.8 min, compatibilidades 91/85/85/78)
3) LOCUTOR — "Atención, San Francisco: en CYCLONE FM en vivo viene algo más
   ácido que el limón por la mañana; LA VIBRA ESTÁ ÁCIDO Y TODAVÍA FALTA LO
   MEJOR. Seguimos, que la noche es joven y el bajo también."
   (14s aprox., sorpresa protegida: sí)
```

## 3) Bureau local (los 3 agentes vivos) ✅ con salvedad de red de la VM

```
$ POFI_LOCAL_ONLY=1 .venv/bin/python -u run_all.py   # sin proxy de la VM
pofi-trend-scout:  agent1qdwc8ne7xqvy7wm7vsgzcsvy0dcq3d750grfkfqkqakezks657c0unrva2s
pofi-locutor:      agent1q2nleqh2ut3y8eaydc223gsj7ayt0y59mq3d3fel8cpg526rs88ccfjcyxz
pofi-set-producer: agent1q0n6yd90aeffa58u04q5pnh955xrg39rq832ts96s6cxmmpj8umtyhlqc8h
INFO [bureau]: Starting server on http://0.0.0.0:8100
curl http://127.0.0.1:8100/ -> HTTP 404 (raíz sin ruta: servidor vivo)
```

Salvedades honestas:
- Direcciones de arriba = semillas **dev** por defecto. Con semillas
  propias (`POFI_*_SEED`) las direcciones cambian: usar las que imprima
  el registro real.
- En esta VM el proxy rompe httpx (`NO_PROXY` con IPv6) y la publicación
  de manifiestos a agentverse.ai falla por red (`SSL WRONG_VERSION_NUMBER`).
  Es el entorno, no el código: en Agentverse Hosted o en una red normal
  no aplica. Por eso la prueba local usa `POFI_LOCAL_ONLY=1`.
- Registro online en Agentverse/ASI:One **no ejecutado** (sin credenciales,
  por orden expresa): pendiente del paso manual en README §Registrar.

## 4) Hosted de un solo archivo ✅

```
$ .venv/bin/python tools_build_hosted.py
trend_scout_agent.py 21462 bytes · locutor_agent.py 21448 · set_producer_agent.py 21444
$ .venv/bin/python -m py_compile hosted/*.py agents/*.py pofi_radio/*.py run_all.py demo.py
py_compile OK · sin imports locales en hosted/
```
Importando cada `hosted/*.py`: los 3 agentes se construyen con 2 protocolos.

## Bloqueos exactos para registro online

1. Cuenta Agentverse/ASI:One de Cyclone + sesión iniciada (no se usaron credenciales).
2. Crear 3 Hosted Agents y pegar cada `hosted/*.py`, Start, Chat with Agent.
3. Copiar las 3 direcciones `agent1q...` reales a MARKETPLACE.md y al
   formulario de entrega de Crewbase.
4. Listar los 3 en el marketplace (copy y precios en MARKETPLACE.md).
5. Comprar/integrar 3+ creaciones de 3+ personas y dar crédito (regla del evento).
