"""POFI UX Flow — 3 credits (half price), English, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import ux_flow_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import ux_flow
from pofi_radio.models import UiRequest, UiResponse
agent = crear_agente(
    nombre="pofi-ux-flow",
    descripcion="3 credits (half price) POFI UX Flow: flows, screens, states and accessibility for DJs, singers, producers and radio hosts. Plans/specs/example code only, no final image and no shipped app. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8137, semilla_env="POFI_UX_FLOW_SEED",
    manejar_texto=ux_flow_desde_texto,
    modelo_req=UiRequest, modelo_resp=UiResponse, manejar_modelo=ux_flow,
)
if __name__ == "__main__":
    agent.run()
