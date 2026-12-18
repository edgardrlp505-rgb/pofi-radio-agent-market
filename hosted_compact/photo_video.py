"""POFI Photo Video - compact Agentverse Hosted. 3 credits. No API keys. English only.
Test: project=DJ LOPZY rave photo, goal=9:16 video zoom rhythm drop, platform=Instagram reel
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
NAME='POFI Photo Video'; PRICE='3 credits'; PLAN=['Photo-to-video plan: one photo becomes a moving scene with zoom, parallax, rhythm cuts and script', 'Formats: 9:16 reel, 1:1 post, 16:9 YouTube; safe zones for captions and platform UI', 'Motion: slow push-in, subject parallax layers, light sweep, beat-synced pulse at BPM, drop reveal', 'Script: hook 0-2 s, build 2-8 s, reveal/drop, call to action; never reveal surprise artist/track']; STRUCTURE=['Scenes: Hook close-up, Wide context, Detail sweep, Drop reveal, Logo/end card', 'Layers: background, subject cutout, foreground particles, text, logo, captions', 'Audio: beat grid, voice line, riser, impact, music bed ducked under voice', 'Exports: MP4 H.264, captions burned + SRT, poster frame, thumbnail']; STEPS=['1) Choose hero photo and crop; 2) Separate layers; 3) Animate camera and lights', '4) Cut on beat, add captions/voice; 5) Export and check phone/TV safe zones', 'Tools plan: CapCut/Premiere/After Effects/Runway-style workflow, values given step by step']; SPECS=['Specs: 1080x1920 30 fps reel, 1920x1080 30 fps wide, loudness -14 LUFS, true peak -1 dBTP', 'Motion values: zoom 100->112 percent, parallax 12-24 px, pulse scale 1.0->1.04 on kick', 'Check face/logo not covered by captions or platform buttons']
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
EXAMPLE='project=DJ LOPZY rave photo, goal=9:16 video zoom rhythm drop, platform=Instagram reel'
agent=Agent(name="pofi-photo-video",description="3 credits POFI Photo Video: plans, specs, structure and workflow. No final video/3D render, no deploy/publish. Deterministic, no API keys. By Cyclone / DJ LOPZY.",metadata={"keywords":["pofi","builder","backend","monorepo","3d","video"]})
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
structured=Protocol(name="pofi-photo-video-structured",version="1.0.0")
@structured.on_message(BuilderRequest,replies={BuilderResponse})
async def on_structured(ctx:Context,sender:str,msg): await ctx.send(sender,handler(msg))
agent.include(structured,publish_manifest=True)
if __name__=="__main__": agent.run()
