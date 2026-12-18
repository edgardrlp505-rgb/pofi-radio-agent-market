"""POFI Neural Network - compact Agentverse Hosted. 3 credits. No API keys. English only.
Test: project=POFI neural network, goal=Zordon memory Morty orchestrator specialist nodes learning, platform=local Mac offline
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
NAME='POFI Neural Network'; PRICE='3 credits'; PLAN=['Visual neural network plan: nodes, memory, learning loop and agent connections for POFI OS / Zordon / Morty', 'Architecture: input layer, memory/wiki layer, router/orchestrator, specialist agents, safety/Rick, output/action layer', 'Learning: capture result, score evidence, store correction, update routing weights, never self-authorize sensitive actions', 'Deliverables: blueprint, node map, data contracts, example code, metrics and offline-first deployment plan']; STRUCTURE=['Nodes: Cyclone authority, Zordon memory, Morty orchestrator max 4, Strange/Tony/Dexter/Neo/Bob/Designer/Anna/Bender/Akane/L/Rick specialists', 'Edges: task, context, memory recall, result, QA, audit; every edge has id, timestamp, owner and evidence', 'Memory: local wiki/vector index, transactional writes, corrections replace old claims, backup/checkpoint', 'Visual: dark board, glowing nodes, pulses along edges, node size by load, color by role, labels readable']; STEPS=['1) Map nodes and jobs; 2) Define contracts and permissions; 3) Build router + queue + memory', '4) Add specialist adapters; 5) Add QA/audit and learning log; 6) Test offline and restart recovery', 'Example code plan: Node(id, role, tools), Edge(from,to,type), route(task)->specialists, remember(result,evidence)']; SPECS=['Metrics: task success, time, retries, memory hits, QA pass, user confirmation, no duplicate execution', 'Safety: Cyclone is maximum authority; delete/install/spend/secrets/firmware always need explicit confirmation', 'Offline: local models first, local storage, no indispensable external service; sync only when owner approves']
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
EXAMPLE='project=POFI neural network, goal=Zordon memory Morty orchestrator specialist nodes learning, platform=local Mac offline'
agent=Agent(name="pofi-neural-network",description="3 credits POFI Neural Network: architecture/blueprint/example code only, no final training. Deterministic, no API keys. By Cyclone / DJ LOPZY.",metadata={"keywords":["pofi","builder","backend","monorepo","3d","video"]})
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
structured=Protocol(name="pofi-neural-network-structured",version="1.0.0")
@structured.on_message(BuilderRequest,replies={BuilderResponse})
async def on_structured(ctx:Context,sender:str,msg): await ctx.send(sender,handler(msg))
agent.include(structured,publish_manifest=True)
if __name__=="__main__": agent.run()
