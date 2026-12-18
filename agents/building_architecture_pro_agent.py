"""POFI Building Architecture Pro — 15 credits, English, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import building_architecture_pro_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import building_architecture_pro
from pofi_radio.models import BuilderRequest, BuilderResponse
agent = crear_agente(
    nombre="pofi-building-architecture-pro",
    descripcion="15 credits POFI Building Architecture Pro: premium complete POFI Building blueprint with floors, plates, agents, ports, central command, monorepo and offline-first plan. Blueprint/plan only, no construction or deploy by itself. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8147, semilla_env="POFI_BUILDING_ARCHITECTURE_PRO_SEED",
    manejar_texto=building_architecture_pro_desde_texto,
    modelo_req=BuilderRequest, modelo_resp=BuilderResponse, manejar_modelo=building_architecture_pro,
)
if __name__ == "__main__":
    agent.run()
