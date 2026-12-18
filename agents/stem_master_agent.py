"""pofi-stem-master — sellable POFI agent, English replies, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import stem_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import stem_master
from pofi_radio.models import StemRequest, StemResponse

agent = crear_agente(
    nombre="pofi-stem-master",
    descripcion="Stem mastering assistant for DJs, artists and producers: stem balance, bus processing, loudness target and checklist. Gives a plan, does not process audio. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8111, semilla_env="POFI_STEM_SEED",
    manejar_texto=stem_desde_texto,
    modelo_req=StemRequest, modelo_resp=StemResponse, manejar_modelo=stem_master,
)
if __name__ == "__main__":
    agent.run()
