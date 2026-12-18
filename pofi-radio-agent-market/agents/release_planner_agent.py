"""pofi-release-planner — sellable POFI agent, English replies, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import release_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import release_planner
from pofi_radio.models import ReleaseRequest, ReleaseResponse

agent = crear_agente(
    nombre="pofi-release-planner",
    descripcion="Release planner for artists, DJs and producers: 14 or 30 day timeline, content plan, playlist pitch, checklist and metrics. Plan only, does not distribute music. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8115, semilla_env="POFI_RELEASE_SEED",
    manejar_texto=release_desde_texto,
    modelo_req=ReleaseRequest, modelo_resp=ReleaseResponse, manejar_modelo=release_planner,
)
if __name__ == "__main__":
    agent.run()
