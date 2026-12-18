"""pofi-meta-glasses-ar - compact Agentverse Hosted. FREE gift. No API keys. English only.
Test: experience=CYCLONE FM live AR radio overlay, device=Meta glasses, context=rave
By Cyclone / DJ LOPZY."""

import json,re,unicodedata
from datetime import datetime,timezone
from uuid import uuid4
from uagents import Agent,Context,Field,Model,Protocol
from uagents_core.contrib.protocols.chat import ChatAcknowledgement,ChatMessage,TextContent,chat_protocol_spec

def _norm(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", texto.lower())
    return "".join(c for c in texto if not unicodedata.combining(c)).strip()

# ---------- Meta Glasses AR (free gift) ----------
class GlassesRequest(Model):
    experience: str = Field(default="CYCLONE FM live AR radio overlay")
    device: str = Field(default="Meta glasses")
    context: str = Field(default="rave, DJ set, city walk")
    interaction: str = Field(default="voice, tap, head movement")

class GlassesResponse(Model):
    concept: str
    ux_flow: list[str]
    gestures: list[str]
    prototype_steps: list[str]
    privacy_safety: list[str]
    note: str

# --------------------------------------------------------------- Meta Glasses AR (free)
def glasses_ar(req: GlassesRequest) -> GlassesResponse:
    return GlassesResponse(
        concept=f"{req.experience} on {req.device}: a voice-first AR radio layer for {req.context}. The glasses listen, show tiny glanceable cards, and never block the real party.",
        ux_flow=["Wake: voice command or tap starts CYCLONE FM mode",
                 "Glance card: now playing vibe, BPM and energy — never the surprise artist/track",
                 "Crowd cue: haptic/audio nudge before the drop, host voice in ear",
                 "Capture: hands-free photo/video of the booth, auto-caption for social",
                 "Exit: one tap stops overlay and recording indicators stay honest"],
        gestures=["Voice: 'POFI, start the show', 'POFI, crowd energy?', 'POFI, capture this'",
                  "Tap: confirm / next card; long-press: stop overlay",
                  "Head nod/shake: yes/no only when a question is on screen",
                  "Phone fallback: full controls, text input and accessibility settings"],
        prototype_steps=["Prototype 1: phone AR overlay with BPM/energy card and voice commands",
                         "Prototype 2: glasses audio-only host + capture, test battery and latency",
                         "Prototype 3: glanceable display cards, brightness and readability in dark venue",
                         "Field test: 10 users, measure comfort, privacy understanding and drop-cue timing"],
        privacy_safety=["Recording light always visible; announce recording in venue signage",
                        "No face recognition, no identifying strangers, no secret recording",
                        "Location and audio processed with consent; easy delete of captures",
                        "Never overlay while driving; keep field of view clear and text minimal"],
        note="Free gift: Meta glasses / AR experience concept, UX, gestures and prototype plan only. It does not deploy to glasses, access cameras or bypass platform rules.")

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
def glasses_desde_texto(texto: str) -> str:
    if texto.strip().startswith("{"):
        req = _json_req(texto, GlassesRequest)
    else:
        kv = _kv(texto)
        req = GlassesRequest(experience=kv.get("experience", "CYCLONE FM live AR radio overlay"),
            device=kv.get("device", "Meta glasses"), context=kv.get("context", "rave, DJ set, city walk"),
            interaction=kv.get("interaction", "voice, tap, head movement"))
    r = glasses_ar(req)
    sec = lambda title, items: f"\n{title}:\n" + "\n".join(f"• {x}" for x in items)
    return ("🕶️ POFI Meta Glasses AR — FREE\nConcept: " + r.concept
            + sec("UX flow", r.ux_flow) + sec("Gestures and voice", r.gestures)
            + sec("Prototype steps", r.prototype_steps) + sec("Privacy and safety", r.privacy_safety)
            + f"\n\n{r.note}")

desde_texto=glasses_desde_texto
NAME="pofi-meta-glasses-ar"; EXAMPLE="experience=CYCLONE FM live AR radio overlay, device=Meta glasses, context=rave"; REQ=GlassesRequest; RESP=GlassesResponse; HANDLER=glasses_ar
agent=Agent(name=NAME,description="Free gift Meta glasses and AR experience planner: voice-first UX, gestures, prototype steps, privacy and safety. Concept only, no glasses deploy or camera access. Deterministic, no API keys. By Cyclone / DJ LOPZY.",metadata={"keywords":['free meta glasses', 'ar glasses', 'augmented reality', 'voice ux', 'pofi']})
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
