"""pofi-cover-director — sellable POFI agent, English replies, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import cover_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import cover_director
from pofi_radio.models import CoverRequest, CoverResponse

agent = crear_agente(
    nombre="pofi-cover-director",
    descripcion="Cover art director for DJs, singers and producers: concept, image prompt, typography, color palette, formats and checklist. Direction only, does not generate images. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8113, semilla_env="POFI_COVER_SEED",
    manejar_texto=cover_desde_texto,
    modelo_req=CoverRequest, modelo_resp=CoverResponse, manejar_modelo=cover_director,
)
if __name__ == "__main__":
    agent.run()
