"""pofi-loop-library — free gift POFI agent, English replies, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import loop_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import loop_library
from pofi_radio.models import LoopRequest, LoopResponse

agent = crear_agente(
    nombre="pofi-loop-library",
    descripcion="Free gift loop library recipes by genre, BPM and key: original drum, bass, synth and FX loop recipes, usage, naming and licensing. No audio files or copyrighted loops delivered. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8119, semilla_env="POFI_LOOP_SEED",
    manejar_texto=loop_desde_texto,
    modelo_req=LoopRequest, modelo_resp=LoopResponse, manejar_modelo=loop_library,
)
if __name__ == "__main__":
    agent.run()
