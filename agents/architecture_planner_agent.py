"""pofi-architecture-planner — free gift POFI agent, English replies, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import architecture_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import architecture_planner
from pofi_radio.models import ArchitectureRequest, ArchitectureResponse

agent = crear_agente(
    nombre="pofi-architecture-planner",
    descripcion="Free gift architecture planner for venues, stages and creative spaces: layout, measurements, people flow and safety concept. Planning only, not a stamped design. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8122, semilla_env="POFI_ARCHITECTURE_SEED",
    manejar_texto=architecture_desde_texto,
    modelo_req=ArchitectureRequest, modelo_resp=ArchitectureResponse, manejar_modelo=architecture_planner,
)
if __name__ == "__main__":
    agent.run()
