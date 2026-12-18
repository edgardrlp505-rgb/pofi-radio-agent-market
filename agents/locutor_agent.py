"""POFI Locutor Agent — English radio host copy that NEVER reveals the surprise."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import locutor_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import locutor
from pofi_radio.models import LocutorRequest, LocutorResponse

agent = crear_agente(
    nombre="pofi-locutor",
    descripcion="English radio host copywriter for DJs: hype intros that NEVER reveal the surprise artist or track. Local deterministic logic, no API keys. By Cyclone / DJ LOPZY (CYCLONE FM).",
    puerto=8102, semilla_env="POFI_LOCUTOR_SEED",
    manejar_texto=locutor_desde_texto,
    modelo_req=LocutorRequest, modelo_resp=LocutorResponse, manejar_modelo=locutor,
)
if __name__ == "__main__":
    agent.run()
