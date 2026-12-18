"""pofi-plugin-rack — free gift POFI agent, English replies, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import plugin_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import plugin_rack
from pofi_radio.models import PluginRequest, PluginResponse

agent = crear_agente(
    nombre="pofi-plugin-rack",
    descripcion="Free gift plugin and accessory recommendations by budget and use, with free alternatives and buying order for DJs, artists, singers and producers. No plugins or files downloaded. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8121, semilla_env="POFI_PLUGIN_SEED",
    manejar_texto=plugin_desde_texto,
    modelo_req=PluginRequest, modelo_resp=PluginResponse, manejar_modelo=plugin_rack,
)
if __name__ == "__main__":
    agent.run()
