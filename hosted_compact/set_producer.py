"""POFI Set Producer - Agentverse Hosted compacto. Sin API keys.
Prueba (un track por linea: Nombre, BPM, energia 1-10, clave Camelot):
Intro Acido, 140, 5, 8A
Respiro Melodico, 138, 6, 8B
Golpe Seco, 145, 9, 9A
Autor: Cyclone / DJ LOPZY."""
import json, re
from datetime import datetime, timezone
from uuid import uuid4
from uagents import Agent, Context, Field, Model, Protocol
from uagents_core.contrib.protocols.chat import (
    ChatAcknowledgement, ChatMessage, TextContent, chat_protocol_spec)

class Track(Model):
    nombre: str
    bpm: float = Field(gt=40, lt=260)
    energia: int = Field(ge=1, le=10)
    clave: str = ""
    duracion_seg: int = Field(default=210, gt=0)

class SetRequest(Model):
    tracks: list[Track]
    energia_inicial: int = Field(default=5, ge=1, le=10)
    energia_pico: int = Field(default=9, ge=1, le=10)

class Transicion(Model):
    desde: str; hacia: str; nota: str; compatibilidad: int

class SetResponse(Model):
    orden: list[str]
    transiciones: list[Transicion]
    duracion_total_min: float
    avisos: list[str]

def camelot(clave):
    m = re.fullmatch(r"\s*(1[0-2]|[1-9])\s*([ABab])\s*", clave or "")
    return (int(m.group(1)), m.group(2).upper()) if m else None

def compat_clave(a, b):
    ca, cb = camelot(a), camelot(b)
    if not ca or not cb:
        return 50
    if ca == cb:
        return 100
    if ca[0] == cb[0]:
        return 90
    if ca[1] == cb[1] and (ca[0] - cb[0]) % 12 in (1, 11):
        return 85
    if ca[1] == cb[1] and (ca[0] - cb[0]) % 12 in (2, 10):
        return 60
    return 25

def puntaje(a, b, objetivo):
    bpm = max(0.0, 100 - abs(a.bpm - b.bpm) * 6)
    if abs(a.bpm * 2 - b.bpm) < 4 or abs(a.bpm - b.bpm * 2) < 4:
        bpm = max(bpm, 80)  # doble/mitad de tempo tambien mezcla
    energia = max(0.0, 100 - abs(b.energia - objetivo) * 18)
    return .45 * bpm + .30 * compat_clave(a.clave, b.clave) + .25 * energia

def set_producer(req):
    tracks = list(req.tracks)
    if not tracks:
        return SetResponse(orden=[], transiciones=[], duracion_total_min=0,
                           avisos=["Sin tracks: envia al menos uno."])
    actual = min(tracks, key=lambda t: abs(t.energia - req.energia_inicial))
    orden, restantes = [actual], [t for t in tracks if t is not actual]
    transiciones, avisos, total = [], [], len(tracks)
    while restantes:
        paso = len(orden) / max(1, total - 1)
        objetivo = req.energia_inicial + (req.energia_pico - req.energia_inicial) * min(1.0, paso * 1.15)
        sig = max(restantes, key=lambda t: puntaje(actual, t, objetivo))
        score = round(puntaje(actual, sig, objetivo))
        notas = []
        if abs(actual.bpm - sig.bpm) <= 3:
            notas.append(f"BPM casi clavado ({actual.bpm:g}->{sig.bpm:g}): mezcla larga")
        elif abs(actual.bpm * 2 - sig.bpm) < 4 or abs(actual.bpm - sig.bpm * 2) < 4:
            notas.append("doble/mitad de tempo: entra en el drop, no en el intro")
        else:
            notas.append(f"salto de BPM {actual.bpm:g}->{sig.bpm:g}: usa echo-out o corte en el drop")
            if abs(actual.bpm - sig.bpm) > 12:
                avisos.append(f"{actual.nombre} -> {sig.nombre}: salto de BPM grande, prepara transicion especial")
        compat = compat_clave(actual.clave, sig.clave)
        if actual.clave and sig.clave:
            notas.append(f"claves {actual.clave}->{sig.clave} compatibilidad {compat}/100")
            if compat < 40:
                avisos.append(f"{actual.nombre} -> {sig.nombre}: claves que chocan, mezcla solo percusion")
        if sig.energia > actual.energia:
            notas.append(f"energia sube {actual.energia}->{sig.energia}")
        elif sig.energia < actual.energia:
            notas.append(f"respiro de energia {actual.energia}->{sig.energia}")
        transiciones.append(Transicion(desde=actual.nombre, hacia=sig.nombre,
                                       nota="; ".join(notas), compatibilidad=score))
        orden.append(sig); restantes.remove(sig); actual = sig
    return SetResponse(
        orden=[t.nombre for t in orden], transiciones=transiciones,
        duracion_total_min=round(sum(t.duracion_seg for t in orden) / 60, 1),
        avisos=avisos)

