"""POFI Radio Agent Market — trend_scout_agent (hosted version, single file).
Paste the whole file into Agentverse > Launch an Agent > Create an Agent (Blank).
No API keys. By Cyclone / DJ LOPZY (POFI / CYCLONE FM).
"""
import os
os.environ.setdefault("POFI_HOSTED", "1")

from uagents import Field, Model  # uagents.Model/Field = Pydantic v1; do not mix with v2


# ---------- Trend Scout ----------
class TrendRequest(Model):
    genero: str = Field(default="dubstep", description="Main genre of the set (field name: genero)")
    ciudad: str = Field(default="San Francisco", description="City / scene (field name: ciudad)")
    vibe: str = Field(default="ácido", description="Desired vibe: acid, dark, euphoric, chill...")
    minutos: int = Field(default=60, ge=10, le=480)


class TrendResponse(Model):
    genero: str
    ciudad: str
    vibe: str
    bpm_recomendado: str
    senales: list[str]
    temas_de_set: list[str]
    arco_de_energia: list[str]
    busquedas_sugeridas: list[str]
    nota: str


# ---------- Locutor ----------
class LocutorRequest(Model):
    contexto: str = Field(default="CYCLONE FM en vivo", description="Show / moment (field name: contexto)")
    vibe: str = Field(default="ácido")
    energia: int = Field(default=8, ge=1, le=10)
    ciudad: str = Field(default="San Francisco")
    # Cyclone hard rule: the surprise is NEVER revealed. These fields only
    # exist to verify they do NOT appear in the generated host script.
    artista_sorpresa: str = ""
    tema_sorpresa: str = ""


class LocutorResponse(Model):
    locucion: str
    sorpresa_protegida: bool
    duracion_estimada_seg: int


# ---------- Set Producer ----------
class Track(Model):
    nombre: str
    bpm: float = Field(gt=40, lt=260)
    energia: int = Field(ge=1, le=10)
    clave: str = Field(default="", description="Camelot key, e.g. 8A, 11B (field name: clave)")
    duracion_seg: int = Field(default=210, gt=0)


class SetRequest(Model):
    tracks: list[Track]
    energia_inicial: int = Field(default=5, ge=1, le=10)
    energia_pico: int = Field(default=9, ge=1, le=10)


class Transicion(Model):
    desde: str
    hacia: str
    nota: str
    compatibilidad: int  # 0-100


class SetResponse(Model):
    orden: list[str]
    transiciones: list[Transicion]
    duracion_total_min: float
    avisos: list[str]


import hashlib
import re
import unicodedata



