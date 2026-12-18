"""POFI Backend Builder - compact Agentverse Hosted. 3 credits. No API keys. English only.
Test: project=POFI radio platform, goal=API auth jobs marketplace, platform=local Mac and web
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
NAME='POFI Backend Builder'; PRICE='3 credits'; PLAN=['API first: REST resources + WebSocket events, OpenAPI contract, version /v1, idempotency keys on writes', 'Services: auth, catalog, radio/show, studio jobs, marketplace, notifications; one deployable first, split only when measured', 'Data: PostgreSQL source of truth, Redis cache/queues, object storage for media; migrations versioned and reversible', 'Jobs: queue workers for mastering/export/video, retry with backoff, dead-letter queue, progress events']; STRUCTURE=['backend/ api/ workers/ db/migrations/ auth/ storage/ observability/ tests/', 'Tables: users, roles, projects, tracks, shows, jobs, listings, orders, audit_log', 'Endpoints: POST /auth/login, GET/POST /projects, POST /jobs, GET /jobs/{id}, WS /events', 'Local-first mode: SQLite + local files on Mac, same API contract as cloud']; STEPS=['1) Contract: OpenAPI + examples before code; 2) Auth: sessions/JWT short-lived, refresh rotation, RBAC', '3) Build vertical slice: login -> project -> job -> progress -> download, tested end to end', '4) Harden: rate limits, validation, backups, health checks, structured logs, error budget', '5) Deploy: container, env secrets outside repo, staging smoke test, rollback plan']; SPECS=['Targets: p95 API <300 ms reads, queue ack <1 s, backups daily + restore drill monthly', 'Security: least privilege, audit log, confirm before delete/pay/secret actions, no secrets in code', 'Observability: request id, metrics, traces, alerts on queue depth and failed jobs']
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
EXAMPLE='project=POFI radio platform, goal=API auth jobs marketplace, platform=local Mac and web'
agent=Agent(name="pofi-backend-builder",description="3 credits POFI Backend Builder: plans, specs, structure and workflow. No final video/3D render, no deploy/publish. Deterministic, no API keys. By Cyclone / DJ LOPZY.",metadata={"keywords":["pofi","builder","backend","monorepo","3d","video"]})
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
structured=Protocol(name="pofi-backend-builder-structured",version="1.0.0")
@structured.on_message(BuilderRequest,replies={BuilderResponse})
async def on_structured(ctx:Context,sender:str,msg): await ctx.send(sender,handler(msg))
agent.include(structured,publish_manifest=True)
if __name__=="__main__": agent.run()
