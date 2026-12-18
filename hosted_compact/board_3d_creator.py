"""POFI 3D Board Creator - compact Agentverse Hosted. FREE. No API keys. English only.
Test: project=POFI Placa 23 board card, goal=3D motherboard chips ports traces labels, style=dark ultraviolet cyan
By Cyclone / DJ LOPZY. Plans/specs/workflow only, no final video/3D render, no deploy/publish."""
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
NAME='POFI 3D Board Creator'; PRICE='FREE'; PLAN=['Free 3D board/card creator plan like the POFI Placa 23 engineering board: dark PCB, central chip, module chips, ports, traces and labels', 'Composition: title top-left, blueprint notes top-right, central core chip, 8-10 module chips around, side connectors, bottom bus port', 'Style: near-black board #0A0A0F, ultraviolet #7C4DFF, magenta #B026FF, cyan #00D2FF, white labels, subtle glow', 'Deliverables plan: 2D blueprint, 3D model spec, image prompt, Blender/Unity build steps, export sizes']; STRUCTURE=['Board: rounded rectangle, beveled edge, screw holes, silkscreen grid, coordinate rulers 01-16 / A-K', 'Chips: central core with pins, module chips with folder labels, capacitors, resistors, LED points', 'Ports: top connector, left/right metal connectors, bottom bus; traces connect modules to core', 'Labels: plate number, floor, module names, port names, local-only badge, version']; STEPS=['1) Sketch grid and hierarchy; 2) Place core + modules; 3) Route traces without crossing labels', '4) Model in Blender: board, chips, pins, ports, emissive traces; camera orthographic top view', '5) Render variants: blueprint 2D, glossy 3D, transparent PNG, Unity/AR ready GLB']; SPECS=['Image prompt: orthographic top-down engineering blueprint of a dark AI motherboard, central OLLAMA CORE chip, ten labeled module chips, ultraviolet magenta cyan traces, side metal ports, bottom bus connector, clean white typography, premium product render', 'Exports: 3840x2160 blueprint, 3000x3000 card, GLB/FBX for Unity, SVG labels layer', 'Readability: labels minimum 18 px at final size, contrast AA, no tiny unreadable text']
CHECKLIST=["One clear deliverable and acceptance test","Local-first/offline path where possible","Rights/licenses checked for assets","Test on phone, desktop and TV when visual","Backup/version before publishing"]
def handler(req):
    return BuilderResponse(summary=f"{NAME} — {PRICE}. Project: {req.project}. Goal: {req.goal}. Platform: {req.platform}. Style: {req.style}. Audience: {req.audience}.",plan=PLAN,structure=STRUCTURE,steps=STEPS,specs=SPECS,checklist=CHECKLIST,note=f"{'Free gift' if PRICE=='FREE' else 'Half-price'} builder agent: plans, specs, structure and step-by-step workflow only. It does not render a final video/3D model, deploy a backend, or publish anything by itself; use the plan in your tools and verify the result.")
def desde_texto(texto):
    if texto.strip().startswith("{"): req=BuilderRequest(**json.loads(texto))
    else:
        kv={k.strip().lower():v.strip() for k,v in re.findall(r"(\w+)\s*=\s*([^,;\n]+)",texto)}
        req=BuilderRequest(project=kv.get("project",kv.get("product",kv.get("title","POFI radio and studio platform"))),goal=kv.get("goal","build it fast, local-first and ready to sell"),platform=kv.get("platform",kv.get("tool",kv.get("format","local Mac, web, mobile and TV"))),style=kv.get("style",kv.get("vibe","dark ultraviolet cyan, acid rave")),audience=kv.get("audience","DJs, singers, producers and radio hosts"))
    r=handler(req); sec=lambda t,i:f"\n{t}:\n"+"\n".join(f"• {x}" for x in i)
    return f"🛠️ {NAME} — {PRICE}\n"+r.summary+sec("Plan",r.plan)+sec("Structure",r.structure)+sec("Steps",r.steps)+sec("Specs",r.specs)+sec("Checklist",r.checklist)+f"\n\n{r.note}"
EXAMPLE='project=POFI Placa 23 board card, goal=3D motherboard chips ports traces labels, style=dark ultraviolet cyan'
agent=Agent(name="pofi-board-3d-creator",description="FREE POFI 3D Board Creator: plans, specs, structure and workflow. No final video/3D render, no deploy/publish. Deterministic, no API keys. By Cyclone / DJ LOPZY.",metadata={"keywords":["pofi","builder","backend","monorepo","3d","video"]})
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
structured=Protocol(name="pofi-board-3d-creator-structured",version="1.0.0")
@structured.on_message(BuilderRequest,replies={BuilderResponse})
async def on_structured(ctx:Context,sender:str,msg): await ctx.send(sender,handler(msg))
agent.include(structured,publish_manifest=True)
if __name__=="__main__": agent.run()
