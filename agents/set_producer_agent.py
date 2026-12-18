"""POFI Set Producer — ordena tracks por BPM/energía/clave Camelot."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import set_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import set_producer
from pofi_radio.models import SetRequest, SetResponse

agent = crear_agente(
    nombre="pofi-set-producer",
    descripcion="DJ set producer: orders tracks by BPM, energy arc and Camelot key, with transition notes and clash warnings. Local deterministic logic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8103, semilla_env="POFI_SET_SEED",
    manejar_texto=set_desde_texto,
    modelo_req=SetRequest, modelo_resp=SetResponse, manejar_modelo=set_producer,
)
if __name__ == "__main__":
    agent.run()
