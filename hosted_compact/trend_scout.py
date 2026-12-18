"""POFI Trend Scout - compact Agentverse Hosted version. No API keys.
By Cyclone / DJ LOPZY (POFI / CYCLONE FM)."""
import hashlib, json, re, unicodedata
from datetime import datetime, timezone
from uuid import uuid4
from uagents import Agent, Context, Field, Model, Protocol
from uagents_core.contrib.protocols.chat import (
    ChatAcknowledgement, ChatMessage, TextContent, chat_protocol_spec)

class TrendRequest(Model):
    genero: str = Field(default="dubstep")
    ciudad: str = Field(default="San Francisco")
    vibe: str = Field(default="acido")
    minutos: int = Field(default=60, ge=10, le=480)

class TrendResponse(Model):
    genero: str; ciudad: str; vibe: str; bpm_recomendado: str
    senales: list[str]; temas_de_set: list[str]; arco_de_energia: list[str]
    busquedas_sugeridas: list[str]; nota: str

def norm(s):
    s = unicodedata.normalize("NFKD", str(s).lower())
    return "".join(c for c in s if not unicodedata.combining(c)).strip()

def pick(seed, opts, n):
    return sorted(opts, key=lambda o: hashlib.sha256(
        f"{seed}|{o}".encode()).hexdigest())[:n]

# genre: bpm|signals separated by ;|themes separated by ;
RAW = {
"dubstep":"138-150|drops con silencio previo;sub-bass en mono, resto para locucion;fake drops: tension y corte a half-time;vocal chops cortos como percusion;segundo drop distinto (switch-up)|apertura -> primer drop sin aviso;bloque acido subiendo energia;respiro melodico y regreso;cierre sorpresa con el tema pesado",
"uk garage":"130-136|shuffle y swing en hats;bassline que conversa con el kick;vocales soul en frases de 2 compases;2-step con espacios: el silencio baila|arranque elegante contenido;subida al bloque bailable;cierre con clasico re-editado garage",
"bass house":"124-128|bajo rodante con sidechain marcado;drops cortos para mezclar rapido;percusion house con peso de festival|warm-up groovy;bloque central de maxima energia;salida groove para siguiente DJ",
"trap":"140-160 (half-time 70-80)|808 afinado a la clave;hi-hats con rolls antes del drop;espacio para la voz en los huecos|intro de tension y primer drop seco;alternar vocales e instrumentales;cierre epico con cuerdas o coro",
"hyperpop":"140-170|sintesis brillante y saturada, neon;cambios bruscos de energia como recurso;vocales procesadas como instrumento|apertura caotica controlada;himnos cortos, mezcla cada 90s;final euforico sin bajar energia",
"techno":"128-138|groove hipnotico: cambios pequenos, efecto grande;kick y bajo como una maquina;tension larga antes de liberar|construccion lenta de 15 minutos;pico sostenido sin drops obvios;aterrizaje progresivo",
"house":"122-126|piano o cuerdas disco sobre groove moderno;vocales diva en el estribillo;bajo funky que empuja sin saturar|apertura soleada de tarde;bloque vocal de maxima conexion;cierre clasico reconocible"}
DEFAULT = "124-140|contraste denso/con aire;tema fuerte al ultimo tercio;transiciones que cuentan algo|apertura que presenta la vibe;desarrollo subiendo energia por bloques;cierre memorable con sorpresa protegida"
CITIES={"san francisco":"club tech: mezcla precisa","miami":"groove latino: percusion manda","bogota":"underground: edits propios","medellin":"groove largo y paciencia","madrid":"energia sostenida"}

