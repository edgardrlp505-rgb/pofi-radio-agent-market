"""pofi-autonomous-assistant - compact Agentverse Hosted. No API keys. English only.
Test: goal=launch the radio show, master the track and promote the release, deadline=today
By Cyclone / DJ LOPZY."""

import json,re,unicodedata
from datetime import datetime,timezone
from uuid import uuid4
from uagents import Agent,Context,Field,Model,Protocol
from uagents_core.contrib.protocols.chat import ChatAcknowledgement,ChatMessage,TextContent,chat_protocol_spec

def _norm(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", texto.lower())
    return "".join(c for c in texto if not unicodedata.combining(c)).strip()

class AssistantRequest(Model):
    goal: str = Field(default="launch tonight's CYCLONE FM show and release promo")
    context: str = Field(default="radio, studio and release assets ready")
    constraints: str = Field(default="no spoilers, ask before spending or deleting")
    deadline: str = Field(default="today")

class AssistantResponse(Model):
    objective: str
    plan: list[str]
    delegation: list[str]
    memory_context: list[str]
    checklist: list[str]
    next_action: str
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
def autonomous_assistant(req: AssistantRequest) -> AssistantResponse:
    delegation = _delegations(req.goal + " " + req.context)
    sensitive = any(w in _norm(req.goal + " " + req.constraints) for w in _SENSITIVE)
    plan = ["1. Lock the objective, deadline, constraints and definition of done",
            "2. Recall context and list assets already available",
            "3. Delegate specialist work agent-to-agent; run independent tasks in parallel (max 4)",
            "4. Verify every result against the checklist before announcing or publishing",
            "5. Report what is done, what is blocked and the single next action"]
    if sensitive:
        plan.insert(3, "3b. Stop for explicit human confirmation before any sensitive, destructive or spending step")
    return AssistantResponse(
        objective=f"{req.goal.strip()} — deadline: {req.deadline}",
        plan=plan, delegation=delegation,
        memory_context=[f"Context to remember: {req.context}", f"Constraints: {req.constraints}",
                        "House rule: never reveal the surprise artist or track",
                        "Keep a checkpoint after each verified step so work can resume"],
        checklist=["Objective and deadline confirmed", "Specialists assigned with one owner per task",
                   "Sensitive steps confirmed by the human", "Outputs verified, not assumed",
                   "Final report: done / blocked / next action"],
        next_action=f"Start with {delegation[0].split(':')[0]} and verify its output before continuing.",
        note="Autonomous-assistant brain: it plans, delegates by protocol and verifies. It does not control real devices, accounts or payments without a connected integration and human confirmation.")

ALIASES = {"genre": "genero", "city": "ciudad", "minutes": "minutos", "context": "contexto", "energy": "energia"}
def _kv(texto: str) -> dict[str, str]:
    kv = {k.strip().lower(): v.strip() for k, v in re.findall(r"(\w+)\s*=\s*([^,;\n]+)", texto)}
    for en, es in ALIASES.items():
        if en in kv and es not in kv: kv[es] = kv[en]
    return kv
def _json_req(texto: str, modelo): return modelo(**json.loads(texto))

def assistant_desde_texto(texto: str) -> str:
    if texto.strip().startswith("{"):
        req = _json_req(texto, AssistantRequest)
    else:
        kv = _kv(texto)
        req = AssistantRequest(goal=(__import__("re").search(r"goal\s*=\s*(.+?)(?=,\s*(?:context|constraints|deadline)\s*=|$)", texto).group(1) if "goal=" in texto else kv.get("goal", texto)), context=kv.get("context", "radio, studio and release assets ready"),
                               constraints=kv.get("constraints", "no spoilers, ask before spending or deleting"),
                               deadline=kv.get("deadline", "today"))
    r = autonomous_assistant(req)
    sec = lambda title, items: f"\n{title}:\n" + "\n".join(f"• {x}" for x in items)
    return (f"🤖 POFI Autonomous Assistant\nObjective: {r.objective}" + sec("Plan", r.plan)
            + sec("Delegation", r.delegation) + sec("Memory context", r.memory_context)
            + sec("Checklist", r.checklist) + f"\n\nNext action: {r.next_action}\n\n{r.note}")

desde_texto=assistant_desde_texto
NAME="pofi-autonomous-assistant"; EXAMPLE="goal=launch the radio show, master the track and promote the release, deadline=today"; REQ=AssistantRequest; RESP=AssistantResponse; HANDLER=autonomous_assistant
agent=Agent(name=NAME,description="Autonomous assistant brain: goal, plan, delegation, memory context, checklist, next action. Sensitive steps need human confirmation; no real device control without integration. Deterministic, no API keys. By Cyclone / DJ LOPZY.",metadata={"keywords":['autonomous assistant', 'orchestration', 'planning', 'delegation', 'memory', 'pofi']})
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
