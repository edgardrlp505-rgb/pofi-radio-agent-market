"""POFI Trend Scout — booth signals and set themes by genre/city/vibe."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import trend_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import trend_scout
from pofi_radio.models import TrendRequest, TrendResponse

agent = crear_agente(
    nombre="pofi-trend-scout",
    descripcion="DJ set trend scout: genre, city and vibe in; booth signals, set themes, BPM range and energy arc out. Local deterministic logic, no API keys. By Cyclone / DJ LOPZY (POFI / CYCLONE FM).",
    puerto=8101, semilla_env="POFI_TREND_SEED",
    manejar_texto=trend_desde_texto,
    modelo_req=TrendRequest, modelo_resp=TrendResponse, manejar_modelo=trend_scout,
)
if __name__ == "__main__":
    agent.run()
