"""pofi-stage-montage — free gift POFI agent, English replies, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import stage_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import stage_montage
from pofi_radio.models import StageRequest, StageResponse

agent = crear_agente(
    nombre="pofi-stage-montage",
    descripcion="Free gift stage montage planner for DJ events: rig, lighting, sound, schedule and safety checklist. Qualified professionals must rig and wire. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8123, semilla_env="POFI_STAGE_SEED",
    manejar_texto=stage_desde_texto,
    modelo_req=StageRequest, modelo_resp=StageResponse, manejar_modelo=stage_montage,
)
if __name__ == "__main__":
    agent.run()
