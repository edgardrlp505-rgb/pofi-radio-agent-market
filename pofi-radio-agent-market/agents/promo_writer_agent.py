"""pofi-promo-writer — sellable POFI agent, English replies, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import promo_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import promo_writer
from pofi_radio.models import PromoRequest, PromoResponse

agent = crear_agente(
    nombre="pofi-promo-writer",
    descripcion="Announcer voice for an autonomous radio assistant: promo copy, headlines, captions and hashtags in English, hype without revealing the surprise. It communicates and delegates the moment, not just replies. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8106, semilla_env="POFI_PROMO_SEED",
    manejar_texto=promo_desde_texto,
    modelo_req=PromoRequest, modelo_resp=PromoResponse, manejar_modelo=promo_writer,
)
if __name__ == "__main__":
    agent.run()
