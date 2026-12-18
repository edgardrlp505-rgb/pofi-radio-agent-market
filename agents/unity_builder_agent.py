"""pofi-unity-builder — free gift POFI agent, English replies, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import unity_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import unity_builder
from pofi_radio.models import UnityRequest, UnityResponse

agent = crear_agente(
    nombre="pofi-unity-builder",
    descripcion="Free gift Unity builder planner for virtual clubs and XR: scene plan, C# script architecture, Meta Quest XR setup, optimization and build checklist. Plan only, no build or deploy. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8125, semilla_env="POFI_UNITY_SEED",
    manejar_texto=unity_desde_texto,
    modelo_req=UnityRequest, modelo_resp=UnityResponse, manejar_modelo=unity_builder,
)
if __name__ == "__main__":
    agent.run()
