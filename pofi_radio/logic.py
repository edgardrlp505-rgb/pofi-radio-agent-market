"""Deterministic local logic for POFI Radio Agent Market.

No API keys, no network, no LLM: Cyclone / DJ LOPZY DJ/radio rules
encoded in code. Same input -> same output (verifiable in the demo).
"""
from __future__ import annotations

import hashlib
import re
import unicodedata

from .models import (
    LocutorRequest,
    LocutorResponse,
    SetRequest,
    SetResponse,
    Track,
    Transicion,
    TrendRequest,
    TrendResponse,
    JingleRequest,
    JingleResponse,
    CrowdRequest,
    CrowdResponse,
    PromoRequest,
    PromoResponse,
)


def _norm(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", texto.lower())
    return "".join(c for c in texto if not unicodedata.combining(c)).strip()


VIBE_EN = {"acido": "acid", "oscuro": "dark", "euforico": "euphoric",
           "pesado": "heavy", "melodico": "melodic"}


def _vibe_en(vibe: str) -> str:
    return VIBE_EN.get(_norm(vibe), vibe)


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
        "drops with one bar of silence first so the hit can breathe",
        "clean mono sub-bass, leaving the rest of the spectrum for the host",
        "fake drops: build the tension, then cut to half-time",
        "short vocal chops as percussion, not melody",
        "a second drop that switches up from the first so it never gets boring",
    ], temas=[
        "cinematic opening -> first drop with no warning",
        "acid block: three tracks in a row, energy rising",
        "melodic breather mid-set, then back to the hit",
        "close with the heaviest track kept as the surprise",
    ]),
    "uk garage": dict(bpm="130-136", senales=[
        "shuffle and swing in the hats, nothing forced onto the grid",
        "a bassline that talks with the kick instead of covering it",
        "soul vocals chopped into two-bar phrases",
        "2-step percussion with space: the silence dances too",
    ], temas=[
        "elegant club start, energy held back",
        "gradual climb to the most danceable block",
        "close with a classic re-edited in a garage key",
    ]),
    "bass house": dict(bpm="124-128", senales=[
        "rolling bass with clear sidechain pumping",
        "short, repeatable drops for fast mixing",
        "classic house percussion with festival weight",
    ], temas=[
        "groovy warm-up without burning the big tracks",
        "peak-energy middle block",
        "groovy exit that hands off to the next DJ",
    ]),
    "trap": dict(bpm="140-160 (half-time 70-80)", senales=[
        "808 tuned to the track key, not just a thump",
        "hi-hat rolls right before the drop",
        "room for the voice: the host lands in the gaps",
    ], temas=[
        "slow tension intro and a dry first drop",
        "alternate vocal and instrumental tracks",
        "epic close with strings or a choir",
    ]),
    "hyperpop": dict(bpm="140-170", senales=[
        "bright, saturated synths with a neon aesthetic",
        "sudden energy shifts as a feature, not a mistake",
        "processed vocals as the lead instrument",
    ], temas=[
        "controlled chaotic opening",
        "short-anthem block, mixing every 90 seconds",
        "euphoric finish without dropping the energy",
    ]),
    "techno": dict(bpm="128-138", senales=[
        "hypnotic groove: small changes, big effect",
        "kick and bass moving as one machine",
        "long tension before the release",
    ], temas=[
        "slow 15-minute build",
        "sustained peak with no obvious drops",
        "progressive landing",
    ]),
    "house": dict(bpm="122-126", senales=[
        "disco piano or strings over a modern groove",
        "diva vocals on the chorus, clean verses",
        "funky bass that pushes without saturating",
    ], temas=[
        "sunny afternoon opening",
        "peak vocal-connection block",
        "classic closer everyone recognizes",
    ]),
}
PERFIL_DEFAULT = dict(bpm="124-140", senales=[
    "contrast: alternate dense tracks with tracks that breathe",
    "save the strongest track for the final third",
    "every transition should say something: lift, drop, or surprise",
], temas=[
    "opening that sets the vibe without burning your best cards",
    "development with energy rising block by block",
    "memorable close with the surprise protected",
])

