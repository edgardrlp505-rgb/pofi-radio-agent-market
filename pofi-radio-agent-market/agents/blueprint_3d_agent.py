"""pofi-3d-blueprint — free gift POFI agent, English replies, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import blueprint_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import blueprint_3d
from pofi_radio.models import BlueprintRequest, BlueprintResponse

agent = crear_agente(
    nombre="pofi-3d-blueprint",
    descripcion="Free gift 3D blueprint planner: views, dimensions, materials, modeling steps, model prompt and export checklist. Plan only, no rendering. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8124, semilla_env="POFI_BLUEPRINT_SEED",
    manejar_texto=blueprint_desde_texto,
    modelo_req=BlueprintRequest, modelo_resp=BlueprintResponse, manejar_modelo=blueprint_3d,
)
if __name__ == "__main__":
    agent.run()
