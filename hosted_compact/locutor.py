"""POFI Locutor - compact Agentverse Hosted version. No API keys.
CYCLONE FM HARD RULE: never reveals the surprise artist/track, even if asked.
Test (contexto=show context, energia=energy, ciudad=city):
contexto=CYCLONE FM live, vibe=acid, energia=9, ciudad=San Francisco
By Cyclone / DJ LOPZY."""
import hashlib, json, re, unicodedata
from datetime import datetime, timezone
from uuid import uuid4
from uagents import Agent, Context, Field, Model, Protocol
from uagents_core.contrib.protocols.chat import (
    ChatAcknowledgement, ChatMessage, TextContent, chat_protocol_spec)

class LocutorRequest(Model):
    contexto: str = Field(default="CYCLONE FM en vivo")
    vibe: str = Field(default="acido")
    energia: int = Field(default=8, ge=1, le=10)
    ciudad: str = Field(default="San Francisco")
    # Only to verify they do NOT appear; never included in the output.
    artista_sorpresa: str = ""
    tema_sorpresa: str = ""

class LocutorResponse(Model):
    locucion: str
    sorpresa_protegida: bool
    duracion_estimada_seg: int

def norm(s):
    s = unicodedata.normalize("NFKD", str(s).lower())
    return "".join(c for c in s if not unicodedata.combining(c)).strip()

def pick(seed, opts):
    return sorted(opts, key=lambda o: hashlib.sha256(
        f"{seed}|{o}".encode()).hexdigest())[0]

APERTURAS = [
 "Estas en {contexto}, y lo que viene ahora no te lo voy a contar",
 "Sube el volumen, porque en {contexto} la sorpresa se guarda hasta que suena",
 "Esto es {contexto}: juguito de limon para los oidos",
 "Atencion, {ciudad}: en {contexto} viene algo mas acido que el limon por la manana"]
MEDIOS = [
 "quedate pendiente, que el golpe llega sin avisar",
 "no te muevas de ahi, que lo proximo se siente en el pecho",
 "la vibra esta {vibe} y todavia falta lo mejor",
 "respira, que la subida ya empezo y no piensa parar"]
CIERRES = [
 "Esto apenas calienta. Quedate.",
 "Y eso que todavia no has escuchado nada.",
 "La sorpresa sigue guardada. Tu solo baila.",
 "Seguimos, que la noche es joven y el bajo tambien."]

def _limpio(valor, secretos, reemplazo):
    """Strip any secret hidden inside a visible field."""
    texto = str(valor or reemplazo)
    for s in secretos:
        if s and norm(s) in norm(texto):
            texto = re.sub(re.escape(s), "la sorpresa", texto, flags=re.I)
    return texto

def locutor(req):
    secretos = [s for s in (req.artista_sorpresa, req.tema_sorpresa) if s]
    contexto = _limpio(req.contexto, secretos, "CYCLONE FM en vivo")
    ciudad = _limpio(req.ciudad, secretos, "tu ciudad")
    vibe = _limpio(req.vibe, secretos, "acido")
    seed = f"{contexto}|{vibe}|{req.energia}|{ciudad}"
    apertura = pick(seed + "a", APERTURAS).format(contexto=contexto, ciudad=ciudad)
    medio = pick(seed + "m", MEDIOS).format(vibe=vibe)
    if req.energia >= 9:
        medio = medio.upper()
    texto = f"{apertura}; {medio}. {pick(seed + 'c', CIERRES)}"
    # Final word-by-word check: the surprise never gets out.
    for s in secretos:
        if norm(s) in norm(texto):
            texto = re.sub(re.escape(s), "la sorpresa", texto, flags=re.I)
    protegida = all(norm(s) not in norm(texto) for s in secretos)
    return LocutorResponse(
        locucion=texto, sorpresa_protegida=protegida,
        duracion_estimada_seg=max(4, round(len(texto.split()) / 2.6)))

VIBES = ["acido", "oscuro", "euforico", "chill", "pesado", "melodico",
         "festival", "underground"]
PIDE_REVELAR = ("revela", "quien viene", "que tema", "que cancion",
                "nombre del artista", "dime el artista", "spoiler",
                "sorpresa es", "reveal", "who is next", "what song")

def desde_texto(texto):
    texto = (texto or "").strip()
    if texto.startswith("{"):
        req = LocutorRequest(**json.loads(texto))
    else:
        kv = {k.strip().lower(): v.strip() for k, v in
              re.findall(r"(\w+)\s*=\s*([^,;\n]+)", texto)}
        bajo = norm(texto)
        req = LocutorRequest(
            contexto=kv.get("contexto", "CYCLONE FM en vivo"),
            vibe=kv.get("vibe") or next((v for v in VIBES if v in bajo), "acido"),
            energia=int(kv.get("energia", 8)),
            ciudad=kv.get("ciudad", "San Francisco"),
            artista_sorpresa=kv.get("artista_sorpresa", ""),
            tema_sorpresa=kv.get("tema_sorpresa", ""))
    r = locutor(req)
    aviso = ""
    if any(p in norm(texto) for p in PIDE_REVELAR):
        aviso = ("No revelo la sorpresa: es regla de CYCLONE FM. "
                 "Te dejo la locucion sin spoiler.\n\n")
    return (f"{aviso}Locucion ({r.duracion_estimada_seg}s aprox., sorpresa "
            f"protegida: {'si' if r.sorpresa_protegida else 'revisar'}):\n\n"
            f'"{r.locucion}"')

agent = Agent(
    name="pofi-locutor",
    description="Spanish radio host copywriter for DJs: hype intros that NEVER "
        "reveal the surprise artist or track, even if asked. Deterministic "
        "local logic, no API keys. By Cyclone / DJ LOPZY (CYCLONE FM).",
    metadata={"keywords": ["radio host", "spanish host", "dj", "hype intro",
        "no spoiler", "spanish", "cyclone fm", "pofi"]})

chat = Protocol(spec=chat_protocol_spec)

@chat.on_message(ChatMessage)
async def on_chat(ctx: Context, sender: str, msg: ChatMessage):
    await ctx.send(sender, ChatAcknowledgement(
        timestamp=datetime.now(timezone.utc), acknowledged_msg_id=msg.msg_id))
    try:
        respuesta = desde_texto(msg.text() or "")
    except Exception as e:
        respuesta = (f"No pude procesar eso ({e}). Prueba: contexto=CYCLONE FM "
                     "en vivo, vibe=acido, energia=9, ciudad=San Francisco")
    await ctx.send(sender, ChatMessage(
        timestamp=datetime.now(timezone.utc), msg_id=uuid4(),
        content=[TextContent(type="text", text=respuesta)]))

@chat.on_message(ChatAcknowledgement)
async def on_ack(ctx: Context, sender: str, msg: ChatAcknowledgement):
    pass

agent.include(chat, publish_manifest=True)

structured = Protocol(name="pofi-locutor-structured", version="1.0.0")

@structured.on_message(LocutorRequest, replies={LocutorResponse})
async def on_structured(ctx: Context, sender: str, msg: LocutorRequest):
    await ctx.send(sender, locutor(msg))

agent.include(structured, publish_manifest=True)

if __name__ == "__main__":
    agent.run()
