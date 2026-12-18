"""pofi-task-agent — sellable POFI agent, English replies, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import task_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import task_agent
from pofi_radio.models import TaskRequest, TaskResponse

agent = crear_agente(
    nombre="pofi-task-agent",
    descripcion="Task agent: turns a command into prioritized tasks with owners, verification evidence and risks. Planning protocol only; execution through connected agents and human confirmation for sensitive steps. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8117, semilla_env="POFI_TASK_SEED",
    manejar_texto=task_desde_texto,
    modelo_req=TaskRequest, modelo_resp=TaskResponse, manejar_modelo=task_agent,
)
if __name__ == "__main__":
    agent.run()
