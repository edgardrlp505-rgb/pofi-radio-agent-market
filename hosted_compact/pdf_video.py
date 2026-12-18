"""POFI PDF Video - compact Agentverse Hosted. 3 credits. No API keys. English only.
Test: project=POFI Ollama book PDF, goal=video scenes voice subtitles, platform=YouTube 16:9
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
NAME='POFI PDF Video'; PRICE='3 credits'; PLAN=['PDF-to-video plan: document becomes scenes with voice, subtitles, highlights and chapter cards', 'Structure: cover hook, problem, key points, diagram zoom, example, summary, call to action', 'Voice: short lines, one idea per scene, natural pauses, Spanish/English script options', 'Subtitles: burned captions + SRT, large readable type, highlight keywords in cyan']; STRUCTURE=['Scenes: Title, Agenda, Page highlight, Diagram zoom, Quote, Checklist, End card', 'Assets: page renders, cropped diagrams, icons, logo, background music bed', 'Timing: 6-10 s per idea, 130-150 words per minute voice, chapter markers', 'Exports: 16:9 lesson, 9:16 clips per chapter, MP4 + SRT + thumbnail + description']; STEPS=['1) Extract outline and key pages; 2) Write scene script; 3) Record/generate voice', '4) Animate highlights/zooms synced to voice; 5) Captions, loudness, export, QA', 'Tools plan: PDF render, editor timeline, TTS/voice, caption file, chapter metadata']; SPECS=['Specs: 1920x1080 30 fps, voice -16 LUFS, music bed -24 dB under voice, captions 42 px minimum', 'Accessibility: captions, transcript, high contrast, no flashing above 3 per second', 'Rights: only use PDFs/images/music you own or are licensed to publish']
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
EXAMPLE='project=POFI Ollama book PDF, goal=video scenes voice subtitles, platform=YouTube 16:9'
agent=Agent(name="pofi-pdf-video",description="3 credits POFI PDF Video: plans, specs, structure and workflow. No final video/3D render, no deploy/publish. Deterministic, no API keys. By Cyclone / DJ LOPZY.",metadata={"keywords":["pofi","builder","backend","monorepo","3d","video"]})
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
structured=Protocol(name="pofi-pdf-video-structured",version="1.0.0")
@structured.on_message(BuilderRequest,replies={BuilderResponse})
async def on_structured(ctx:Context,sender:str,msg): await ctx.send(sender,handler(msg))
agent.include(structured,publish_manifest=True)
if __name__=="__main__": agent.run()
