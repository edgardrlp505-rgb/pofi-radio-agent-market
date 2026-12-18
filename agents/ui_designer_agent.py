"""POFI UI Designer — FREE, English, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import ui_designer_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import ui_designer
from pofi_radio.models import UiRequest, UiResponse
agent = crear_agente(
    nombre="pofi-ui-designer",
    descripcion="FREE POFI UI Designer: layout, hierarchy, components and visual prompt for DJs, singers, producers and radio hosts. Plans/specs/example code only, no final image and no shipped app. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8136, semilla_env="POFI_UI_DESIGNER_SEED",
    manejar_texto=ui_designer_desde_texto,
    modelo_req=UiRequest, modelo_resp=UiResponse, manejar_modelo=ui_designer,
)
if __name__ == "__main__":
    agent.run()
