"""POFI Backend Builder — 3 credits, English, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import backend_builder_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import backend_builder
from pofi_radio.models import BuilderRequest, BuilderResponse
agent = crear_agente(
    nombre="pofi-backend-builder",
    descripcion="3 credits POFI Backend Builder: APIs, database, auth, queues and deployment plan. Plans/specs/workflow only, no final video/3D render, no backend deploy and no publishing by itself. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8140, semilla_env="POFI_BACKEND_BUILDER_SEED",
    manejar_texto=backend_builder_desde_texto,
    modelo_req=BuilderRequest, modelo_resp=BuilderResponse, manejar_modelo=backend_builder,
)
if __name__ == "__main__":
    agent.run()
