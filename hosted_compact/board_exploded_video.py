"""POFI Board Exploded Video - compact Agentverse Hosted. FREE. No API keys. English only.
Test: project=POFI Placa 23 board, goal=exploded AI video internal components 3D 2D, platform=Instagram reel and YouTube
By Cyclone / DJ LOPZY. Plans/prompts/specs only, no final render/training."""
import json,re
from datetime import datetime,timezone
from uuid import uuid4
from uagents import Agent,Context,Field,Model,Protocol
from uagents_core.contrib.protocols.chat import ChatAcknowledgement,ChatMessage,TextContent,chat_protocol_spec
class BuilderRequest(Model):
    project: str = Field(default="POFI radio and studio platform")
    goal: str = Field(default="build it fast, local-first and ready to sell")
    platform: str = Field(default="local Mac, web, mobile and TV")
    style: str = Field(default="dark ultraviolet cyan, acid rave")
    audience: str = Field(default="DJs, singers, producers and radio hosts")
class BuilderResponse(Model):
    summary: str
    plan: list[str]
    structure: list[str]
    steps: list[str]
    specs: list[str]
    checklist: list[str]
    note: str
NAME='POFI Board Exploded Video'; PRICE='FREE'; PLAN=['Free AI exploded-view video plan: a board/card opens in layers and every internal component floats out in 3D and 2D', 'Scenes: closed board hero, screws/ports release, chips rise, traces light up, module labels, exploded blueprint, reassembly', 'Components: central core, memory, power, ports, capacitors, resistors, LEDs, bus connector and module chips', 'Prompts for image/video AI plus Blender/Unity camera, timing, captions and export specs']; STRUCTURE=['Layers: top shell/labels, chips, pins, traces, PCB, bottom ports; each layer separated on Z axis', '2D blueprint: orthographic top view, coordinate grid, callout lines, module names, port names', '3D view: slow orbit, exploded spacing 18-32 mm visual units, emissive ultraviolet/magenta/cyan traces', 'Exports: 9:16 reel, 16:9 lesson, transparent PNG frames, GLB/FBX exploded model spec']; STEPS=['1) Choose board photo/blueprint; 2) List components and labels; 3) Build layer order', '4) Generate keyframes: closed, opening, exploded, labeled, reassembled; 5) Animate between keyframes', '6) Add voice/captions/beat cuts; 7) Export and check label readability on phone and TV']; SPECS=['Video prompt: dark AI motherboard explodes into floating layers, central core chip rises first, module chips and ports separate cleanly, ultraviolet magenta cyan traces glow, labels appear, orthographic engineering blueprint, premium product film', 'Specs: 1080x1920 and 1920x1080, 30 fps, 8-15 s, captions minimum 42 px, loudness -14 LUFS', 'Safety/readability: no flashing above 3 per second, labels never covered, components keep identity and position logic']
CHECKLIST=["One clear deliverable and acceptance test","Local-first/offline path where possible","Rights/licenses checked for assets","Test on phone, desktop and TV when visual","Backup/version before publishing"]
def handler(req):
    return BuilderResponse(summary=f"{NAME} — {PRICE}. Project: {req.project}. Goal: {req.goal}. Platform: {req.platform}. Style: {req.style}. Audience: {req.audience}.",plan=PLAN,structure=STRUCTURE,steps=STEPS,specs=SPECS,checklist=CHECKLIST,note=f"{'Free gift' if PRICE=='FREE' else 'Half-price'} builder agent: plans, specs, structure and step-by-step workflow only. It does not render a final video/3D model, train a final neural network, deploy a backend, or publish anything by itself; use the plan in your tools and verify the result.")
def desde_texto(texto):
    if texto.strip().startswith("{"): req=BuilderRequest(**json.loads(texto))
    else:
        kv={k.strip().lower():v.strip() for k,v in re.findall(r"(\w+)\s*=\s*([^,;\n]+)",texto)}
        req=BuilderRequest(project=kv.get("project",kv.get("product",kv.get("title","POFI radio and studio platform"))),goal=kv.get("goal","build it fast, local-first and ready to sell"),platform=kv.get("platform",kv.get("tool",kv.get("format","local Mac, web, mobile and TV"))),style=kv.get("style",kv.get("vibe","dark ultraviolet cyan, acid rave")),audience=kv.get("audience","DJs, singers, producers and radio hosts"))
    r=handler(req); sec=lambda t,i:f"\n{t}:\n"+"\n".join(f"• {x}" for x in i)
    return f"🛠️ {NAME} — {PRICE}\n"+r.summary+sec("Plan",r.plan)+sec("Structure",r.structure)+sec("Steps",r.steps)+sec("Specs",r.specs)+sec("Checklist",r.checklist)+f"\n\n{r.note}"
EXAMPLE='project=POFI Placa 23 board, goal=exploded AI video internal components 3D 2D, platform=Instagram reel and YouTube'
agent=Agent(name="pofi-board-exploded-video",description="FREE POFI Board Exploded Video: scenes/prompts only, no final render. Deterministic, no API keys. By Cyclone / DJ LOPZY.",metadata={"keywords":["pofi","builder","backend","monorepo","3d","video"]})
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
structured=Protocol(name="pofi-board-exploded-video-structured",version="1.0.0")
@structured.on_message(BuilderRequest,replies={BuilderResponse})
async def on_structured(ctx:Context,sender:str,msg): await ctx.send(sender,handler(msg))
agent.include(structured,publish_manifest=True)
if __name__=="__main__": agent.run()
