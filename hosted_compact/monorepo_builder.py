"""POFI Monorepo Builder - compact Agentverse Hosted. 3 credits. No API keys. English only.
Test: project=POFI Placa 23 Ollama, goal=monorepo plates modules ports blueprint, platform=local Mac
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
NAME='POFI Monorepo Builder'; PRICE='3 credits'; PLAN=['Plate system like POFI Placa 23 Ollama: each plate is one module with one job, numbered folders and clear ports', 'Example plate: PLACA-23-OLLAMA-MOTOR-LOCAL with 01 nucleus, 02 model manager, 03 loader, 04 inference, 05 memory, 06 parameters, 07 local API, 08 sessions, 09 resources, 10 versions', 'Connections: top port requests from POFI Brain/Morty, side ports storage/security/observability, bottom port coordination', 'Rule: no plate depends on cloud to run; external services are optional adapters behind local interfaces']; STRUCTURE=['POFI-PLACAS/ PLACA-XX-NAME/ 01-core/ 02-manager/ 03-loader/ 04-engine/ 05-memory/ 06-params/ 07-api-local/ 08-sessions/ 09-monitor/ 10-versions/', 'Each plate: README, CONTRACT.md, ports.json, tests/, examples/, CHANGELOG.md', 'Shared: packages/contracts, packages/ui-tokens, tools/scripts, docs/blueprints', 'Naming: PLACA-number-name, folders numbered, ports documented, no hidden dependencies']; STEPS=['1) Draw blueprint: plate, modules, ports, data flow; 2) Create folders and contracts', '3) Build module by module with tests; 4) Connect plates through local API/events only', '5) Verify offline, restart persistence, backup/checkpoint, then mark plate complete']; SPECS=['Port map example: Hub 3100, Backend 3102, Gateway 3109, Voice 3118, Core 3120, Ollama 11434', 'Acceptance: defined -> installed -> functional -> tested -> integrated -> offline verified', 'Blueprint labels: title, floor/plate, top/side/bottom ports, module boxes, local models, no external dependency']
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
EXAMPLE='project=POFI Placa 23 Ollama, goal=monorepo plates modules ports blueprint, platform=local Mac'
agent=Agent(name="pofi-monorepo-builder",description="3 credits POFI Monorepo Builder: plans, specs, structure and workflow. No final video/3D render, no deploy/publish. Deterministic, no API keys. By Cyclone / DJ LOPZY.",metadata={"keywords":["pofi","builder","backend","monorepo","3d","video"]})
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
structured=Protocol(name="pofi-monorepo-builder-structured",version="1.0.0")
@structured.on_message(BuilderRequest,replies={BuilderResponse})
async def on_structured(ctx:Context,sender:str,msg): await ctx.send(sender,handler(msg))
agent.include(structured,publish_manifest=True)
if __name__=="__main__": agent.run()
