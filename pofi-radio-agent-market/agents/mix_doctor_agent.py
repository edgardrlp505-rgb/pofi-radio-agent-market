"""pofi-mix-doctor — sellable POFI agent, English replies, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import mix_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import mix_doctor
from pofi_radio.models import MixRequest, MixResponse

agent = crear_agente(
    nombre="pofi-mix-doctor",
    descripcion="Audition-style mix assistant for DJs and producers: diagnosis by genre/problem with exact EQ, compression and sidechain starting values. Gives a plan, does not edit audio. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8107, semilla_env="POFI_MIX_SEED",
    manejar_texto=mix_desde_texto,
    modelo_req=MixRequest, modelo_resp=MixResponse, manejar_modelo=mix_doctor,
)
if __name__ == "__main__":
    agent.run()
