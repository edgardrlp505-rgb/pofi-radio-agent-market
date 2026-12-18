"""pofi-jingle-hook — sellable POFI agent, English replies, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import jingle_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import jingle_hook
from pofi_radio.models import JingleRequest, JingleResponse

agent = crear_agente(
    nombre="pofi-jingle-hook",
    descripcion="Sonic identity for an autonomous radio assistant: jingles, hooks, chants and slogans in English, never spoiling the surprise. Better than a plain voice assistant: it gives the assistant a memorable voice. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8104, semilla_env="POFI_JINGLE_SEED",
    manejar_texto=jingle_desde_texto,
    modelo_req=JingleRequest, modelo_resp=JingleResponse, manejar_modelo=jingle_hook,
)
if __name__ == "__main__":
    agent.run()
