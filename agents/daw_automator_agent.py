"""pofi-daw-automator — sellable POFI agent, English replies, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import daw_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import daw_automator
from pofi_radio.models import DawRequest, DawResponse

agent = crear_agente(
    nombre="pofi-daw-automator",
    descripcion="DAW automation assistant for FL Studio, Ableton Live and Logic Pro: templates, routing, sidechain, macros, shortcuts and automation steps. Gives an exact plan, does not control your DAW. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8110, semilla_env="POFI_DAW_SEED",
    manejar_texto=daw_desde_texto,
    modelo_req=DawRequest, modelo_resp=DawResponse, manejar_modelo=daw_automator,
)
if __name__ == "__main__":
    agent.run()
