"""pofi-lyric-hook — sellable POFI agent, English replies, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import lyric_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import lyric_hook
from pofi_radio.models import LyricRequest, LyricResponse

agent = crear_agente(
    nombre="pofi-lyric-hook",
    descripcion="Lyric hook writer for singers, rappers, DJs and hosts: original hook lines, verse start, song structure, rhyme scheme and performance tips. Text only. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8114, semilla_env="POFI_LYRIC_SEED",
    manejar_texto=lyric_desde_texto,
    modelo_req=LyricRequest, modelo_resp=LyricResponse, manejar_modelo=lyric_hook,
)
if __name__ == "__main__":
    agent.run()
