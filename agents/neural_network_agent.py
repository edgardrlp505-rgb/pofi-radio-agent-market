"""POFI Neural Network — 3 credits, English, no API keys."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from pofi_radio.chat import neural_network_desde_texto
from pofi_radio.factory import crear_agente
from pofi_radio.logic import neural_network
from pofi_radio.models import BuilderRequest, BuilderResponse
agent = crear_agente(
    nombre="pofi-neural-network",
    descripcion="3 credits POFI Neural Network: visual neural network architecture with nodes, memory, learning loop, blueprint and example code. Plans/specs only, no final training. Deterministic, no API keys. By Cyclone / DJ LOPZY.",
    puerto=8146, semilla_env="POFI_NEURAL_NETWORK_SEED",
    manejar_texto=neural_network_desde_texto,
    modelo_req=BuilderRequest, modelo_resp=BuilderResponse, manejar_modelo=neural_network,
)
if __name__ == "__main__":
    agent.run()
