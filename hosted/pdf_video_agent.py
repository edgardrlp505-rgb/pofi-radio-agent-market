"""POFI PDF Video — 3 credits, English, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import pdf_video_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import pdf_video
from pofi_radio.models import BuilderRequest, BuilderResponse
agent = crear_agente(
    nombre="pofi-pdf-video",
    descripcion="3 credits POFI PDF Video: PDF-to-video plan with scenes, voice and subtitles. Plans/specs/workflow only, no final video/3D render, no backend deploy and no publishing by itself. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8144, semilla_env="POFI_PDF_VIDEO_SEED",
    manejar_texto=pdf_video_desde_texto,
    modelo_req=BuilderRequest, modelo_resp=BuilderResponse, manejar_modelo=pdf_video,
)
if __name__ == "__main__":
    agent.run()
