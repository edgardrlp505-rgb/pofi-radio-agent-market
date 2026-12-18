"""pofi-autonomous-assistant — sellable POFI agent, English replies, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import assistant_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import autonomous_assistant
from pofi_radio.models import AssistantRequest, AssistantResponse

agent = crear_agente(
    nombre="pofi-autonomous-assistant",
    descripcion="Autonomous assistant brain with improvements: receives a goal, plans, remembers context, delegates to POFI specialists agent-to-agent, verifies with a checklist and names the next action. Sensitive steps need human confirmation. It does not control real devices or accounts without integration. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8116, semilla_env="POFI_ASSISTANT_SEED",
    manejar_texto=assistant_desde_texto,
    modelo_req=AssistantRequest, modelo_resp=AssistantResponse, manejar_modelo=autonomous_assistant,
)
if __name__ == "__main__":
    agent.run()
