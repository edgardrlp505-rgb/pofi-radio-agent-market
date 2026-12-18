"""POFI Design System — 3 credits (half price), English, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import design_system_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import design_system
from pofi_radio.models import UiRequest, UiResponse
agent = crear_agente(
    nombre="pofi-design-system",
    descripcion="3 credits (half price) POFI Design System: colors, typography, tokens and components for DJs, singers, producers and radio hosts. Plans/specs/example code only, no final image and no shipped app. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8138, semilla_env="POFI_DESIGN_SYSTEM_SEED",
    manejar_texto=design_system_desde_texto,
    modelo_req=UiRequest, modelo_resp=UiResponse, manejar_modelo=design_system,
)
if __name__ == "__main__":
    agent.run()
