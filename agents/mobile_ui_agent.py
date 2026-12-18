"""POFI Mobile UI — FREE, English, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import mobile_ui_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import mobile_ui
from pofi_radio.models import UiRequest, UiResponse
agent = crear_agente(
    nombre="pofi-mobile-ui",
    descripcion="FREE POFI Mobile UI: responsive mobile, TV and desktop UI with remote and keyboard for DJs, singers, producers and radio hosts. Plans/specs/example code only, no final image and no shipped app. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8139, semilla_env="POFI_MOBILE_UI_SEED",
    manejar_texto=mobile_ui_desde_texto,
    modelo_req=UiRequest, modelo_resp=UiResponse, manejar_modelo=mobile_ui,
)
if __name__ == "__main__":
    agent.run()
