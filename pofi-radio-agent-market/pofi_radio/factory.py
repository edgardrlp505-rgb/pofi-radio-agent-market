"""uAgents agent factory with Agent Chat Protocol (ASI:One) + structured
Pydantic protocol. Official docs:
https://docs.agentverse.ai/documentation/getting-started/enable-chat-protocol
"""
from __future__ import annotations

import os
from datetime import datetime, timezone
from uuid import uuid4

from uagents import Agent, Context, Protocol
from uagents_core.registration import AgentRegistrationPolicy
from uagents_core.contrib.protocols.chat import (
    ChatAcknowledgement,
    ChatMessage,
    TextContent,
    chat_protocol_spec,
)


class _SinRegistro(AgentRegistrationPolicy):
    """Local/offline demo only: no Almanac registration (POFI_LOCAL_ONLY=1)."""
    async def register(self, *args, **kwargs):
        return None


def _texto_chat(texto: str) -> ChatMessage:
    return ChatMessage(
        timestamp=datetime.now(timezone.utc),
        msg_id=uuid4(),
        content=[TextContent(type="text", text=texto)],
    )


def crear_agente(*, nombre: str, descripcion: str, puerto: int,
                 semilla_env: str, manejar_texto, modelo_req, modelo_resp,
                 manejar_modelo) -> Agent:
    """manejar_texto: str->str (ASI:One chat handler).
    manejar_modelo: request model->response model (agent-to-agent)."""
    if os.environ.get("POFI_HOSTED") == "1":
        # Agentverse Hosted Agent: the platform provides identity/hosting.
        agent = Agent(name=nombre, description=descripcion)
        _incluir(agent, nombre, manejar_texto, modelo_req, modelo_resp, manejar_modelo)
        return agent
    agent = Agent(
        name=nombre,
        description=descripcion,
        port=puerto,
        # Seed from the environment: never hardcode the real one or upload it to a repo.
        seed=os.environ.get(semilla_env, f"dev-only-{nombre}-cambiar-en-produccion"),
        endpoint=[f"http://127.0.0.1:{puerto}/submit"],
        mailbox=os.environ.get("POFI_MAILBOX", "0") == "1",
        registration_policy=_SinRegistro() if os.environ.get("POFI_LOCAL_ONLY") == "1" else None,
        publish_agent_details=True,
    )

    _incluir(agent, nombre, manejar_texto, modelo_req, modelo_resp, manejar_modelo)
    return agent


def _incluir(agent, nombre, manejar_texto, modelo_req, modelo_resp, manejar_modelo):
    chat = Protocol(spec=chat_protocol_spec)

    @chat.on_message(ChatMessage)
    async def _chat(ctx: Context, sender: str, msg: ChatMessage):
        await ctx.send(sender, ChatAcknowledgement(
            timestamp=datetime.now(timezone.utc),
            acknowledged_msg_id=msg.msg_id))
        texto = msg.text() or ""
        try:
            respuesta = manejar_texto(texto)
        except Exception as exc:  # a useful reply, never silence
            respuesta = f"I could not process that ({exc}). Check the example format in the README."
        await ctx.send(sender, _texto_chat(respuesta))

    @chat.on_message(ChatAcknowledgement)
    async def _ack(ctx: Context, sender: str, msg: ChatAcknowledgement):
        pass

    agent.include(chat, publish_manifest=True)

    estructurado = Protocol(name=f"{nombre}-structured", version="1.0.0")

    @estructurado.on_message(modelo_req, replies={modelo_resp})
    async def _estructurado(ctx: Context, sender: str, msg):
        await ctx.send(sender, manejar_modelo(msg))

    agent.include(estructurado, publish_manifest=True)

    @agent.on_event("startup")
    async def _inicio(ctx: Context):
        ctx.logger.info(f"{nombre} ready. Address: {agent.address}")

    return agent
