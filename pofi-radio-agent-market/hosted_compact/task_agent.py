"""pofi-task-agent - compact Agentverse Hosted. No API keys. English only.
Test: command=prepare the show, mix the vocal and promote the release, deadline=today
By Cyclone / DJ LOPZY."""

import json,re,unicodedata
from datetime import datetime,timezone
from uuid import uuid4
from uagents import Agent,Context,Field,Model,Protocol
from uagents_core.contrib.protocols.chat import ChatAcknowledgement,ChatMessage,TextContent,chat_protocol_spec

def _norm(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", texto.lower())
    return "".join(c for c in texto if not unicodedata.combining(c)).strip()

class TaskRequest(Model):
    command: str = Field(default="prepare the show, mix the vocal, master the track and promote the release")
    deadline: str = Field(default="today")
    team: str = Field(default="POFI specialists")

class TaskResponse(Model):
    tasks: list[str]
    priorities: list[str]
    owners: list[str]
    verification: list[str]
    risks: list[str]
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
def task_agent(req: TaskRequest) -> TaskResponse:
    parts = [p.strip(" .") for p in re.split(r",|;|\band then\b|\bthen\b|\band\b", req.command) if len(p.strip()) > 3]
    if not parts:
        parts = [req.command.strip()]
    tasks, owners, verification = [], [], []
    for i, part in enumerate(parts[:12], 1):
        owner = _delegations(part)[0].split(":")[0]
        tasks.append(f"T{i}. {part[0].upper() + part[1:]}")
        owners.append(f"T{i} -> {owner} ({req.team})")
        verification.append(f"T{i}: evidence required — output, file, link, screenshot or test result; no evidence, not done")
    priorities = [f"P0: {tasks[0]}", "P1: tasks that unblock other specialists",
                  "P2: polish, promo and optional improvements",
                  f"Deadline guard: re-plan if any P0 task slips past {req.deadline}"]
    risks = ["Ambiguous command: confirm objective before delegating",
             "Sensitive or destructive step: explicit human confirmation required",
             "Specialist offline: reassign, never silently drop the task",
             "Unverified claim: mark blocked until evidence exists"]
    return TaskResponse(tasks=tasks, priorities=priorities, owners=owners,
                        verification=verification, risks=risks,
                        note="Task planning and verification protocol only; execution happens through connected agents/tools and human confirmation for sensitive steps.")

ALIASES = {"genre": "genero", "city": "ciudad", "minutes": "minutos", "context": "contexto", "energy": "energia"}
def _kv(texto: str) -> dict[str, str]:
    kv = {k.strip().lower(): v.strip() for k, v in re.findall(r"(\w+)\s*=\s*([^,;\n]+)", texto)}
    for en, es in ALIASES.items():
        if en in kv and es not in kv: kv[es] = kv[en]
    return kv
def _json_req(texto: str, modelo): return modelo(**json.loads(texto))

def task_desde_texto(texto: str) -> str:
    if texto.strip().startswith("{"):
        req = _json_req(texto, TaskRequest)
    else:
        kv = _kv(texto)
        req = TaskRequest(command=(__import__("re").search(r"command\s*=\s*(.+?)(?=,\s*(?:deadline|team)\s*=|$)", texto).group(1) if "command=" in texto else kv.get("command", texto)), deadline=kv.get("deadline", "today"),
                          team=kv.get("team", "POFI specialists"))
    r = task_agent(req)
    sec = lambda title, items: f"\n{title}:\n" + "\n".join(f"• {x}" for x in items)
    return ("✅ POFI Task Agent" + sec("Tasks", r.tasks) + sec("Priorities", r.priorities)
            + sec("Owners", r.owners) + sec("Verification", r.verification)
            + sec("Risks", r.risks) + f"\n\n{r.note}")

desde_texto=task_desde_texto
NAME="pofi-task-agent"; EXAMPLE="command=prepare the show, mix the vocal and promote the release, deadline=today"; REQ=TaskRequest; RESP=TaskResponse; HANDLER=task_agent
agent=Agent(name=NAME,description="Task agent: command to prioritized tasks, owners, verification and risks. Planning protocol only. Deterministic, no API keys. By Cyclone / DJ LOPZY.",metadata={"keywords":['task agent', 'planning', 'priorities', 'verification', 'workflow', 'pofi']})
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
