"""pofi-meta-glasses-ar — free gift POFI agent, English replies, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import glasses_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import glasses_ar
from pofi_radio.models import GlassesRequest, GlassesResponse

agent = crear_agente(
    nombre="pofi-meta-glasses-ar",
    descripcion="Free gift Meta glasses and AR experience planner: voice-first UX, gestures, prototype steps, privacy and safety. Concept only, no glasses deploy or camera access. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8126, semilla_env="POFI_GLASSES_SEED",
    manejar_texto=glasses_desde_texto,
    modelo_req=GlassesRequest, modelo_resp=GlassesResponse, manejar_modelo=glasses_ar,
)
if __name__ == "__main__":
    agent.run()
