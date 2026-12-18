"""pofi-unity-builder - compact Agentverse Hosted. FREE gift. No API keys. English only.
Test: project=POFI virtual rave club, platform=Meta Quest and PC, style=acid warehouse
By Cyclone / DJ LOPZY."""

import json,re,unicodedata
from datetime import datetime,timezone
from uuid import uuid4
from uagents import Agent,Context,Field,Model,Protocol
from uagents_core.contrib.protocols.chat import ChatAcknowledgement,ChatMessage,TextContent,chat_protocol_spec

def _norm(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", texto.lower())
    return "".join(c for c in texto if not unicodedata.combining(c)).strip()

# ---------- Unity Builder (free gift) ----------
class UnityRequest(Model):
    project: str = Field(default="POFI virtual rave club")
    platform: str = Field(default="Meta Quest and PC")
    features: str = Field(default="DJ booth, crowd, lasers, music sync, avatar")
    style: str = Field(default="acid warehouse")

class UnityResponse(Model):
    scene_plan: list[str]
    scripts: list[str]
    xr_setup: list[str]
    optimization: list[str]
    build_checklist: list[str]
    note: str

# --------------------------------------------------------------- Unity Builder (free)
def unity_builder(req: UnityRequest) -> UnityResponse:
    return UnityResponse(
        scene_plan=[f"Scene: {req.project} ({req.style}) — entry, dance floor, DJ booth, stage, chill zone",
                    "Prefabs: Booth, SpeakerStack, TrussLight, LaserBeam, CrowdAgent, LEDWall, Bar",
                    "Lighting: baked ambient + real-time spot/beam lights with light cookies",
                    "Audio: AudioSource at booth, spatial blend, mixer groups Music/Voice/FX/UI",
                    "Timeline: intro, build, drop, breakdown cues synced to BPM"],
        scripts=["BpmClock.cs: beat events from BPM, drives lights, crowd bounce and LED pulses",
                 "CrowdAgent.cs: simple steering + bounce on beat, LOD by distance",
                 "LaserRig.cs: rotate/sweep beams, color palette, strobe safety limiter",
                 "DjBoothInteract.cs: grab faders/buttons in XR, haptics on beat drop",
                 "ShowDirector.cs: cue list, scene states, emergency house-light override"],
        xr_setup=[f"Platform target: {req.platform}; use OpenXR + XR Interaction Toolkit",
                  "Quest: single-pass instanced rendering, foveated rendering, 72/90 Hz target",
                  "Comfort: teleport + snap turn options, vignette on smooth move, seated mode",
                  "Meta glasses/AR companion: lightweight overlay scene, voice-first, no heavy shaders"],
        optimization=["Keep draw calls low: GPU instancing for crowd and lights, texture atlases",
                      "Bake static lighting; limit real-time shadow-casting lights to 1-2",
                      "LOD groups on booth/stacks; occlusion culling for backstage/bar zones",
                      "Profile with Unity Profiler on device, not only in editor"],
        build_checklist=["Android/Quest build: IL2CPP, ARM64, Vulkan, correct package id and icons",
                         "PC build: resolution/quality presets, controller + keyboard fallback",
                         "Test on real headset: frame rate, comfort, audio sync, recentering",
                         "Store assets: screenshots, trailer, privacy policy, age rating"],
        note="Free gift: Unity scene/script/XR/optimization plan with example architecture only. It does not build, compile or deploy a Unity project or headset app.")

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
def unity_desde_texto(texto: str) -> str:
    if texto.strip().startswith("{"):
        req = _json_req(texto, UnityRequest)
    else:
        kv = _kv(texto)
        req = UnityRequest(project=kv.get("project", "POFI virtual rave club"),
            platform=kv.get("platform", "Meta Quest and PC"),
            features=kv.get("features", "DJ booth, crowd, lasers, music sync, avatar"),
            style=kv.get("style", "acid warehouse"))
    r = unity_builder(req)
    sec = lambda title, items: f"\n{title}:\n" + "\n".join(f"• {x}" for x in items)
    return ("🎮 POFI Unity Builder — FREE" + sec("Scene plan", r.scene_plan)
            + sec("Scripts", r.scripts) + sec("XR setup", r.xr_setup)
            + sec("Optimization", r.optimization) + sec("Build checklist", r.build_checklist)
            + f"\n\n{r.note}")

desde_texto=unity_desde_texto
NAME="pofi-unity-builder"; EXAMPLE="project=POFI virtual rave club, platform=Meta Quest and PC, style=acid warehouse"; REQ=UnityRequest; RESP=UnityResponse; HANDLER=unity_builder
agent=Agent(name=NAME,description="Free gift Unity builder planner for virtual clubs and XR: scene plan, C# script architecture, Meta Quest XR setup, optimization and build checklist. Plan only, no build or deploy. Deterministic, no API keys. By Cyclone / DJ LOPZY.",metadata={"keywords":['free unity', 'unity xr', 'meta quest', 'virtual club', 'pofi']})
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
