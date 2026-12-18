"""POFI 3D Board Creator — FREE, English, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import board_3d_creator_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import board_3d_creator
from pofi_radio.models import BuilderRequest, BuilderResponse
agent = crear_agente(
    nombre="pofi-board-3d-creator",
    descripcion="FREE POFI 3D Board Creator: free 3D board/card creator plan with chips, ports, traces, labels, prompt and modeling steps. Plans/specs/workflow only, no final video/3D render, no backend deploy and no publishing by itself. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8142, semilla_env="POFI_BOARD_3D_CREATOR_SEED",
    manejar_texto=board_3d_creator_desde_texto,
    modelo_req=BuilderRequest, modelo_resp=BuilderResponse, manejar_modelo=board_3d_creator,
)
if __name__ == "__main__":
    agent.run()
