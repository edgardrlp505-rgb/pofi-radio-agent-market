"""POFI Building Architecture Pro - compact Agentverse Hosted. 15 credits. No API keys. English only.
Test: project=POFI Building, goal=complete building floors plates agents ports central command monorepo offline, platform=local Mac
By Cyclone / DJ LOPZY. Premium blueprint/plan only, no construction/deploy by itself."""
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
NAME='POFI Building Architecture Pro'; PRICE='15 credits'; PLAN=['Premium complete POFI Building blueprint: the whole building for sale as architecture, floors, plates, agents, ports, central command, monorepo and offline operation', 'Floors: lobby/control, radio floor, studio floor, artist floor, assistant floor, architecture/3D/Unity/AR floor, security floor, memory/Zordon floor, plate/monorepo floor', 'Central command: Cyclone maximum authority, Morty orchestrator max 4 specialists, Zordon memory, Rick security/audit, Core health/checkpoint/offline', 'Offline-first: local Mac center, local models, localhost services, no indispensable cloud; internet only for preparation or owner-approved maintenance']; STRUCTURE=['Building: POFI-BUILDING/ floors/ plates/ agents/ ports/ command/ memory/ security/ media/ studio/ radio/ docs/ tests/', 'Plates: PLACA-23-OLLAMA local engine plus radio, voice, memory, queue, storage, functions, flows, brain, connector and media plates', 'Agents: Trend/Locutor/Set/Jingle/Crowd/Promo, Mix/Vocal/Mastering/DAW/Stem/Export, Cover/Lyric/Release, Assistant/Task/Voice, UI/Backend/Monorepo/3D/Video/Neural', 'Ports: Hub 3100, Backend 3102, Gateway 3109, Voice 3118, Core 3120, Edificio 3200, P24 3240, Ollama 11434; every port documented with owner and health check']; STEPS=['1) Blueprint: floors, plates, agents, ports, data flow and authority; 2) Monorepo folders and contracts per plate', '3) Build floor by floor: command, memory, security, radio, studio, assistant, visual/3D; 4) Connect only through local API/events', '5) Test each plate: defined -> installed -> functional -> tested -> integrated -> offline verified', '6) Restart/checkpoint/backup proof, Ethernet+Wi-Fi off proof, then mark building complete; never claim full offline before proof']; SPECS=['Blueprint deliverables: 2D engineering plan, floor map, plate cards, port map, agent roster, monorepo tree, offline checklist, sales bundle map', 'Safety: delete/install/spend/secrets/firmware/unlock always need explicit Cyclone confirmation; agents never self-authorize', 'Acceptance: health green, Morty delegates max 4, Zordon recalls, Rick blocks sensitive, radio no-spoiler, restart recovery, offline proof']
CHECKLIST=["One clear deliverable and acceptance test","Local-first/offline path where possible","Rights/licenses checked for assets","Test on phone, desktop and TV when visual","Backup/version before publishing"]
def handler(req):
    return BuilderResponse(summary=f"{NAME} — {PRICE}. Project: {req.project}. Goal: {req.goal}. Platform: {req.platform}. Style: {req.style}. Audience: {req.audience}.",plan=PLAN,structure=STRUCTURE,steps=STEPS,specs=SPECS,checklist=CHECKLIST,note=f"{'Premium'} builder agent: plans, specs, structure and step-by-step workflow only. It does not construct, deploy, render or publish the building by itself; use the plan in your tools and verify the result.")
def desde_texto(texto):
    if texto.strip().startswith("{"): req=BuilderRequest(**json.loads(texto))
    else:
        kv={k.strip().lower():v.strip() for k,v in re.findall(r"(\w+)\s*=\s*([^,;\n]+)",texto)}
        req=BuilderRequest(project=kv.get("project",kv.get("product",kv.get("title","POFI radio and studio platform"))),goal=kv.get("goal","build it fast, local-first and ready to sell"),platform=kv.get("platform",kv.get("tool",kv.get("format","local Mac, web, mobile and TV"))),style=kv.get("style",kv.get("vibe","dark ultraviolet cyan, acid rave")),audience=kv.get("audience","DJs, singers, producers and radio hosts"))
    r=handler(req); sec=lambda t,i:f"\n{t}:\n"+"\n".join(f"• {x}" for x in i)
    return f"🛠️ {NAME} — {PRICE}\n"+r.summary+sec("Plan",r.plan)+sec("Structure",r.structure)+sec("Steps",r.steps)+sec("Specs",r.specs)+sec("Checklist",r.checklist)+f"\n\n{r.note}"
EXAMPLE='project=POFI Building, goal=complete building floors plates agents ports central command monorepo offline, platform=local Mac'
agent=Agent(name="pofi-building-architecture-pro",description="15 credits POFI Building Architecture Pro: premium complete building blueprint, floors plates agents ports command monorepo offline. Blueprint/plan only. Deterministic, no API keys. By Cyclone / DJ LOPZY.",metadata={"keywords":["pofi","builder","backend","monorepo","3d","video"]})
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
structured=Protocol(name="pofi-building-architecture-pro-structured",version="1.0.0")
@structured.on_message(BuilderRequest,replies={BuilderResponse})
async def on_structured(ctx:Context,sender:str,msg): await ctx.send(sender,handler(msg))
agent.include(structured,publish_manifest=True)
if __name__=="__main__": agent.run()
