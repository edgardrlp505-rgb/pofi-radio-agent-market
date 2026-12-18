"""pofi-preset-pack — free gift POFI agent, English replies, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import preset_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import preset_pack
from pofi_radio.models import PresetRequest, PresetResponse

agent = crear_agente(
    nombre="pofi-preset-pack",
    descripcion="Free gift preset recipes for synth, mix and vocal chains by DAW and genre with exact starting values, routing and tweaks. No preset files downloaded. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8120, semilla_env="POFI_PRESET_SEED",
    manejar_texto=preset_desde_texto,
    modelo_req=PresetRequest, modelo_resp=PresetResponse, manejar_modelo=preset_pack,
)
if __name__ == "__main__":
    agent.run()
