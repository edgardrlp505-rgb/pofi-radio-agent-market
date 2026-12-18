"""pofi-3d-blueprint - compact Agentverse Hosted. FREE gift. No API keys. English only.
Test: project=POFI DJ booth and stage, style=industrial ultraviolet cyan, width_m=8, depth_m=5, height_m=4, tool=Blender
By Cyclone / DJ LOPZY."""

import json,re,unicodedata
from datetime import datetime,timezone
from uuid import uuid4
from uagents import Agent,Context,Field,Model,Protocol
from uagents_core.contrib.protocols.chat import ChatAcknowledgement,ChatMessage,TextContent,chat_protocol_spec

def _norm(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", texto.lower())
    return "".join(c for c in texto if not unicodedata.combining(c)).strip()

# ---------- 3D Blueprint (free gift) ----------
class BlueprintRequest(Model):
    project: str = Field(default="POFI DJ booth and stage")
    style: str = Field(default="industrial ultraviolet cyan")
    width_m: float = Field(default=8, gt=0.5, le=500)
    depth_m: float = Field(default=5, gt=0.5, le=500)
    height_m: float = Field(default=4, gt=0.5, le=200)
    tool: str = Field(default="Blender")

class BlueprintResponse(Model):
    views: list[str]
    dimensions: list[str]
    materials: list[str]
    modeling_steps: list[str]
    model_prompt: str
    export_checklist: list[str]
    note: str

# --------------------------------------------------------------- 3D Blueprint (free)
def blueprint_3d(req: BlueprintRequest) -> BlueprintResponse:
    return BlueprintResponse(
        views=["Top plan: footprint, doors, stage, dance floor, bar, exits with dimensions",
               "Front elevation: stage, DJ booth, LED wall, truss height, speaker stacks",
               "Side section: ceiling height, sight lines, speaker aim, lighting angles",
               "Isometric 3/4 view: hero shot for pitch and social media",
               "Walkthrough camera: entry -> dance floor -> booth -> backstage"],
        dimensions=[f"Overall: {req.width_m:g} m wide x {req.depth_m:g} m deep x {req.height_m:g} m high",
                    "DJ booth: 2.4 m wide x 0.8 m deep x 1.1 m high worktop",
                    "LED wall: 6 x 3 m at 3.5 m bottom edge if ceiling allows",
                    "Human scale figures: 1.75 m; door 0.9 x 2.1 m; stairs 0.18 m risers"],
        materials=["Matte black stage decks and booth front with ultraviolet edge light strips",
                   "Brushed metal truss, black speaker stacks, cyan accent panels",
                   "Concrete floor with marked dance-floor zone; haze for beam visibility",
                   "LED wall emissive content: POFI purple/cyan, no pure white full-screen flashes"],
        modeling_steps=[f"In {req.tool}: set units to meters, block out footprint and ceiling first",
                        "Model stage, booth, stacks, truss and LED wall as separate named objects",
                        "Add scale figures, doors and exits before details",
                        "Assign materials, then lighting: ambient low, booth key light, beam cones",
                        "Render top/front/side/isometric stills, then a 10-second walkthrough"],
        model_prompt=f"3D architectural visualization of {req.project}, {req.style}, {req.width_m:g}x{req.depth_m:g}x{req.height_m:g} meters, DJ booth center stage, LED wall, lighting truss, speaker stacks, warehouse rave, ultraviolet and cyan light, haze, scale people silhouettes, clean blueprint labels, isometric view, no text artifacts",
        export_checklist=["Export FBX/GLB with applied scale and named objects",
                          "Textures packed or in /textures folder, power-of-two sizes",
                          "Separate collision meshes for Unity/Unreal; LODs for crowd-facing props",
                          "PDF plan set: top, front, side, isometric with dimension labels"],
        note="Free gift: 3D blueprint plan, views, materials, modeling steps and prompt only. It does not render, model or export files for you.")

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
def blueprint_desde_texto(texto: str) -> str:
    if texto.strip().startswith("{"):
        req = _json_req(texto, BlueprintRequest)
    else:
        kv = _kv(texto)
        req = BlueprintRequest(project=kv.get("project", "POFI DJ booth and stage"),
            style=kv.get("style", "industrial ultraviolet cyan"),
            width_m=float(kv.get("width_m", kv.get("width", 8))),
            depth_m=float(kv.get("depth_m", kv.get("depth", 5))),
            height_m=float(kv.get("height_m", kv.get("height", 4))),
            tool=kv.get("tool", "Blender"))
    r = blueprint_3d(req)
    sec = lambda title, items: f"\n{title}:\n" + "\n".join(f"• {x}" for x in items)
    return ("📐 POFI 3D Blueprint — FREE" + sec("Views", r.views) + sec("Dimensions", r.dimensions)
            + sec("Materials", r.materials) + sec("Modeling steps", r.modeling_steps)
            + f"\n\nModel prompt:\n{r.model_prompt}" + sec("Export checklist", r.export_checklist)
            + f"\n\n{r.note}")

desde_texto=blueprint_desde_texto
NAME="pofi-3d-blueprint"; EXAMPLE="project=POFI DJ booth and stage, style=industrial ultraviolet cyan, width_m=8, depth_m=5, height_m=4, tool=Blender"; REQ=BlueprintRequest; RESP=BlueprintResponse; HANDLER=blueprint_3d
agent=Agent(name=NAME,description="Free gift 3D blueprint planner: views, dimensions, materials, modeling steps, model prompt and export checklist. Plan only, no rendering. Deterministic, no API keys. By Cyclone / DJ LOPZY.",metadata={"keywords":['free 3d blueprint', '3d design', 'blender', 'stage design', 'pofi']})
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
