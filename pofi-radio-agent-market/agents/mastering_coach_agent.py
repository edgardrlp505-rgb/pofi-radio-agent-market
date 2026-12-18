"""pofi-mastering-coach — sellable POFI agent, English replies, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import master_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import mastering_coach
from pofi_radio.models import MasterRequest, MasterResponse

agent = crear_agente(
    nombre="pofi-mastering-coach",
    descripcion="Mastering coach for DJs, artists and producers: LUFS and true-peak targets by platform, mastering chain and export checklist. Gives a plan, does not master audio. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8109, semilla_env="POFI_MASTER_SEED",
    manejar_texto=master_desde_texto,
    modelo_req=MasterRequest, modelo_resp=MasterResponse, manejar_modelo=mastering_coach,
)
if __name__ == "__main__":
    agent.run()
