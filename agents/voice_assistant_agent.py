"""pofi-voice-assistant — sellable POFI agent, English replies, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import voice_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import voice_assistant
from pofi_radio.models import VoiceRequest, VoiceResponse

agent = crear_agente(
    nombre="pofi-voice-assistant",
    descripcion="Voice assistant for radio, studio and home commands: intent detection, safe delegation, spoken reply and explicit confirmation for sensitive actions. Does not control real devices without a connected integration. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8118, semilla_env="POFI_VOICE_SEED",
    manejar_texto=voice_desde_texto,
    modelo_req=VoiceRequest, modelo_resp=VoiceResponse, manejar_modelo=voice_assistant,
)
if __name__ == "__main__":
    agent.run()
