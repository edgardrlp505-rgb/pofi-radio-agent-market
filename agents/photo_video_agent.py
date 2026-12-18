"""POFI Photo Video — 3 credits, English, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import photo_video_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import photo_video
from pofi_radio.models import BuilderRequest, BuilderResponse
agent = crear_agente(
    nombre="pofi-photo-video",
    descripcion="3 credits POFI Photo Video: photo-to-video plan with motion, zoom, rhythm and script. Plans/specs/workflow only, no final video/3D render, no backend deploy and no publishing by itself. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8143, semilla_env="POFI_PHOTO_VIDEO_SEED",
    manejar_texto=photo_video_desde_texto,
    modelo_req=BuilderRequest, modelo_resp=BuilderResponse, manejar_modelo=photo_video,
)
if __name__ == "__main__":
    agent.run()