CIUDADES = {
    "san francisco": "tech club scene: precise mixing and clean sound win",
    "los angeles": "festival energy: big drops and visuals matter",
    "miami": "Latin groove and warm house: percussion leads",
    "bogota": "a crowd that knows the underground: take risks with your own edits",
    "medellin": "techno and long grooves: patience in the build",
    "ciudad de mexico": "fearless genre mixing: a sharp turn done right gets celebrated",
    "madrid": "late-night club: sustained energy, few breathers",
    "barcelona": "authored electronic music: fine selection over volume",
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
        arco.append(f"block {i + 1}/{bloques}: target energy {energia}/10")
    return TrendResponse(
        genero=req.genero,
        ciudad=req.ciudad,
        vibe=_vibe_en(req.vibe),
        bpm_recomendado=perfil["bpm"],
        senales=senales,
        temas_de_set=perfil["temas"],
        arco_de_energia=arco,
        busquedas_sugeridas=[
            f"{req.genero} {_vibe_en(req.vibe)} edit {req.ciudad}",
            f"{req.genero} unreleased dubplate set",
            f"{req.genero} {perfil['bpm']} BPM new releases",
        ],
        nota="Local booth heuristics (no live data, no API keys): "
             "encoded DJ judgment, not a measurement of internet trends.",
    )


# ------------------------------------------------------------------- Locutor
# CYCLONE FM hard rule: NEVER reveal the next artist/track. It is a surprise.
APERTURAS = [
    "You are locked into {contexto}, and I am not telling you what comes next",
    "Turn it up, because on {contexto} the surprise stays locked until it drops",
    "This is {contexto}: lemon juice for your ears",
    "{ciudad}, listen up: {contexto} has something coming more acidic than lemon in the morning",
]
MEDIOS = [
    "stay locked in, because the hit lands with no warning",
    "do not move, because what is next hits you in the chest",
    "the vibe is {vibe} and the best part is still coming",
    "take a breath, because the climb has started and it is not stopping",
]
CIERRES = [
    "We are just warming up. Stay with us.",
    "And you have not heard anything yet.",
    "The surprise stays locked. You just dance.",
    "We keep going, because the night is young and so is the bass.",
]


def locutor(req: LocutorRequest) -> LocutorResponse:
    semilla = f"{req.contexto}|{req.vibe}|{req.energia}|{req.ciudad}"
    contexto = req.contexto.replace("en vivo", "live")
    apertura = _pick(semilla + "a", APERTURAS, 1)[0].format(
        contexto=contexto, ciudad=req.ciudad)
    medio = _pick(semilla + "m", MEDIOS, 1)[0].format(vibe=_vibe_en(req.vibe))
    cierre = _pick(semilla + "c", CIERRES, 1)[0]
    if req.energia >= 9:
        medio = medio.upper()
    texto = f"{apertura}; {medio}. {cierre}"
    # Rule check: the surprise must not appear, not even by accident.
    protegida = True
    for secreto in (req.artista_sorpresa, req.tema_sorpresa):
        if secreto and _norm(secreto) in _norm(texto):
            protegida = False
            texto = re.sub(re.escape(secreto), "the surprise", texto, flags=re.I)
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
                           avisos=["No tracks: send at least one."])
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
            notas.append(f"BPM locked in ({actual.bpm:g}->{siguiente.bpm:g}): long blend")
        elif abs(actual.bpm * 2 - siguiente.bpm) < 4 or abs(actual.bpm - siguiente.bpm * 2) < 4:
            notas.append("double/half tempo: enter on the drop, not the intro")
        else:
            notas.append(f"BPM jump {actual.bpm:g}->{siguiente.bpm:g}: use an echo-out or cut on the drop")
            if abs(actual.bpm - siguiente.bpm) > 12:
                avisos.append(f"{actual.nombre} → {siguiente.nombre}: big BPM jump, prepare a special transition")
        compat = _compat_clave(actual.clave, siguiente.clave)
        if actual.clave and siguiente.clave:
            notas.append(f"keys {actual.clave}->{siguiente.clave} compatibility {compat}/100")
            if compat < 40:
                avisos.append(f"{actual.nombre} → {siguiente.nombre}: clashing keys, mix percussion only")
        if siguiente.energia > actual.energia:
            notas.append(f"energy rises {actual.energia}->{siguiente.energia}")
        elif siguiente.energia < actual.energia:
            notas.append(f"energy breather {actual.energia}->{siguiente.energia}")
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


# --------------------------------------------------------------- Jingle Hook
def _protect(text: str, secrets) -> tuple[str, bool]:
    protected = True
    for secret in secrets:
        if secret and _norm(secret) in _norm(text):
            protected = False
            text = re.sub(re.escape(secret), "the surprise", text, flags=re.I)
    return text, protected


