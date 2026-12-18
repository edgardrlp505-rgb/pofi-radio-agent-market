"""Blender Supplement — half price supplement, 3 credits, English, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import blender_supplement_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import blender_supplement
from pofi_radio.models import SupplementRequest, SupplementResponse
agent = crear_agente(
    nombre="pofi-blender-supplement",
    descripcion="Half price POFI Blender Supplement for Blender: presets, workflow, automation and checklist for DJs, producers and live shows. Plan/presets/steps only, no binary plugins and no real-time control of software or devices. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8129, semilla_env="POFI_BLENDER_SUPPLEMENT_SEED",
    manejar_texto=blender_supplement_desde_texto,
    modelo_req=SupplementRequest, modelo_resp=SupplementResponse, manejar_modelo=blender_supplement,
)
if __name__ == "__main__":
    agent.run()
