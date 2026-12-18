"""pofi-connector-hub — paid universal control connector, English, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import connector_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import connector_hub
from pofi_radio.models import ConnectorRequest, ConnectorResponse
agent = crear_agente(
    nombre="pofi-connector-hub",
    descripcion="Paid universal control hub for Android, iOS, Linux, macOS, Samsung Tizen, Roku TV, Windows and ChromeOS: device + command in; protocol route, API plan, shortcuts, integration steps and security out. Local-first, sensitive actions stop for owner confirmation. Plan/protocol only, no real device control without your paired integration. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8127, semilla_env="POFI_CONNECTOR_SEED",
    manejar_texto=connector_desde_texto,
    modelo_req=ConnectorRequest, modelo_resp=ConnectorResponse, manejar_modelo=connector_hub,
)
if __name__ == "__main__":
    agent.run()