def _norm(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", texto.lower())
    return "".join(c for c in texto if not unicodedata.combining(c)).strip()


def _pick(semilla: str, opciones: list[str], n: int) -> list[str]:
    """Deterministic hash-based selection: stable across runs."""
    orden = sorted(
        opciones,
        key=lambda o: hashlib.sha256(f"{semilla}|{o}".encode()).hexdigest(),
    )
    return orden[:n]


# ---------------------------------------------------------------- Trend Scout
PERFILES = {
    "dubstep": dict(bpm="138-150", senales=[
        "drops con silencio previo de 1 compás para que el golpe respire",
        "sub-bass limpio en mono, el resto del espectro para la locución",
        "fake drops: sube la tensión y corta a half-time",
        "vocal chops cortos como percusión, no como melodía",
        "segundo drop distinto del primero (switch-up) para no aburrir",
    ], temas=[
        "apertura cinematográfica -> primer drop sin aviso",
        "bloque ácido: tres temas seguidos subiendo energía",
        "respiro melódico a mitad de set y regreso al golpe",
        "cierre con el tema más pesado guardado como sorpresa",
    ]),
    "uk garage": dict(bpm="130-136", senales=[
        "shuffle y swing en hats, nada cuantizado a la fuerza",
        "bassline que conversa con el kick, no que lo tapa",
        "vocales soul cortadas en frases de 2 compases",
        "percusión 2-step con espacios: el silencio también baila",
    ], temas=[
        "arranque elegante de club, energía contenida",
        "subida gradual hasta el bloque más bailable",
        "cierre con clásico re-editado en clave garage",
    ]),
    "bass house": dict(bpm="124-128", senales=[
        "bajo rodante con sidechain marcado",
        "drops cortos y repetibles para mezclar rápido",
        "percusión house clásica con peso de festival",
    ], temas=[
        "warm-up groovy sin quemar los temas grandes",
        "bloque central de máxima energía",
        "salida con groove para enlazar al siguiente DJ",
    ]),
    "trap": dict(bpm="140-160 (half-time 70-80)", senales=[
        "808 afinado a la clave del tema, no solo golpe",
        "hi-hats con rolls antes del drop",
        "espacio para la voz: la locución entra en los huecos",
    ], temas=[
        "intro de tensión lenta y primer drop seco",
        "alternar temas vocales e instrumentales",
        "cierre épico con cuerdas o coro",
    ]),
    "hyperpop": dict(bpm="140-170", senales=[
        "síntesis brillante y saturada, estética de neón",
        "cambios bruscos de energía como recurso, no error",
        "vocales procesadas como instrumento principal",
    ], temas=[
        "apertura caótica controlada",
        "bloque de himnos cortos, mezcla cada 90 segundos",
        "final eufórico sin bajar la energía",
    ]),
    "techno": dict(bpm="128-138", senales=[
        "groove hipnótico: cambios pequeños, efecto grande",
        "kick y bajo como una sola máquina",
        "tensión larga antes de liberar",
    ], temas=[
        "construcción lenta de 15 minutos",
        "pico sostenido sin drops obvios",
        "aterrizaje progresivo",
    ]),
    "house": dict(bpm="122-126", senales=[
        "piano o cuerdas disco sobre groove moderno",
        "vocales diva en el estribillo, verso limpio",
        "bajo funky que empuja sin saturar",
    ], temas=[
        "apertura soleada de tarde",
        "bloque vocal de máxima conexión",
        "cierre clásico que todos reconocen",
    ]),
}
PERFIL_DEFAULT = dict(bpm="124-140", senales=[
    "contraste: alterna temas densos con temas con aire",
    "guarda el tema más fuerte para el último tercio",
    "cada transición debe contar algo: sube, baja o sorprende",
], temas=[
    "apertura que presenta la vibe sin quemar cartuchos",
    "desarrollo con subida de energía por bloques",
    "cierre memorable con sorpresa protegida",
])

CIUDADES = {
    "san francisco": "escena de club tech: mezcla precisa y sonido limpio ganan",
    "los angeles": "energía de festival: drops grandes y visuales importan",
    "miami": "groove latino y house con calor: la percusión manda",
    "bogota": "público que conoce el underground: arriesga con edits propios",
    "medellin": "techno y groove largo: paciencia en la construcción",
    "ciudad de mexico": "mezcla de géneros sin miedo: el cambio brusco bien hecho se celebra",
    "madrid": "club de madrugada: energía sostenida, pocos respiros",
    "barcelona": "electrónica de autor: selección fina sobre volumen",
}


def trend_scout(req: TrendRequest) -> TrendResponse:
    genero = _norm(req.genero)
    perfil = next(
        (v for k, v in PERFILES.items() if k in genero or genero in k),
        PERFIL_DEFAULT,
    )
    semilla = f"{genero}|{_norm(req.ciudad)}|{_norm(req.vibe)}"
    senales = _pick(semilla, perfil["senales"], min(4, len(perfil["senales"])))
    nota_ciudad = CIUDADES.get(_norm(req.ciudad))
    if nota_ciudad:
        senales.append(f"{req.ciudad}: {nota_ciudad}")
    bloques = max(3, req.minutos // 15)
    arco = []
    for i in range(bloques):
        frac = i / max(1, bloques - 1)
        energia = round(5 + 4 * frac) if frac < 0.85 else 7
        arco.append(f"bloque {i + 1}/{bloques}: energía objetivo {energia}/10")
    return TrendResponse(
        genero=req.genero,
        ciudad=req.ciudad,
        vibe=req.vibe,
        bpm_recomendado=perfil["bpm"],
        senales=senales,
        temas_de_set=perfil["temas"],
        arco_de_energia=arco,
        busquedas_sugeridas=[
            f"{req.genero} {req.vibe} edit {req.ciudad}",
            f"{req.genero} unreleased dubplate set",
            f"{req.genero} {perfil['bpm']} BPM new releases",
        ],
        nota="Señales heurísticas locales de cabina (sin datos en vivo ni API keys): "
             "criterio de DJ codificado, no una medición de tendencias de internet.",
    )


# ------------------------------------------------------------------- Locutor
# CYCLONE FM hard rule: NEVER reveal the next artist/track. It is a surprise.
APERTURAS = [
    "Estás en {contexto}, y lo que viene ahora no te lo voy a contar",
    "Sube el volumen, porque en {contexto} la sorpresa se guarda hasta que suena",
    "Esto es {contexto}: juguito de limón para los oídos",
    "Atención, {ciudad}: en {contexto} viene algo más ácido que el limón por la mañana",
]
MEDIOS = [
    "quédate pendiente, que el golpe llega sin avisar",
    "no te muevas de ahí, que lo próximo se siente en el pecho",
    "la vibra está {vibe} y todavía falta lo mejor",
    "respira, que la subida ya empezó y no piensa parar",
]
CIERRES = [
    "Esto apenas calienta. Quédate.",
    "Y eso que todavía no has escuchado nada.",
    "La sorpresa sigue guardada. Tú solo baila.",
    "Seguimos, que la noche es joven y el bajo también.",
]


def locutor(req: LocutorRequest) -> LocutorResponse:
    semilla = f"{req.contexto}|{req.vibe}|{req.energia}|{req.ciudad}"
    apertura = _pick(semilla + "a", APERTURAS, 1)[0].format(
        contexto=req.contexto, ciudad=req.ciudad)
    medio = _pick(semilla + "m", MEDIOS, 1)[0].format(vibe=req.vibe)
    cierre = _pick(semilla + "c", CIERRES, 1)[0]
    if req.energia >= 9:
        medio = medio.upper()
    texto = f"{apertura}; {medio}. {cierre}"
    # Rule check: the surprise must not appear, not even by accident.
    protegida = True
    for secreto in (req.artista_sorpresa, req.tema_sorpresa):
        if secreto and _norm(secreto) in _norm(texto):
            protegida = False
            texto = re.sub(re.escape(secreto), "la sorpresa", texto, flags=re.I)
    palabras = len(texto.split())
    return LocutorResponse(
        locucion=texto,
        sorpresa_protegida=protegida,
        duracion_estimada_seg=max(4, round(palabras / 2.6)),  # ~156 ppm radial
    )


# --------------------------------------------------------------- Set Producer
def _camelot(clave: str) -> tuple[int, str] | None:
    m = re.fullmatch(r"\s*(1[0-2]|[1-9])\s*([ABab])\s*", clave or "")
    return (int(m.group(1)), m.group(2).upper()) if m else None


def _compat_clave(a: str, b: str) -> int:
    ca, cb = _camelot(a), _camelot(b)
    if not ca or not cb:
        return 50  # unknown key: neutral, never invents
    if ca == cb:
        return 100
    if ca[0] == cb[0]:  # relativa mayor/menor
        return 90
    if ca[1] == cb[1] and (ca[0] - cb[0]) % 12 in (1, 11):
        return 85
    if ca[1] == cb[1] and (ca[0] - cb[0]) % 12 in (2, 10):
        return 60
    return 25


def _puntaje(a: Track, b: Track, energia_objetivo: float) -> float:
    bpm = max(0.0, 100 - abs(a.bpm - b.bpm) * 6)
    # double/half tempo also mixes (trap half-time <-> dubstep)
    if abs(a.bpm * 2 - b.bpm) < 4 or abs(a.bpm - b.bpm * 2) < 4:
        bpm = max(bpm, 80)
    energia = max(0.0, 100 - abs(b.energia - energia_objetivo) * 18)
    return 0.45 * bpm + 0.30 * _compat_clave(a.clave, b.clave) + 0.25 * energia


def set_producer(req: SetRequest) -> SetResponse:
    tracks = list(req.tracks)
    if not tracks:
        return SetResponse(orden=[], transiciones=[], duracion_total_min=0,
                           avisos=["Sin tracks: envía al menos uno."])
    # Opening: closest to the starting energy, without burning the peak.
    actual = min(tracks, key=lambda t: abs(t.energia - req.energia_inicial))
    orden = [actual]
    restantes = [t for t in tracks if t is not actual]
    transiciones: list[Transicion] = []
    avisos: list[str] = []
    total = len(tracks)
    while restantes:
        paso = len(orden) / max(1, total - 1)
        objetivo = req.energia_inicial + (req.energia_pico - req.energia_inicial) * min(1.0, paso * 1.15)
        siguiente = max(restantes, key=lambda t: _puntaje(actual, t, objetivo))
        score = round(_puntaje(actual, siguiente, objetivo))
        notas = []
        if abs(actual.bpm - siguiente.bpm) <= 3:
            notas.append(f"BPM casi clavado ({actual.bpm:g}→{siguiente.bpm:g}): mezcla larga")
        elif abs(actual.bpm * 2 - siguiente.bpm) < 4 or abs(actual.bpm - siguiente.bpm * 2) < 4:
            notas.append("doble/mitad de tempo: entra en el drop, no en el intro")
        else:
            notas.append(f"salto de BPM {actual.bpm:g}→{siguiente.bpm:g}: usa echo-out o corte en el drop")
            if abs(actual.bpm - siguiente.bpm) > 12:
                avisos.append(f"{actual.nombre} → {siguiente.nombre}: salto de BPM grande, prepara transición especial")
        compat = _compat_clave(actual.clave, siguiente.clave)
        if actual.clave and siguiente.clave:
            notas.append(f"claves {actual.clave}→{siguiente.clave} compatibilidad {compat}/100")
            if compat < 40:
                avisos.append(f"{actual.nombre} → {siguiente.nombre}: claves que chocan, mezcla solo percusión")
        if siguiente.energia > actual.energia:
            notas.append(f"energía sube {actual.energia}→{siguiente.energia}")
        elif siguiente.energia < actual.energia:
            notas.append(f"respiro de energía {actual.energia}→{siguiente.energia}")
        transiciones.append(Transicion(
            desde=actual.nombre, hacia=siguiente.nombre,
            nota="; ".join(notas), compatibilidad=score))
        orden.append(siguiente)
        restantes.remove(siguiente)
        actual = siguiente
    return SetResponse(
        orden=[t.nombre for t in orden],
        transiciones=transiciones,
        duracion_total_min=round(sum(t.duracion_seg for t in orden) / 60, 1),
        avisos=avisos,
    )


import json
import re


GENEROS = ["uk garage", "bass house", "dubstep", "hyperpop", "techno",
           "house", "trap", "drum and bass", "edm"]
VIBES = ["ácido", "acido", "oscuro", "eufórico", "euforico", "chill",
         "pesado", "melódico", "melodico", "festival", "underground"]


def _kv(texto: str) -> dict[str, str]:
    return {k.strip().lower(): v.strip()
            for k, v in re.findall(r"(\w+)\s*=\s*([^,;\n]+)", texto)}


def trend_desde_texto(texto: str) -> str:
    if texto.strip().startswith("{"):
        req = TrendRequest(**json.loads(texto))
    else:
        kv = _kv(texto)
        bajo = texto.lower()
        genero = kv.get("genero") or next((g for g in GENEROS if g in bajo), "dubstep")
        vibe = kv.get("vibe") or next((v for v in VIBES if v in bajo), "ácido")
        minutos = int(kv.get("minutos", 60))
        ciudad = kv.get("ciudad", "San Francisco")
        m = re.search(r"\ben\s+([A-ZÁÉÍÓÚ][\wáéíóú]+(?:\s+[A-ZÁÉÍÓÚ][\wáéíóú]+)?)", texto)
        if m and "ciudad" not in kv:
            ciudad = m.group(1)
        req = TrendRequest(genero=genero, ciudad=ciudad, vibe=vibe, minutos=minutos)
    r = trend_scout(req)
    return (
        f"🎧 Trend Scout — {r.genero} en {r.ciudad}, vibe {r.vibe}\n"
        f"BPM recomendado: {r.bpm_recomendado}\n\nSeñales de cabina:\n"
        + "\n".join(f"• {s}" for s in r.senales)
        + "\n\nTemas de set:\n" + "\n".join(f"• {t}" for t in r.temas_de_set)
        + "\n\nArco de energía:\n" + "\n".join(f"• {a}" for a in r.arco_de_energia)
        + "\n\nBúsquedas sugeridas:\n" + "\n".join(f"• {b}" for b in r.busquedas_sugeridas)
        + f"\n\n{r.nota}"
    )


def locutor_desde_texto(texto: str) -> str:
    if texto.strip().startswith("{"):
        req = LocutorRequest(**json.loads(texto))
    else:
        kv = _kv(texto)
        bajo = texto.lower()
        vibe = kv.get("vibe") or next((v for v in VIBES if v in bajo), "ácido")
        req = LocutorRequest(
            contexto=kv.get("contexto", "CYCLONE FM en vivo"),
            vibe=vibe,
            energia=int(kv.get("energia", 8)),
            ciudad=kv.get("ciudad", "San Francisco"),
            artista_sorpresa=kv.get("artista_sorpresa", ""),
            tema_sorpresa=kv.get("tema_sorpresa", ""),
        )
    r = locutor(req)
    return (f"🎙️ Locución ({r.duracion_estimada_seg}s aprox., sorpresa protegida: "
            f"{'sí' if r.sorpresa_protegida else 'revisar'}):\n\n“{r.locucion}”")


def set_desde_texto(texto: str) -> str:
    texto = texto.strip()
    if texto.startswith("{"):
        req = SetRequest(**json.loads(texto))
    else:
        # Lines: name, BPM, energy, Camelot key[, duration_sec]
        tracks = []
        for linea in texto.splitlines():
            partes = [p.strip() for p in linea.split(",")]
            if len(partes) >= 3 and re.search(r"\d", partes[1]):
                tracks.append(Track(
                    nombre=partes[0], bpm=float(partes[1]),
                    energia=int(float(partes[2])),
                    clave=partes[3] if len(partes) > 3 else "",
                    duracion_seg=int(partes[4]) if len(partes) > 4 else 210,
                ))
        if not tracks:
            return ("Envíame los tracks, uno por línea:\n"
                    "Nombre, BPM, energía(1-10), claveCamelot\n"
                    "Ejemplo:\nIntro Ácido, 140, 6, 8A\nGolpe Seco, 142, 9, 8A")
        req = SetRequest(tracks=tracks)
    r = set_producer(req)
    salida = [f"🎚️ Orden del set ({r.duracion_total_min} min):"]
    salida += [f"{i + 1}. {n}" for i, n in enumerate(r.orden)]
    salida.append("\nTransiciones:")
    salida += [f"• {t.desde} → {t.hacia} [{t.compatibilidad}/100]: {t.nota}"
               for t in r.transiciones]
    if r.avisos:
        salida.append("\n⚠️ Avisos:")
        salida += [f"• {a}" for a in r.avisos]
    return "\n".join(salida)


import os
from datetime import datetime, timezone
from uuid import uuid4

from uagents import Agent, Context, Protocol
from uagents_core.registration import AgentRegistrationPolicy
from uagents_core.contrib.protocols.chat import (
    ChatAcknowledgement,
    ChatMessage,
    TextContent,
    chat_protocol_spec,
)


class _SinRegistro(AgentRegistrationPolicy):
    """Local/offline demo only: no Almanac registration (POFI_LOCAL_ONLY=1)."""
    async def register(self, *args, **kwargs):
        return None


def _texto_chat(texto: str) -> ChatMessage:
    return ChatMessage(
        timestamp=datetime.now(timezone.utc),
        msg_id=uuid4(),
        content=[TextContent(type="text", text=texto)],
    )


def crear_agente(*, nombre: str, descripcion: str, puerto: int,
                 semilla_env: str, manejar_texto, modelo_req, modelo_resp,
                 manejar_modelo) -> Agent:
    """manejar_texto: str->str (ASI:One chat handler).
    manejar_modelo: request model->response model (agent-to-agent)."""
    if os.environ.get("POFI_HOSTED") == "1":
        # Agentverse Hosted Agent: the platform provides identity/hosting.
        agent = Agent(name=nombre, description=descripcion)
        _incluir(agent, nombre, manejar_texto, modelo_req, modelo_resp, manejar_modelo)
        return agent
    agent = Agent(
        name=nombre,
        description=descripcion,
        port=puerto,
        # Seed from the environment: never hardcode the real one or upload it to a repo.
        seed=os.environ.get(semilla_env, f"dev-only-{nombre}-cambiar-en-produccion"),
        endpoint=[f"http://127.0.0.1:{puerto}/submit"],
        mailbox=os.environ.get("POFI_MAILBOX", "0") == "1",
        registration_policy=_SinRegistro() if os.environ.get("POFI_LOCAL_ONLY") == "1" else None,
        publish_agent_details=True,
    )

    _incluir(agent, nombre, manejar_texto, modelo_req, modelo_resp, manejar_modelo)
    return agent


def _incluir(agent, nombre, manejar_texto, modelo_req, modelo_resp, manejar_modelo):
    chat = Protocol(spec=chat_protocol_spec)

    @chat.on_message(ChatMessage)
    async def _chat(ctx: Context, sender: str, msg: ChatMessage):
        await ctx.send(sender, ChatAcknowledgement(
            timestamp=datetime.now(timezone.utc),
            acknowledged_msg_id=msg.msg_id))
        texto = msg.text() or ""
        try:
            respuesta = manejar_texto(texto)
        except Exception as exc:  # a useful reply, never silence
            respuesta = f"I could not process that ({exc}). Check the example format in the README."
        await ctx.send(sender, _texto_chat(respuesta))

    @chat.on_message(ChatAcknowledgement)
    async def _ack(ctx: Context, sender: str, msg: ChatAcknowledgement):
        pass

    agent.include(chat, publish_manifest=True)

    estructurado = Protocol(name=f"{nombre}-structured", version="1.0.0")

    @estructurado.on_message(modelo_req, replies={modelo_resp})
    async def _estructurado(ctx: Context, sender: str, msg):
        await ctx.send(sender, manejar_modelo(msg))

    agent.include(estructurado, publish_manifest=True)

    @agent.on_event("startup")
    async def _inicio(ctx: Context):
        ctx.logger.info(f"{nombre} ready. Address: {agent.address}")

    return agent


import os, sys

agent = crear_agente(
    nombre="pofi-trend-scout",
    descripcion="DJ set trend scout: genre, city and vibe in; booth signals, set themes, BPM range and energy arc out. Local deterministic logic, no API keys. By Cyclone / DJ LOPZY (POFI / CYCLONE FM).",
    puerto=8101, semilla_env="POFI_TREND_SEED",
    manejar_texto=trend_desde_texto,
    modelo_req=TrendRequest, modelo_resp=TrendResponse, manejar_modelo=trend_scout,
)

