"""pofi-vocal-chain — sellable POFI agent, English replies, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import vocal_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import vocal_chain
from pofi_radio.models import VocalRequest, VocalResponse

agent = crear_agente(
    nombre="pofi-vocal-chain",
    descripcion="Audition-style vocal chain assistant for singers, rappers and hosts: gain, de-ess, EQ, compression, reverb/delay with exact values. Gives a plan, does not process audio. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8108, semilla_env="POFI_VOCAL_SEED",
    manejar_texto=vocal_desde_texto,
    modelo_req=VocalRequest, modelo_resp=VocalResponse, manejar_modelo=vocal_chain,
)
if __name__ == "__main__":
    agent.run()
