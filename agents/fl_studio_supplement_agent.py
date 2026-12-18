"""FL Studio Supplement — half price supplement, 3 credits, English, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import fl_studio_supplement_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import fl_studio_supplement
from pofi_radio.models import SupplementRequest, SupplementResponse
agent = crear_agente(
    nombre="pofi-fl-studio-supplement",
    descripcion="Half price POFI FL Studio Supplement for FL Studio: presets, workflow, automation and checklist for DJs, producers and live shows. Plan/presets/steps only, no binary plugins and no real-time control of software or devices. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8130, semilla_env="POFI_FL_STUDIO_SUPPLEMENT_SEED",
    manejar_texto=fl_studio_supplement_desde_texto,
    modelo_req=SupplementRequest, modelo_resp=SupplementResponse, manejar_modelo=fl_studio_supplement,
)
if __name__ == "__main__":
    agent.run()