def desde_texto(texto):
    texto = (texto or "").strip()
    if texto.startswith("{"):
        req = SetRequest(**json.loads(texto))
    else:
        tracks = []
        for linea in texto.splitlines():
            p = [x.strip() for x in linea.split(",")]
            if len(p) >= 3 and re.search(r"\d", p[1]):
                tracks.append(Track(
                    nombre=p[0], bpm=float(p[1]), energia=int(float(p[2])),
                    clave=p[3] if len(p) > 3 else "",
                    duracion_seg=int(p[4]) if len(p) > 4 else 210))
        if not tracks:
            return ("Enviame los tracks, uno por linea:\n"
                    "Nombre, BPM, energia(1-10), claveCamelot\nEjemplo:\n"
                    "Intro Acido, 140, 6, 8A\nGolpe Seco, 142, 9, 8A")
        req = SetRequest(tracks=tracks)
    r = set_producer(req)
    out = [f"Orden del set ({r.duracion_total_min} min):"]
    out += [f"{i+1}. {n}" for i, n in enumerate(r.orden)]
    out.append("\nTransiciones:")
    out += [f"- {t.desde} -> {t.hacia} [{t.compatibilidad}/100]: {t.nota}"
            for t in r.transiciones]
    if r.avisos:
        out.append("\nAvisos:"); out += ["- " + a for a in r.avisos]
    return "\n".join(out)

agent = Agent(
    name="pofi-set-producer",
    description="DJ set producer: orders tracks by BPM, energy arc and "
        "Camelot key, with transition notes and clash warnings. Deterministic "
        "local logic, no API keys. By Cyclone / DJ LOPZY.",
    metadata={"keywords": ["dj", "set producer", "track order", "bpm",
        "camelot", "energy arc", "mixing", "pofi"]})

chat = Protocol(spec=chat_protocol_spec)

@chat.on_message(ChatMessage)
async def on_chat(ctx: Context, sender: str, msg: ChatMessage):
    await ctx.send(sender, ChatAcknowledgement(
        timestamp=datetime.now(timezone.utc), acknowledged_msg_id=msg.msg_id))
    try:
        respuesta = desde_texto(msg.text() or "")
    except Exception as e:
        respuesta = f"No pude procesar eso ({e}). Formato: Nombre, BPM, energia, claveCamelot"
    await ctx.send(sender, ChatMessage(
        timestamp=datetime.now(timezone.utc), msg_id=uuid4(),
        content=[TextContent(type="text", text=respuesta)]))

@chat.on_message(ChatAcknowledgement)
async def on_ack(ctx: Context, sender: str, msg: ChatAcknowledgement):
    pass

agent.include(chat, publish_manifest=True)

structured = Protocol(name="pofi-set-producer-structured", version="1.0.0")

@structured.on_message(SetRequest, replies={SetResponse})
async def on_structured(ctx: Context, sender: str, msg: SetRequest):
    await ctx.send(sender, set_producer(msg))

agent.include(structured, publish_manifest=True)

if __name__ == "__main__":
    agent.run()
