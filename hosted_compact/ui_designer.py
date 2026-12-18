"""POFI UI Designer - compact Agentverse Hosted. FREE. No API keys. English only.
Test: product=POFI radio and studio app, platform=mobile TV desktop, goal=start the show fast, style=dark ultraviolet cyan
By Cyclone / DJ LOPZY. Plans/specs/example code only, no final image, no shipped app."""
import json,re
from datetime import datetime,timezone
from uuid import uuid4
from uagents import Agent,Context,Field,Model,Protocol
from uagents_core.contrib.protocols.chat import ChatAcknowledgement,ChatMessage,TextContent,chat_protocol_spec
class UiRequest(Model):
    product: str = Field(default="POFI radio and studio app")
    platform: str = Field(default="mobile, TV and desktop")
    goal: str = Field(default="start the show, mix, master and promote fast")
    style: str = Field(default="dark ultraviolet cyan, acid rave")
    audience: str = Field(default="DJs, singers, producers and radio hosts")
class UiResponse(Model):
    summary: str
    layout: list[str]
    components: list[str]
    flow: list[str]
    tokens: list[str]
    code_example: list[str]
    checklist: list[str]
    note: str
NAME='POFI UI Designer'; PRICE='FREE'; LAYOUT=['12-column grid desktop, 4-column mobile, 8 pt spacing scale, safe margins 24/32/48 px', 'Hierarchy: one hero action per screen, title 32/40, section 20/28, body 16/24, caption 13/18', 'Home tiles keep exact positions; selected tile only gets glow/scale, never move original icons', 'Dark canvas #0A0A0F, panels #14141F, ultraviolet #7C4DFF, magenta #B026FF, cyan #00D2FF']; COMPONENTS=['App shell: top bar, side rail desktop, bottom nav mobile, focus ring cyan 3 px', 'Cards: cover, title, status chip, primary action; radius 16, padding 16/20', 'Buttons: primary ultraviolet, secondary outline, danger red only for destructive confirm', 'Sliders/knobs for BPM, energy, volume with numeric readout and keyboard arrows']; FLOW=['Visual prompt: dark DJ radio app UI, ultraviolet and cyan neon, big readable tiles, booth hero, clean hierarchy, no tiny text, 16:9 and 9:16 variants', 'Wireframe order: goal -> home -> show -> studio -> library -> settings', 'Prototype states: empty, loading skeleton, playing, error with retry, offline local mode']
TOKENS=["color.bg #0A0A0F; surface #14141F; primary #7C4DFF; accent #B026FF; cyan #00D2FF; text #F5F5FA","spacing 8 pt scale; radius 16; focus ring cyan 3 px; touch target minimum 48 px","type: title 32/40, heading 20/28, body 16/24, caption 13/18"]
CODE=['<section class="pofi-screen"><header>...</header><main class="pofi-grid">tiles</main><nav>bottom/rail</nav></section>','.pofi-tile:focus-visible{outline:3px solid #00D2FF; outline-offset:3px}','@media (max-width:600px){.pofi-grid{grid-template-columns:1fr}} @media (min-width:1280px){.pofi-grid{grid-template-columns:repeat(4,1fr)}}']
CHECKLIST=["One primary action per screen","Contrast AA and visible focus on every control","Empty/loading/error/offline states designed","Test phone, desktop, TV remote and keyboard","Original icons/tiles unchanged unless owner orders it"]
def handler(req):
    return UiResponse(summary=f"{NAME} — {PRICE}. Product: {req.product}. Platform: {req.platform}. Goal: {req.goal}. Style: {req.style}. Audience: {req.audience}.",layout=LAYOUT,components=COMPONENTS,flow=FLOW,tokens=TOKENS,code_example=CODE,checklist=CHECKLIST,note=f"{'Free gift' if PRICE=='FREE' else 'Half-price'} UI/UX agent: layout, components, flow, tokens, specs and example code only. It does not generate a final image, ship an app, or replace designer/developer review.")
def desde_texto(texto):
    if texto.strip().startswith("{"): req=UiRequest(**json.loads(texto))
    else:
        kv={k.strip().lower():v.strip() for k,v in re.findall(r"(\w+)\s*=\s*([^,;\n]+)",texto)}
        req=UiRequest(product=kv.get("product","POFI radio and studio app"),platform=kv.get("platform","mobile, TV and desktop"),goal=kv.get("goal","start the show, mix, master and promote fast"),style=kv.get("style","dark ultraviolet cyan, acid rave"),audience=kv.get("audience","DJs, singers, producers and radio hosts"))
    r=handler(req); sec=lambda t,i:f"\n{t}:\n"+"\n".join(f"• {x}" for x in i)
    return f"🎨 {NAME} — {PRICE}\n"+r.summary+sec("Layout",r.layout)+sec("Components",r.components)+sec("Flow / prompt / handoff",r.flow)+sec("Tokens",r.tokens)+sec("Code example",r.code_example)+sec("Checklist",r.checklist)+f"\n\n{r.note}"
EXAMPLE='product=POFI radio and studio app, platform=mobile TV desktop, goal=start the show fast, style=dark ultraviolet cyan'
agent=Agent(name="pofi-ui-designer",description="FREE POFI UI Designer: layout, hierarchy, components and visual prompt. Plans/specs/example code only, no final image, no shipped app. Deterministic, no API keys. By Cyclone / DJ LOPZY.",metadata={"keywords":["ui","ux","design","interface","pofi"]})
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
structured=Protocol(name="pofi-ui-designer-structured",version="1.0.0")
@structured.on_message(UiRequest,replies={UiResponse})
async def on_structured(ctx:Context,sender:str,msg): await ctx.send(sender,handler(msg))
agent.include(structured,publish_manifest=True)
if __name__=="__main__": agent.run()