def trend_scout(req):
    g = norm(req.genero)
    raw = next((v for k, v in RAW.items() if k in g or g in k), DEFAULT)
    bpm, senales, temas = raw.split("|")
    seed = f"{g}|{norm(req.ciudad)}|{norm(req.vibe)}"
    lista = senales.split(";")
    out = pick(seed, lista, min(4, len(lista)))
    if norm(req.ciudad) in CITIES:
        out.append(f"{req.ciudad}: {CITIES[norm(req.ciudad)]}")
    bloques = max(3, req.minutos // 15)
    arco = [f"bloque {i+1}/{bloques}: energia objetivo "
            f"{round(5+4*(i/max(1,bloques-1))) if i/max(1,bloques-1)<.85 else 7}/10"
            for i in range(bloques)]
    return TrendResponse(genero=req.genero, ciudad=req.ciudad, vibe=req.vibe,
        bpm_recomendado=bpm, senales=out, temas_de_set=temas.split(";"),
        arco_de_energia=arco,
        busquedas_sugeridas=[f"{req.genero} {req.vibe} edit {req.ciudad}",f"{req.genero} {bpm} BPM new releases"],
        nota="Heuristica local, sin API keys.")

VIBES = ["acido","oscuro","euforico","chill","pesado","melodico","festival","underground"]

def desde_texto(texto):
    texto = (texto or "").strip()
    if texto.startswith("{"):
        req = TrendRequest(**json.loads(texto))
    else:
        kv = {k.strip().lower(): v.strip() for k, v in
              re.findall(r"(\w+)\s*=\s*([^,;\n]+)", texto)}
        bajo = norm(texto)
        ciudad = kv.get("ciudad", "San Francisco")
        m = re.search(r"\ben\s+([A-Z][\w]+(?:\s+[A-Z][\w]+)?)", texto)
        if m and "ciudad" not in kv: ciudad = m.group(1)
        mins = re.search(r"(\d+)\s*(?:min|minutos)", bajo)
        req = TrendRequest(
            genero=kv.get("genero") or next((x for x in RAW if x in bajo), "dubstep"),
            ciudad=ciudad,
            vibe=kv.get("vibe") or next((x for x in VIBES if x in bajo), "acido"),
            minutos=int(kv.get("minutos") or (mins.group(1) if mins else 60)))
    r = trend_scout(req)
    return (f"Trend Scout - {r.genero} en {r.ciudad}, vibe {r.vibe}\n"
        f"BPM recomendado: {r.bpm_recomendado}\n\nSenales de cabina:\n"
        + "\n".join("- "+s for s in r.senales)
        + "\n\nTemas de set:\n" + "\n".join("- "+t for t in r.temas_de_set)
        + "\n\nArco de energia:\n" + "\n".join("- "+a for a in r.arco_de_energia)
        + "\n\nBusquedas sugeridas:\n" + "\n".join("- "+b for b in r.busquedas_sugeridas)
        + f"\n\n{r.nota}")

agent = Agent(name="pofi-trend-scout",
    description="DJ trend scout: genre/city/vibe in; booth signals, set themes, BPM and energy arc out. No API keys. By Cyclone/DJ LOPZY.",
    metadata={"keywords":["dj","music","trend scout","set planning","dubstep",
        "bpm","pofi","cyclone fm"]})
chat = Protocol(spec=chat_protocol_spec)

@chat.on_message(ChatMessage)
async def on_chat(ctx: Context, sender: str, msg: ChatMessage):
    await ctx.send(sender, ChatAcknowledgement(
        timestamp=datetime.now(timezone.utc), acknowledged_msg_id=msg.msg_id))
    try: respuesta = desde_texto(msg.text() or "")
    except Exception as e:
        respuesta = f"Error ({e}). Prueba: dubstep acido en San Francisco"
    await ctx.send(sender, ChatMessage(timestamp=datetime.now(timezone.utc),
        msg_id=uuid4(), content=[TextContent(type="text", text=respuesta)]))

@chat.on_message(ChatAcknowledgement)
async def on_ack(ctx: Context, sender: str, msg: ChatAcknowledgement): pass

agent.include(chat, publish_manifest=True)
structured = Protocol(name="pofi-trend-scout-structured", version="1.0.0")

@structured.on_message(TrendRequest, replies={TrendResponse})
async def on_structured(ctx: Context, sender: str, msg: TrendRequest):
    await ctx.send(sender, trend_scout(msg))

agent.include(structured, publish_manifest=True)
if __name__ == "__main__":
    agent.run()
