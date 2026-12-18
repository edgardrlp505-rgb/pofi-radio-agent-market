"""pofi-connector-hub - compact Agentverse Hosted. PAID 12 credits. No API keys. English only.
Test: device=Android phone, command=start the radio show, target=Roku TV and macOS studio, network=same Wi-Fi
By Cyclone / DJ LOPZY."""

import json,re,unicodedata
from datetime import datetime,timezone
from uuid import uuid4
from uagents import Agent,Context,Field,Model,Protocol
from uagents_core.contrib.protocols.chat import ChatAcknowledgement,ChatMessage,TextContent,chat_protocol_spec

def _norm(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", texto.lower())
    return "".join(c for c in texto if not unicodedata.combining(c)).strip()

# ---------- Connector Hub (paid universal control connector) ----------
class ConnectorRequest(Model):
    device: str = Field(default="Android phone")
    command: str = Field(default="start the radio show and announce the surprise")
    target: str = Field(default="living room TV and studio Mac")
    network: str = Field(default="same Wi-Fi, local-first")
    context: str = Field(default="CYCLONE FM studio")

class ConnectorResponse(Model):
    summary: str
    protocol_route: list[str]
    api_plan: list[str]
    shortcuts: list[str]
    integration_steps: list[str]
    security: list[str]
    confirmation_required: bool
    note: str

# --------------------------------------------------------------- Connector Hub (paid)
PLATFORMS = {
 "android": ("Android", "POFI companion app / Tasker / HTTP Shortcuts -> HTTPS or local WebSocket; Android TV uses ADB only with owner pairing"),
 "ios": ("iOS", "Shortcuts + App Intents / HomeKit scenes -> HTTPS webhook; no background control without user-approved automation"),
 "linux": ("Linux", "systemd user service + D-Bus / MQTT / REST on localhost; SSH only with key auth and explicit enable"),
 "macos": ("macOS", "Shortcuts + AppleScript/JXA bridge behind a local signed helper; TCC permissions granted by owner"),
 "mac": ("macOS", "Shortcuts + AppleScript/JXA bridge behind a local signed helper; TCC permissions granted by owner"),
 "tizen": ("Samsung Tizen TV", "SmartThings API / Samsung TV WebSocket remote protocol with pairing token; Wake-on-LAN for power-on"),
 "roku": ("Roku TV", "Roku External Control Protocol (ECP) REST on LAN port 8060: /keypress, /launch, /query; no cloud needed"),
 "windows": ("Windows", "PowerShell remoting / WinRM or local agent service + REST; firewall rule scoped to LAN only"),
 "chromeos": ("ChromeOS", "PWA / Chrome extension + Web Bluetooth/WebUSB where permitted; HTTPS webhook for the rest"),
 "chrome os": ("ChromeOS", "PWA / Chrome extension + Web Bluetooth/WebUSB where permitted; HTTPS webhook for the rest"),
}
SENSITIVE = ("delete","erase","format","pay","buy","purchase","password","secret","unlock","factory reset","wipe","install","disable security","transfer money")
def connector_hub(req: ConnectorRequest) -> ConnectorResponse:
    blob = _norm(req.device + " " + req.target)
    matched = []
    for key,(name,route) in PLATFORMS.items():
        if key in blob and name not in [m[0] for m in matched]: matched.append((name,route))
    if not matched: matched=[("Android",PLATFORMS["android"][1]),("iOS",PLATFORMS["ios"][1]),("Roku TV",PLATFORMS["roku"][1])]
    sensitive = any(w in _norm(req.command) for w in SENSITIVE)
    names = ", ".join(m[0] for m in matched)
    return ConnectorResponse(
        summary=f"POFI Connector Hub route for '{req.command}' from {req.device} to {req.target} ({names}) on {req.network}. One command in, one verified route out — local-first, cloud only as fallback.",
        protocol_route=[f"{name}: {route}" for name,route in matched]+[
            "Hub core: MQTT topics pofi/device/<id>/command and pofi/device/<id>/state, plus REST POST /command with idempotency key",
            "Discovery: mDNS/Bonjour _pofi._tcp on LAN; pairing code shown on target screen, never a shared password",
            "Fallback order: LAN direct -> local hub -> encrypted relay; every hop ACKs with state, no fire-and-forget"],
        api_plan=["POST /pair {device, platform, pairing_code} -> scoped token (least privilege, revocable)",
                  "POST /command {target, action, params, idempotency_key, confirm_token?} -> {status, state, latency_ms}",
                  "GET /devices and GET /state/<id> for the control dashboard; WebSocket /events for live state",
                  "Agent-to-agent: ConnectorRequest -> ConnectorResponse, so Morty can delegate device control to specialists"],
        shortcuts=["Voice: 'POFI, start the show' -> radio + lights + TV scene in one confirmed macro",
                   "Phone widget / watch tap: play-pause, volume, next scene; long-press = stop everything",
                   "Keyboard: Ctrl/Cmd+Alt+P opens POFI command palette on Windows/macOS/Linux/ChromeOS",
                   "TV remote: Roku/Tizen channel shortcut launches POFI hub screen with big-type status"],
        integration_steps=["1) Install the small POFI connector on each target (app, PWA or local service); keep it LAN-only by default",
                           "2) Pair each device with the on-screen code; name it (studio-mac, living-tv) and set allowed actions",
                           "3) Map commands to actions per platform, test read-only state first, then safe actions (play/volume)",
                           "4) Add macros/scenes, then sensitive actions last with confirmation; log every command with result",
                           "5) Verify offline: kill internet, LAN control must still work; then enable relay only if you need remote"],
        security=["Least privilege per device token; revoke in one tap; tokens never leave the LAN unencrypted",
                  "Sensitive actions (delete, pay, unlock, install, factory reset) always stop for explicit owner confirmation",
                  "No port forwarding by default; remote access via encrypted relay/VPN only, with audit log",
                  "Surprise rule stays: radio announcements never reveal the surprise artist/track"],
        confirmation_required=sensitive,
        note=("STOP: this command is sensitive and needs explicit owner confirmation before any integration runs it. " if sensitive else "")+"Paid POFI Connector Hub: universal control protocol, routes, API and integration plan for Android, iOS, Linux, macOS, Tizen, Roku TV, Windows and ChromeOS. It does not control real devices by itself; control happens only through your installed, paired integrations.")

ALIASES = {"genre": "genero", "city": "ciudad", "minutes": "minutos",
           "context": "contexto", "energy": "energia",
           "surprise_artist": "artista_sorpresa",
           "surprise_track": "tema_sorpresa", "name": "nombre",
           "key": "clave", "duration_sec": "duracion_seg",
           "starting_energy": "energia_inicial", "peak_energy": "energia_pico"}
ASKS_TO_REVEAL = ("reveal", "who is next", "who's next", "what song",
                  "what track", "name the artist", "tell me the artist",
                  "spoiler", "revela", "quien viene", "que tema",
                  "que cancion", "nombre del artista")


def _norm(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", texto.lower())
    return "".join(c for c in texto if not unicodedata.combining(c))


def _kv(texto: str) -> dict[str, str]:
    kv = {k.strip().lower(): v.strip()
          for k, v in re.findall(r"(\w+)\s*=\s*([^,;\n]+)", texto)}
    for en, es in ALIASES.items():
        if en in kv and es not in kv:
            kv[es] = kv[en]
    return kv


def _json_req(texto: str, modelo):
    data = json.loads(texto)
    if isinstance(data, dict):
        for en, es in ALIASES.items():
            if en in data and es not in data:
                data[es] = data.pop(en)
        for track in data.get("tracks", []) or []:
            if isinstance(track, dict):
                for en, es in ALIASES.items():
                    if en in track and es not in track:
                        track[es] = track.pop(en)
    return modelo(**data)

def connector_desde_texto(texto: str) -> str:
    if texto.strip().startswith("{"):
        req = _json_req(texto, ConnectorRequest)
    else:
        kv = _kv(texto)
        req = ConnectorRequest(device=kv.get("device", "Android phone"),
            command=kv.get("command", "start the radio show and announce the surprise"),
            target=kv.get("target", "living room TV and studio Mac"),
            network=kv.get("network", "same Wi-Fi, local-first"),
            context=kv.get("context", "CYCLONE FM studio"))
    r = connector_hub(req)
    sec = lambda title, items: f"\n{title}:\n" + "\n".join(f"• {x}" for x in items)
    return ("🔌 POFI Connector Hub — 12 credits\n" + r.summary
            + sec("Protocol route", r.protocol_route) + sec("API plan", r.api_plan)
            + sec("Shortcuts", r.shortcuts) + sec("Integration steps", r.integration_steps)
            + sec("Security", r.security)
            + f"\n\nConfirmation required: {'yes' if r.confirmation_required else 'no'}\n{r.note}")

desde_texto=connector_desde_texto
NAME="pofi-connector-hub"; EXAMPLE="device=Android phone, command=start the radio show, target=Roku TV and macOS studio, network=same Wi-Fi"; REQ=ConnectorRequest; RESP=ConnectorResponse; HANDLER=connector_hub
agent=Agent(name=NAME,description="Paid universal control hub for Android, iOS, Linux, macOS, Samsung Tizen, Roku TV, Windows and ChromeOS: protocol route, API plan, shortcuts, integration steps, security and sensitive-action confirmation. Plan/protocol only, no real device control without paired integration. Deterministic, no API keys. By Cyclone / DJ LOPZY.",metadata={"keywords":['connector hub','universal remote','android','ios','roku','tizen','pofi']})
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
