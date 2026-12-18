"""pofi-export-pipeline — sellable POFI agent, English replies, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import export_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import export_pipeline
from pofi_radio.models import ExportRequest, ExportResponse

agent = crear_agente(
    nombre="pofi-export-pipeline",
    descripcion="Export and release pipeline assistant: file naming, versions, formats, metadata, folders and release checklist for streaming and DJ pools. Gives a plan, does not export or upload. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8112, semilla_env="POFI_EXPORT_SEED",
    manejar_texto=export_desde_texto,
    modelo_req=ExportRequest, modelo_resp=ExportResponse, manejar_modelo=export_pipeline,
)
if __name__ == "__main__":
    agent.run()