def jingle_hook(req: JingleRequest) -> JingleResponse:
    seed = f"{req.brand}|{req.vibe}|{req.genre}|{req.city}"
    hooks = [
        f"{req.brand}, turn it up: {req.genre} pressure with a {req.vibe} twist",
        f"From {req.city} to the whole floor, {req.brand} brings the {req.vibe} heat",
        f"{req.brand} locked in, bass up, surprise still sealed",
        f"One signal, one floor, {req.brand} more acidic than lemon in the morning",
    ]
    slogans = [
        f"{req.brand}: lemon juice for your ears",
        f"{req.brand}: where the surprise stays locked",
        f"{req.brand}: {req.city} bass, no warning",
        f"{req.brand}: turn it up, do not move",
    ]
    hook = _pick(seed + "h", hooks, 1)[0]
    slogan = _pick(seed + "s", slogans, 1)[0]
    chant = f"{req.brand.upper()}! {req.brand.upper()}! Bass up, hands up!"
    secrets = (req.surprise_artist, req.surprise_track)
    hook, p1 = _protect(hook, secrets)
    slogan, p2 = _protect(slogan, secrets)
    chant, p3 = _protect(chant, secrets)
    return JingleResponse(hook=hook, slogan=slogan, chant=chant,
                          surprise_protected=p1 and p2 and p3)


# -------------------------------------------------------------- Crowd Reader
def crowd_reader(req: CrowdRequest) -> CrowdResponse:
    size = "packed" if req.crowd_size >= 800 else "healthy" if req.crowd_size >= 200 else "intimate"
    if req.energy <= 3:
        state = f"{size} floor, energy low at {req.energy}/10"
        move = "play a familiar vocal hook, shorten transitions, and invite hands up before the next drop"
        bpm = "+2 to +4 BPM"
        risk = "do not burn the peak track yet; rebuild trust first"
    elif req.energy <= 6:
        state = f"{size} floor, energy building at {req.energy}/10"
        move = "raise pressure with a rolling bassline, then a fake drop into the real hit"
        bpm = "+1 to +3 BPM"
        risk = "avoid a long breakdown; keep the floor moving"
    elif req.energy <= 8:
        state = f"{size} floor, energy hot at {req.energy}/10"
        move = "ride the peak for two tracks, then give a melodic breather without losing the groove"
        bpm = "hold BPM, add contrast"
        risk = "watch fatigue; contrast beats more volume"
    else:
        state = f"{size} floor, energy maximum at {req.energy}/10"
        move = "drop the guarded surprise now, then land with a groovy exit track"
        bpm = "hold BPM, then -2 BPM on landing"
        risk = "peak cannot last; plan the landing before the floor crashes"
    cue = f"{req.time} in the booth: {req.vibe} {req.genre}, hands up, surprise stays locked until it drops."
    return CrowdResponse(crowd_state=state, next_move=move, bpm_shift=bpm,
                         host_cue=cue, risk=risk)


# -------------------------------------------------------------- Promo Writer
def promo_writer(req: PromoRequest) -> PromoResponse:
    seed = f"{req.event}|{req.city}|{req.genre}|{req.vibe}|{req.date}"
    headlines = [
        f"{req.city}, {req.event} is coming in {req.vibe}",
        f"{req.event}: {req.genre} pressure, surprise locked",
        f"One night, one floor: {req.event} in {req.city}",
    ]
    headline = _pick(seed + "h", headlines, 1)[0]
    copy = (f"{req.date} in {req.city}: {req.event} brings {req.vibe} {req.genre}, "
            f"heavy bass, clean transitions and a guarded surprise nobody gets to spoil. "
            f"Come early, stay locked in, and do not move when the drop lands.")
    caption = f"{req.city} — {req.event} {req.date}. {req.vibe} {req.genre}, bass up, surprise locked. 🎧🔥"
    tags = ["#POFI", "#CYCLONEFM", "#DJLOPZY", f"#{req.genre.replace(' ', '')}", f"#{req.city.replace(' ', '')}"]
    secrets = (req.surprise_artist, req.surprise_track)
    headline, p1 = _protect(headline, secrets)
    copy, p2 = _protect(copy, secrets)
    caption, p3 = _protect(caption, secrets)
    return PromoResponse(headline=headline, promo_copy=copy, social_caption=caption,
                         hashtags=tags, surprise_protected=p1 and p2 and p3)
