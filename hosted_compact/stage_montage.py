"""pofi-stage-montage - compact Agentverse Hosted. FREE gift. No API keys. English only.
Test: event=CYCLONE FM warehouse rave, venue=warehouse, capacity=600, stage_width_m=8
By Cyclone / DJ LOPZY."""

import json,re,unicodedata
from datetime import datetime,timezone
from uuid import uuid4
from uagents import Agent,Context,Field,Model,Protocol
from uagents_core.contrib.protocols.chat import ChatAcknowledgement,ChatMessage,TextContent,chat_protocol_spec

def _norm(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", texto.lower())
    return "".join(c for c in texto if not unicodedata.combining(c)).strip()

# ---------- Stage Montage (free gift) ----------
class StageRequest(Model):
    event: str = Field(default="CYCLONE FM warehouse rave")
    venue: str = Field(default="warehouse")
    capacity: int = Field(default=600, ge=10, le=100000)
    stage_width_m: float = Field(default=8, gt=2, le=100)
    show: str = Field(default="DJ, lasers, LED wall, haze")

class StageResponse(Model):
    rig: list[str]
    lighting: list[str]
    sound: list[str]
    schedule: list[str]
    safety_checklist: list[str]
    note: str

# --------------------------------------------------------------- Stage Montage (free)
def stage_montage(req: StageRequest) -> StageResponse:
    return StageResponse(
        rig=[f"Stage deck: {req.stage_width_m:g} m wide, 4-6 m deep, 0.6-1.0 m high, stairs both sides with handrail",
             "DJ table center, CDJs/controller at 1.0-1.1 m height, backup laptop and USBs ready",
             "Lighting truss: front wash + back beams + lasers above crowd head height, safety cables on every fixture",
             "LED wall or projection behind DJ, content 16:9, brightness checked against haze",
             "Backline power: separate audio and lighting circuits, labeled distro, spare cables"],
        lighting=["Wash: ultraviolet/cyan base for POFI identity, warm amber accents for faces",
                  "Beams/lasers: slow sweeps in breaks, fast hits only on drops, never into eyes at close range",
                  "Strobe: short bursts only, warning at entry for photosensitive guests",
                  "House lights: emergency override reachable by stage manager in one action"],
        sound=[f"PA sized for {req.capacity} people in a {req.venue}: mains flown or stacked with delay fills if depth > 25 m",
               "Subs centered or cardioid, crossover and limiter set before doors",
               "DJ monitor: one wedge or booth monitor per side, independent volume",
               "Soundcheck: pink noise, walk the floor, fix dead spots before doors; respect local dB limit"],
        schedule=["T-8h: rig, truss, power, PA hang/stack", "T-5h: lighting focus, LED content, lasers",
                  "T-3h: soundcheck, DJ changeover test, backup playback test",
                  "T-1h: safety walk, exits, cable ramps, signs, radios",
                  "Show: stage manager calls cues; one person owns stop-show authority",
                  "Load-out: house lights up, crowd out first, then de-rig"],
        safety_checklist=["Truss/rigging inspected by qualified rigger; no DIY flown loads",
                          "Fire exits clear, extinguishers visible, occupancy counted",
                          "Lasers/strobe/haze comply with venue and local rules",
                          "Cables ramped, distro labeled, liquids away from power",
                          "Medical/security/comms plan agreed before doors"],
        note="Free gift: stage montage plan, rig/lighting/sound lists and safety checklist only. Rigging, electrical and laser work must be done by qualified professionals.")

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
def stage_desde_texto(texto: str) -> str:
    if texto.strip().startswith("{"):
        req = _json_req(texto, StageRequest)
    else:
        kv = _kv(texto)
        req = StageRequest(event=kv.get("event", "CYCLONE FM warehouse rave"),
            venue=kv.get("venue", "warehouse"), capacity=int(kv.get("capacity", 600)),
            stage_width_m=float(kv.get("stage_width_m", kv.get("stage_width", 8))),
            show=kv.get("show", "DJ, lasers, LED wall, haze"))
    r = stage_montage(req)
    sec = lambda title, items: f"\n{title}:\n" + "\n".join(f"• {x}" for x in items)
    return ("🎪 POFI Stage Montage — FREE" + sec("Rig", r.rig) + sec("Lighting", r.lighting)
            + sec("Sound", r.sound) + sec("Schedule", r.schedule)
            + sec("Safety checklist", r.safety_checklist) + f"\n\n{r.note}")

desde_texto=stage_desde_texto
NAME="pofi-stage-montage"; EXAMPLE="event=CYCLONE FM warehouse rave, venue=warehouse, capacity=600, stage_width_m=8"; REQ=StageRequest; RESP=StageResponse; HANDLER=stage_montage
agent=Agent(name=NAME,description="Free gift stage montage planner for DJ events: rig, lighting, sound, schedule and safety checklist. Qualified professionals must rig and wire. Deterministic, no API keys. By Cyclone / DJ LOPZY.",metadata={"keywords":['free stage design', 'stage montage', 'rigging plan', 'lighting', 'sound', 'pofi']})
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
