"""POFI Monorepo Builder — 3 credits, English, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import monorepo_builder_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import monorepo_builder
from pofi_radio.models import BuilderRequest, BuilderResponse
agent = crear_agente(
    nombre="pofi-monorepo-builder",
    descripcion="3 credits POFI Monorepo Builder: plate/module monorepo like POFI Placa 23 Ollama, folders, ports, connections and blueprint. Plans/specs/workflow only, no final video/3D render, no backend deploy and no publishing by itself. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8141, semilla_env="POFI_MONOREPO_BUILDER_SEED",
    manejar_texto=monorepo_builder_desde_texto,
    modelo_req=BuilderRequest, modelo_resp=BuilderResponse, manejar_modelo=monorepo_builder,
)
if __name__ == "__main__":
    agent.run()
