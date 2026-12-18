"""pofi-voice-assistant - compact Agentverse Hosted. No API keys. English only.
Test: command=start the radio show and announce the surprise, context=studio
By Cyclone / DJ LOPZY."""

import json,re,unicodedata
from datetime import datetime,timezone
from uuid import uuid4
from uagents import Agent,Context,Field,Model,Protocol
from uagents_core.contrib.protocols.chat import ChatAcknowledgement,ChatMessage,TextContent,chat_protocol_spec

def _norm(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", texto.lower())
    return "".join(c for c in texto if not unicodedata.combining(c)).strip()

class VoiceRequest(Model):
    command: str = Field(default="start the radio show and announce the surprise without spoiling it")
    context: str = Field(default="studio")
    confirmed: bool = Field(default=False)

class VoiceResponse(Model):
    intent: str
    action: str
    safety: str
    confirmation_required: bool
    spoken_reply: str
    note: str

_SPECIALISTS = [
    (("trend", "genre", "city", "set theme"), "POFI Trend Scout", "scan genre, city and vibe; return BPM and energy arc"),
    (("host", "announce", "radio show", "locutor", "surprise"), "POFI Locutor", "write no-spoiler host copy"),
    (("order tracks", "track order", "playlist", "set list"), "POFI Set Producer", "order tracks by BPM, energy and Camelot key"),
    (("jingle", "slogan", "chant"), "POFI Jingle Hook", "create sonic identity, hook and chant"),
    (("crowd", "dancefloor", "audience energy"), "POFI Crowd Reader", "read crowd energy and choose the next DJ move"),
    (("promo", "caption", "hashtag", "social"), "POFI Promo Writer", "write promo copy and social captions"),
    (("mix", "muddy", "kick", "bass clash"), "POFI Mix Doctor", "diagnose mix problems with exact starting values"),
    (("vocal", "singer", "rapper", "microphone"), "POFI Vocal Chain", "build the vocal recording and processing chain"),
    (("master", "lufs", "loudness"), "POFI Mastering Coach", "set loudness target and mastering checklist"),
    (("daw", "ableton", "fl studio", "logic"), "POFI DAW Automator", "plan DAW template, routing and automation"),
    (("stem",), "POFI Stem Master", "balance stems and prepare stem-master checklist"),
    (("export", "metadata", "file name"), "POFI Export Pipeline", "prepare formats, names, metadata and folders"),
    (("cover", "artwork", "poster"), "POFI Cover Director", "direct cover concept, prompt and typography"),
    (("lyric", "hook", "verse"), "POFI Lyric Hook", "write original hook and song structure"),
    (("release", "launch", "playlist pitch"), "POFI Release Planner", "build release timeline, content and pitch"),
]
_SENSITIVE = ("delete", "erase", "format", "pay", "buy", "purchase", "spend", "password", "secret", "unlock", "publish", "send email", "transfer")
def _delegations(text: str) -> list[str]:
    low = _norm(text)
    found = [f"{name}: {job}" for keys, name, job in _SPECIALISTS if any(k in low for k in keys)]
    return found or ["POFI Task Agent: break the goal into owned, verifiable tasks",
                     "POFI Voice Assistant: turn the next safe step into a spoken command"]
def voice_assistant(req: VoiceRequest) -> VoiceResponse:
    cmd = _norm(req.command); ctx = _norm(req.context)
    sensitive = any(w in cmd for w in _SENSITIVE)
    if any(w in cmd for w in ("radio", "show", "announce", "surprise", "host")):
        intent, action = "radio_show_control", "Delegate to POFI Locutor + POFI Crowd Reader: announce with no spoiler and read crowd energy"
        reply = "On it. The surprise stays locked until it drops."
    elif any(w in cmd for w in ("mix", "vocal", "master", "record", "studio", "daw", "ableton", "logic", "fl studio")):
        intent, action = "studio_assistant", "Delegate to POFI Mix Doctor / Vocal Chain / Mastering Coach / DAW Automator with exact starting values"
        reply = "Studio mode. I will prepare the chain and checklist."
    elif any(w in cmd for w in ("light", "lights", "temperature", "door", "lock", "home", "room")):
        intent, action = "home_control_request", "Prepare the home action and require a connected home integration before executing"
        reply = "I can prepare that, but I need a connected home integration to execute it."
    elif any(w in cmd for w in ("remind", "schedule", "task", "plan", "organize")):
        intent, action = "task_planning", "Delegate to POFI Task Agent: priorities, owners and verification"
        reply = "Planned. I will track it until it is verified done."
    else:
        intent, action = "general_assistant", "Delegate to POFI Autonomous Assistant: plan, assign specialists and verify"
        reply = "On it. I will plan it, delegate it and verify the result."
    confirmation = sensitive and not req.confirmed
    if confirmation:
        action = "STOP: sensitive action detected. Ask for explicit confirmation before delegating or executing: " + action
        reply = "That is a sensitive action. Confirm explicitly and I will continue."
    return VoiceResponse(intent=intent, action=action,
        safety=("Sensitive: explicit confirmation required" if sensitive else "Safe: no destructive, spending or secret step detected")
               + f"; context={ctx or 'general'}",
        confirmation_required=confirmation, spoken_reply=reply,
        note="Voice-command brain for radio, studio and home: it detects intent and delegates by protocol. It does not control real devices without a connected integration.")

ALIASES = {"genre": "genero", "city": "ciudad", "minutes": "minutos", "context": "contexto", "energy": "energia"}
def _kv(texto: str) -> dict[str, str]:
    kv = {k.strip().lower(): v.strip() for k, v in re.findall(r"(\w+)\s*=\s*([^,;\n]+)", texto)}
    for en, es in ALIASES.items():
        if en in kv and es not in kv: kv[es] = kv[en]
    return kv
def _json_req(texto: str, modelo): return modelo(**json.loads(texto))

def voice_desde_texto(texto: str) -> str:
    if texto.strip().startswith("{"):
        req = _json_req(texto, VoiceRequest)
    else:
        kv = _kv(texto)
        req = VoiceRequest(command=(__import__("re").search(r"command\s*=\s*(.+?)(?=,\s*(?:context|confirmed)\s*=|$)", texto).group(1) if "command=" in texto else kv.get("command", texto)), context=kv.get("context", "studio"),
                           confirmed=kv.get("confirmed", "false").lower() in ("true", "yes", "1"))
    r = voice_assistant(req)
    return (f"🎙️ POFI Voice Assistant\nIntent: {r.intent}\nAction: {r.action}\n"
            f"Safety: {r.safety}\nConfirmation required: {'yes' if r.confirmation_required else 'no'}\n"
            f"Spoken reply: {r.spoken_reply}\n\n{r.note}")

desde_texto=voice_desde_texto
NAME="pofi-voice-assistant"; EXAMPLE="command=start the radio show and announce the surprise, context=studio"; REQ=VoiceRequest; RESP=VoiceResponse; HANDLER=voice_assistant
agent=Agent(name=NAME,description="Voice assistant for radio, studio and home: intent, safe action, spoken reply, sensitive confirmation. No real device control without integration. Deterministic, no API keys. By Cyclone / DJ LOPZY.",metadata={"keywords":['voice assistant', 'radio assistant', 'studio assistant', 'smart home', 'safety', 'pofi']})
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
