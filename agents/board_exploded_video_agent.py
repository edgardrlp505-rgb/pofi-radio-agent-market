"""POFI Board Exploded Video — FREE, English, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import board_exploded_video_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import board_exploded_video
from pofi_radio.models import BuilderRequest, BuilderResponse
agent = crear_agente(
    nombre="pofi-board-exploded-video",
    descripcion="FREE POFI Board Exploded Video: AI exploded-view board video plan, internal components in 3D and 2D, scenes and prompts. Plans/prompts only, no final render. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8145, semilla_env="POFI_BOARD_EXPLODED_VIDEO_SEED",
    manejar_texto=board_exploded_video_desde_texto,
    modelo_req=BuilderRequest, modelo_resp=BuilderResponse, manejar_modelo=board_exploded_video,
)
if __name__ == "__main__":
    agent.run()
