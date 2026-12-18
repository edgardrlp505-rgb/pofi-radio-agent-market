"""pofi-crowd-reader — sellable POFI agent, English replies, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import crowd_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import crowd_reader
from pofi_radio.models import CrowdRequest, CrowdResponse

agent = crear_agente(
    nombre="pofi-crowd-reader",
    descripcion="Context and energy reader for an autonomous radio assistant: reads crowd, time and vibe, then decides the next DJ action, BPM shift and host cue. It acts on context instead of only answering. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8105, semilla_env="POFI_CROWD_SEED",
    manejar_texto=crowd_desde_texto,
    modelo_req=CrowdRequest, modelo_resp=CrowdResponse, manejar_modelo=crowd_reader,
)
if __name__ == "__main__":
    agent.run()
