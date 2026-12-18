"""pofi-architecture-planner - compact Agentverse Hosted. FREE gift. No API keys. English only.
Test: space=warehouse rave venue, width_m=30, depth_m=20, capacity=600, style=industrial acid rave
By Cyclone / DJ LOPZY."""

import json,re,unicodedata
from datetime import datetime,timezone
from uuid import uuid4
from uagents import Agent,Context,Field,Model,Protocol
from uagents_core.contrib.protocols.chat import ChatAcknowledgement,ChatMessage,TextContent,chat_protocol_spec

def _norm(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", texto.lower())
    return "".join(c for c in texto if not unicodedata.combining(c)).strip()

# ---------- Architecture Planner (free gift) ----------
class ArchitectureRequest(Model):
    space: str = Field(default="warehouse rave venue")
    purpose: str = Field(default="DJ stage, dance floor, bar and chill zone")
    width_m: float = Field(default=30, gt=3, le=500)
    depth_m: float = Field(default=20, gt=3, le=500)
    capacity: int = Field(default=600, ge=10, le=100000)
    style: str = Field(default="industrial acid rave")

class ArchitectureResponse(Model):
    concept: str
    layout: list[str]
    measurements: list[str]
    flow: list[str]
    safety: list[str]
    note: str

# --------------------------------------------------------------- Architecture Planner (free)
def architecture_planner(req: ArchitectureRequest) -> ArchitectureResponse:
    area = req.width_m * req.depth_m
    density = req.capacity / area if area else 0
    dance = round(area * 0.55); stage = round(area * 0.15)
    return ArchitectureResponse(
        concept=f"{req.style} {req.space}: {req.purpose}. One clear focal stage, one dance floor, quiet edges for bar/chill, service spine hidden behind the stage.",
        layout=[f"Stage/DJ zone: {stage} m2 at the short end, centered, raised 0.6-1.0 m, backstage behind it",
                f"Dance floor: {dance} m2 in front of stage, no columns inside the main sight cone",
                "Bar and chill: along both long walls, outside the dance-floor flow",
                "Entry, coat check and toilets: near entry, never crossing the dance floor",
                "FOH/sound desk: center-rear of dance floor with clear sight to stage",
                "Emergency exits: at least two opposite sides, marked and never blocked"],
        measurements=[f"Footprint: {req.width_m:g} x {req.depth_m:g} m = {area:g} m2",
                      f"Capacity target: {req.capacity} people = {density:.2f} people/m2 overall",
                      "Comfort guide: dance floor 0.7-1.0 m2/person; above 1.5 people/m2 feels packed",
                      "Ceiling: 4 m minimum for lighting truss and haze; 5-6 m preferred",
                      "Corridors: 1.8 m minimum main flow, 1.2 m secondary, doors 0.9 m clear"],
        flow=["Arrival: entry -> wristband -> coat check -> bar edge -> dance floor",
              "Peak: bar queues stay on walls; runners use the service spine, not the floor",
              "Exit: two directions, lit signs, no merchandise or cables in exit paths"],
        safety=["Verify local occupancy, fire exits, alarms and permits with the venue and authority",
                "No open flame; haze only if detectors/venue allow it",
                "Cable ramps everywhere the public walks; distro and breakers labeled",
                "This is a planning concept, not a stamped architectural or structural design"],
        note="Free gift: architecture concept, layout, measurements and flow plan only. It does not replace a licensed architect, engineer, venue approval or permits.")

ALIASES = {"genre": "genero", "city": "ciudad", "minutes": "minutos",
           "context": "contexto", "energy": "energia",
           "surprise_artist": "artista_sorpresa",
           "surprise_track": "tema_sorpresa", "name": "nombre",
           "key": "clave", "duration_sec": "duracion_seg",
           "starting_energy": "energia_inicial", "peak_energy": "energia_pico"}
ASKS_TO_REVEAL = ("reveal", "who is next", "who's next", "what song",
                  "what track", "name the artist", "tell me the artist",
                  "spoiler", "revela", "quien viene", "que tema",
                  "que cancion", "nombre del artista")


def _norm(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", texto.lower())
    return "".join(c for c in texto if not unicodedata.combining(c))


def _kv(texto: str) -> dict[str, str]:
    kv = {k.strip().lower(): v.strip()
          for k, v in re.findall(r"(\w+)\s*=\s*([^,;\n]+)", texto)}
    for en, es in ALIASES.items():
        if en in kv and es not in kv:
            kv[es] = kv[en]
    return kv


def _json_req(texto: str, modelo):
    data = json.loads(texto)
    if isinstance(data, dict):
        for en, es in ALIASES.items():
            if en in data and es not in data:
                data[es] = data.pop(en)
        for track in data.get("tracks", []) or []:
            if isinstance(track, dict):
                for en, es in ALIASES.items():
                    if en in track and es not in track:
                        track[es] = track.pop(en)
    return modelo(**data)
def architecture_desde_texto(texto: str) -> str:
    if texto.strip().startswith("{"):
        req = _json_req(texto, ArchitectureRequest)
    else:
        kv = _kv(texto)
        req = ArchitectureRequest(space=kv.get("space", "warehouse rave venue"),
            purpose=kv.get("purpose", "DJ stage, dance floor, bar and chill zone"),
            width_m=float(kv.get("width_m", kv.get("width", 30))),
            depth_m=float(kv.get("depth_m", kv.get("depth", 20))),
            capacity=int(kv.get("capacity", 600)), style=kv.get("style", "industrial acid rave"))
    r = architecture_planner(req)
    sec = lambda title, items: f"\n{title}:\n" + "\n".join(f"• {x}" for x in items)
    return ("🏗️ POFI Architecture Planner — FREE\nConcept: " + r.concept
            + sec("Layout", r.layout) + sec("Measurements", r.measurements)
            + sec("Flow", r.flow) + sec("Safety", r.safety) + f"\n\n{r.note}")

desde_texto=architecture_desde_texto
NAME="pofi-architecture-planner"; EXAMPLE="space=warehouse rave venue, width_m=30, depth_m=20, capacity=600, style=industrial acid rave"; REQ=ArchitectureRequest; RESP=ArchitectureResponse; HANDLER=architecture_planner
agent=Agent(name=NAME,description="Free gift architecture planner for venues, stages and creative spaces: layout, measurements, people flow and safety concept. Planning only, not a stamped design. Deterministic, no API keys. By Cyclone / DJ LOPZY.",metadata={"keywords":['free architecture', 'venue design', 'stage layout', 'floor plan', 'pofi']})
chat=Protocol(spec=chat_protocol_spec)
@chat.on_message(ChatMessage)
async def on_chat(ctx:Context,sender:str,msg:ChatMessage):
    await ctx.send(sender,ChatAcknowledgement(timestamp=datetime.now(timezone.utc),acknowledged_msg_id=msg.msg_id))
    try: respuesta=desde_texto(msg.text() or "")
    except Exception as e: respuesta=f"I could not process that ({e}). Try: {EXAMPLE}"
    await ctx.send(sender,ChatMessage(timestamp=datetime.now(timezone.utc),msg_id=uuid4(),content=[TextContent(type="text",text=respuesta)]))
@chat.on_message(ChatAcknowledgement)
async def on_ack(ctx:Context,sender:str,msg:ChatAcknowledgement): pass
agent.include(chat,publish_manifest=True)
structured=Protocol(name=NAME+"-structured",version="1.0.0")
@structured.on_message(REQ,replies={RESP})
async def on_structured(ctx:Context,sender:str,msg): await ctx.send(sender,HANDLER(msg))
agent.include(structured,publish_manifest=True)
if __name__=="__main__": agent.run()
