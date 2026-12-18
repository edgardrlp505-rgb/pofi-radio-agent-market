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
    MixRequest, MixResponse, VocalRequest, VocalResponse,
    MasterRequest, MasterResponse,
    DawRequest, DawResponse, StemRequest, StemResponse,
    ExportRequest, ExportResponse,
    CoverRequest, CoverResponse, LyricRequest, LyricResponse,
    ReleaseRequest, ReleaseResponse,
    AssistantRequest, AssistantResponse, TaskRequest, TaskResponse,
    VoiceRequest, VoiceResponse,
    LoopRequest, LoopResponse, PresetRequest, PresetResponse,
    PluginRequest, PluginResponse,
    ArchitectureRequest, ArchitectureResponse, StageRequest, StageResponse,
    BlueprintRequest, BlueprintResponse, UnityRequest, UnityResponse,
    GlassesRequest, GlassesResponse, ConnectorRequest, ConnectorResponse,
    SupplementRequest, SupplementResponse, UiRequest, UiResponse,
    BuilderRequest, BuilderResponse,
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


# ---------------------------------------------------------------- Mix Doctor
def mix_doctor(req: MixRequest) -> MixResponse:
    p = _norm(req.problems)
    diagnosis, eq, comp, side = [], [], [], []
    if any(w in p for w in ("mud", "muddy", "boxy", "low end", "bass")):
        diagnosis.append("Low-mid buildup is masking kick, bass and vocal clarity")
        eq += ["High-pass non-bass tracks at 80-120 Hz, 18 dB/oct",
               "Cut 250-400 Hz by 2-4 dB, Q 1.0, on pads/synths before boosting anything",
               "Keep sub below 80 Hz mono; check phase against the kick"]
    if any(w in p for w in ("kick", "bass", "clash", "pump")):
        diagnosis.append("Kick and bass compete for the same transient and sustain")
        side += [f"Sidechain bass from kick: threshold for 3-5 dB gain reduction, attack 0.1-1 ms, release {round(60000/req.bpm/4)} ms (16th-note at {req.bpm:g} BPM), lookahead on if available",
                 "Choose one owner below 60 Hz: kick OR sub, not both at full level",
                 "Shorten kick decay or bass note length before adding more compression"]
    if any(w in p for w in ("harsh", "bright", "sibil", "piercing")):
        diagnosis.append("Upper-mid harshness is likely stacking across synths/vocals")
        eq += ["Dynamic EQ cut 3-6 kHz, 2-3 dB, only when it spikes",
               "De-ess vocals 5-8 kHz before brightening the mix bus"]
    if any(w in p for w in ("vocal", "buried", "quiet")):
        diagnosis.append("Vocal lacks a clear pocket, not just volume")
        eq += ["Cut competing synths 2-4 kHz by 1.5-3 dB during vocal phrases",
               "Automate vocal +1 to +2 dB into choruses instead of one static level"]
        comp.append("Vocal bus: 3:1, attack 5-10 ms, release 80-120 ms, 3-5 dB reduction, then a fast limiter catching 1-2 dB peaks")
    if any(w in p for w in ("flat", "weak", "small", "thin")):
        diagnosis.append("Contrast is missing: everything is loud, so nothing feels big")
        comp += ["Parallel drum bus: 4:1, attack 10 ms, release 100 ms, blend 20-30% under dry drums",
                 "Leave 3-6 dB headroom before mastering; loudness comes last"]
    if not diagnosis:
        diagnosis.append(f"No single fault named for {req.genre}; start with gain staging and reference matching")
        eq += ["Gain-stage every track to peak near -12 dBFS before plugins",
               "Reference A/B at equal loudness every 15 minutes"]
    comp.append("Mix bus glue only: 2:1, attack 30 ms, release auto/200 ms, 1-2 dB reduction maximum")
    if not side:
        side.append("Sidechain pads/bass lightly from kick: 2-3 dB reduction, fast attack, release timed to groove")
    return MixResponse(
        diagnosis=diagnosis, eq_steps=eq, compression_steps=comp,
        sidechain_steps=side,
        checklist=["Mono check: kick, sub, snare and lead vocal stay centered",
                   "Low-volume check: vocal, kick and snare still read at conversation level",
                   "Reference check at matched loudness, not matched peak",
                   "Export a 24-bit WAV premaster peaking near -6 dBFS"],
        note="Audition-style assistant plan with exact starting values; it does not edit your audio file. Trust ears over numbers.")


# --------------------------------------------------------------- Vocal Chain
def vocal_chain(req: VocalRequest) -> VocalResponse:
    style = _norm(req.style)
    rap = any(w in style for w in ("rap", "hip", "trap"))
    host = any(w in style for w in ("host", "stream", "podcast", "radio"))
    chain = [
        "1. Gain/clip gain: peaks -12 to -6 dBFS, average near -18 dBFS; fix level before plugins",
        "2. Cleanup EQ: high-pass 70-90 Hz (singer) / 60-80 Hz (rapper) / 80-100 Hz (host), 18 dB/oct",
        "3. Subtractive EQ: cut boxiness 300-500 Hz by 2-3 dB Q1; cut nasal 800 Hz-1 kHz by 1-2 dB if needed",
        "4. De-esser: 5-8 kHz band, threshold for 3-6 dB reduction only on S/T sounds",
        "5. Compressor 1 (leveling): 3:1, attack 5-10 ms, release 80-120 ms, 3-5 dB gain reduction",
        "6. Compressor 2 (character, optional): 2:1, attack 20-30 ms, release 150-250 ms, 1-3 dB reduction",
        "7. Presence EQ: gentle shelf +1.5 to +3 dB at 10-12 kHz after de-essing, never before",
        "8. Saturation: 5-15% drive / -20 to -14 dB blend for density without fizz",
    ]
    if rap:
        chain += ["9. Ad-lib bus: high-pass 300 Hz, low-pass 8 kHz, delay 1/8 dotted, feedback 20-30%, tucked -8 to -12 dB under lead",
                  "10. Lead delay throw: 1/4 note, feedback 25%, high-pass delay return 300 Hz, automate only phrase endings"]
    elif host:
        chain += ["9. Broadcast density: limiter ceiling -3 dBFS for voice bus, 1-2 dB reduction on peaks",
                  "10. Room control: expander/gate threshold just below speech, attack 1 ms, release 150-250 ms"]
    else:
        chain += ["9. Reverb send: plate/hall 1.6-2.4 s decay, pre-delay 30-60 ms, high-pass return 250 Hz, low-pass return 6-8 kHz",
                  "10. Delay send: 1/8 or dotted 1/8, feedback 20-35%, sidechain delay from lead vocal 2-4 dB"]
    tips = [f"Mic ({req.microphone}): 15-20 cm distance, slightly off-axis, pop filter 5-8 cm from capsule",
            "Record dry at 24-bit/48 kHz; print effects later, keep a clean take",
            "Comp the best phrases first, tune timing before tuning pitch"]
    if "harsh" in _norm(req.problem) or "sibil" in _norm(req.problem):
        tips.append("Harsh S: move mic 2-3 cm off-axis and lower de-esser threshold before cutting all treble")
    if "buried" in _norm(req.problem):
        tips.append("Buried vocal: cut music 2-4 kHz by 2 dB and automate vocal phrases +1.5 dB")
    return VocalResponse(chain=chain,
        settings=[f"Style: {req.style} | Genre: {req.genre}",
                  "Target vocal bus peak: -6 to -3 dBFS before mix bus",
                  "Reverb/delay on sends, not inserts, so dry vocal stays upfront"],
        recording_tips=tips,
        note="Audition-style vocal chain plan with exact starting values; it does not process your recording.")


# ------------------------------------------------------------ Mastering Coach
PLATFORMS = {
    "spotify": ("-14 LUFS integrated (normalization target)", "-1.0 dBTP"),
    "youtube": ("-14 LUFS integrated", "-1.0 dBTP"),
    "apple": ("-16 LUFS integrated", "-1.0 dBTP"),
    "apple music": ("-16 LUFS integrated", "-1.0 dBTP"),
    "tidal": ("-14 LUFS integrated", "-1.0 dBTP"),
    "soundcloud": ("-14 to -10 LUFS integrated", "-1.0 dBTP"),
    "club": ("-8 to -6 LUFS integrated for DJ/club version", "-0.3 dBTP"),
    "dj": ("-8 to -6 LUFS integrated for DJ/club version", "-0.3 dBTP"),
    "podcast": ("-16 LUFS stereo / -19 LUFS mono", "-1.0 dBTP"),
}

def mastering_coach(req: MasterRequest) -> MasterResponse:
    target, ceiling = PLATFORMS.get(_norm(req.platform), ("-14 LUFS integrated", "-1.0 dBTP"))
    warnings = []
    if req.true_peak_db > -1.0:
        warnings.append(f"True peak {req.true_peak_db:g} dBTP is above the safe ceiling; set limiter ceiling to {ceiling} with true-peak detection on")
    if req.current_lufs > -8:
        warnings.append("Very loud master: streaming normalization will turn it down; check punch and low-end distortion after limiting")
    if req.current_lufs < -18:
        warnings.append("Quiet master: raise limiter input in 1 dB steps and re-check transients; do not just normalize peaks")
    chain = [
        "1. Corrective EQ: high-pass 20-25 Hz only if rumble exists; fix mix problems in the mix first",
        "2. Stereo control: mono below 80-100 Hz; check side channel for phasey bass",
        "3. Bus compression: 1.5:1 to 2:1, attack 30 ms, release 150-250 ms, 0.5-1.5 dB reduction",
        "4. Saturation/clipping (optional, electronic genres): clip 1-2 dB of drum peaks before limiter",
        "5. Limiter: true-peak on, ceiling " + ceiling + ", increase input until short-term loudness matches target without pumping",
        "6. Dither only when reducing bit depth for final 16-bit export; keep 24-bit WAV master undithered",
    ]
    return MasterResponse(target_lufs=target, true_peak_ceiling=ceiling, chain=chain,
        export_checklist=[f"Platform: {req.platform} | Genre: {req.genre}",
                          "Export WAV 24-bit/48 kHz (or session sample rate), no MP3 as master",
                          "Check intro/outro tails, fades 5-10 ms minimum to avoid clicks",
                          "Listen start-to-finish on phone speaker, earbuds and car/club system",
                          "Keep an instrumental and a clean version beside the master"],
        warnings=warnings or ["No loudness red flags from the numbers provided; still verify with a true-peak meter"],
        note="Mastering plan with exact targets; it does not master your audio file. Platform targets change, verify before release.")



# -------------------------------------------------------------- DAW Automator
DAW_PLANS = {
    "fl": ("FL Studio",
        ["Template channels: KICK, SNARE/CLAP, HATS, BASS/SUB, SYNTHS, VOCALS, FX, MASTER; color-code drums red, bass purple, vocals cyan",
         "Mixer inserts: 1 Drums bus, 2 Bass bus, 3 Music bus, 4 Vocal bus, 5 FX returns, Master last with limiter only at export stage",
         "Save as template: File > Save as template after setting tempo, time signature and sample rate 48 kHz"],
        ["Route kick to its own mixer track, then sidechain bass track to kick: Fruity Limiter > Sidechain input = kick, threshold for 3-5 dB reduction, attack 1 ms, release 80-150 ms",
         "Route vocals to Vocal bus; sends: reverb 15-25%, delay 10-20%, parallel compression 20% blend",
         "Playlist markers: Intro, Build, Drop, Break, Drop 2, Outro; name patterns by section, not Pattern 1/2/3"],
        ["Ctrl+B duplicate pattern/clip, Ctrl+L link channel to mixer track, Alt+click solo, F9 mixer, F5 playlist, Ctrl+Shift+H humanize",
         "Macro: Patcher preset 'POFI Vocal' = EQ > de-esser > comp > saturation; Patcher 'POFI Sidechain' mapped to one knob 0-100%"],
        ["Automate filter cutoff and vocal delay throws with automation clips; name them AUTO_cutoff, AUTO_delay_throw",
         "Use Edison/NewTone only on copies; keep dry vocal clips muted on a BACKUP track"]),
    "ableton": ("Ableton Live",
        ["Template tracks/groups: DRUMS, BASS, MUSIC, VOCALS, FX returns A Reverb / B Delay, MASTER; save as default Live Set template",
         "Session defaults: 48 kHz, buffer 128 samples recording / 512 mixing, warp long samples to Complex Pro",
         "Racks: 'POFI Vocal Rack', 'POFI Drum Bus', 'POFI Sidechain' with macros mapped before saving template"],
        ["Sidechain: Compressor on bass, Sidechain ON, Audio From = Kick (Post FX), ratio 4:1, attack 0.1-1 ms, release 80-150 ms, 3-5 dB reduction",
         "Returns: A Reverb high-passed 250 Hz, B Delay dotted 1/8 high-passed 300 Hz; sends from vocal/music only",
         "Freeze/flatten heavy synth tracks before mixing; keep MIDI originals disabled in a BACKUP group"],
        ["Cmd/Ctrl+D duplicate, Cmd/Ctrl+E split, Cmd/Ctrl+L loop selection, Tab Session/Arrangement, 0 deactivate clip, A automation mode",
         "Macro map: Rack Macro 1 = sidechain amount, 2 = vocal air, 3 = delay throw, 4 = master drive; name macros, never leave Macro 1"],
        ["Draw automation in Arrangement for filter, send throws and vocal rides; use clip envelopes for per-clip repeats",
         "Export stems: File > Export Audio/Video > Rendered Track = All Individual Tracks, WAV 24-bit, normalize OFF"]),
    "logic": ("Logic Pro",
        ["Template tracks/stacks: DRUMS, BASS, MUSIC, VOCALS, FX auxes; save Project Template with screenset 1 Arrange, 2 Mixer, 3 Piano Roll",
         "Project settings: 48 kHz, 24-bit recording, low-latency mode for tracking, buffer 128 recording / 512 mixing",
         "Channel strip settings: 'POFI Vocal', 'POFI Drum Bus', 'POFI Master' saved in template"],
        ["Sidechain: Compressor on bass, Side Chain input = Kick bus, ratio 4:1, attack 1 ms, release 80-150 ms, 3-5 dB reduction",
         "Aux sends: Bus 10 Reverb, Bus 11 Delay, Bus 12 Parallel Comp; pre-fader only for delay throws",
         "Track stacks for drums/vocals; bounce in place heavy software instruments, keep MIDI muted backup"],
        ["Cmd+D duplicate, Cmd+T split at playhead, L loop, A automation, X mixer, E editor, Cmd+B bounce",
         "Smart Controls map: knob 1 sidechain, 2 vocal presence, 3 reverb send, 4 delay throw; save as patch"],
        ["Track automation for vocal rides and filter moves; region automation for clip-level repeats",
         "Export stems: File > Export > All Tracks as Audio Files, WAV 24-bit, normalize OFF, include volume/pan only if intended"]),
}

def daw_automator(req: DawRequest) -> DawResponse:
    key = _norm(req.daw)
    plan_key = "fl" if "fl" in key or "fruity" in key else "logic" if "logic" in key else "ableton"
    name, template, routing, macros, automation = DAW_PLANS[plan_key]
    goal = _norm(req.goal)
    extra = []
    if "vocal" in goal or "record" in goal:
        extra.append("Vocal session: record dry takes on separate lanes, comp first, then tune timing before pitch; keep one clean backup take muted")
    if "stem" in goal or "export" in goal:
        extra.append("Stem export: render drums, bass, music, vocals, FX and full mix; normalize OFF, same start point for every stem")
    if "sidechain" in goal:
        extra.append("Sidechain check: solo kick+bass, aim 3-5 dB pumping on bass only; if whole mix pumps, move sidechain off the master")
    return DawResponse(daw=name, template=template + [f"Goal: {req.goal} | Genre: {req.genre} | Level: {req.level}"],
        routing_steps=routing, macros_shortcuts=macros,
        automation_steps=automation + extra,
        checklist=["Save template before recording; version projects Song_v01, Song_v02, never overwrite the only copy",
                   "Name tracks, buses, automation and exports by function, not by plugin",
                   "Backup project + stems in two places before mastering"],
        note="Exact DAW workflow plan; it does not control FL Studio, Ableton or Logic Pro for you.")


# ---------------------------------------------------------------- Stem Master
def stem_master(req: StemRequest) -> StemResponse:
    stems = [s.strip().lower() for s in re.split(r"[,+|/]", req.stems) if s.strip()] or ["drums", "bass", "vocals", "synths", "fx"]
    target, ceiling = PLATFORMS.get(_norm(req.platform), ("-14 LUFS integrated", "-1.0 dBTP"))
    balance = []
    rules = {
        "drums": "Drums stem: peak -8 to -6 dBFS, glue comp 2:1 attack 30 ms release 150 ms, 1-2 dB reduction; keep kick/snare mono",
        "kick": "Kick stem: mono, no stereo widener; check phase with sub before any limiter",
        "bass": "Bass/sub stem: mono below 80-100 Hz, sidechain from kick 3-5 dB, peak -8 to -6 dBFS",
        "sub": "Sub stem: mono, sine-clean, -10 to -8 dBFS peak, no reverb",
        "vocals": "Vocal stem: peak -6 to -3 dBFS, de-ess 5-8 kHz, ride phrases +1.5 dB into choruses",
        "vocal": "Vocal stem: peak -6 to -3 dBFS, de-ess 5-8 kHz, ride phrases +1.5 dB into choruses",
        "synths": "Synth/music stem: cut 250-400 Hz 2 dB if muddy, width above 200 Hz only",
        "music": "Music stem: cut 250-400 Hz 2 dB if muddy, width above 200 Hz only",
        "fx": "FX stem: reverb/delay returns high-passed 250-300 Hz, tucked 3-6 dB under dry signal",
        "guitars": "Guitar stem: high-pass 80-100 Hz, pan doubles L/R, leave center for vocal/kick",
        "piano": "Piano stem: high-pass 60-80 Hz, gentle 300 Hz cut if it masks vocal",
    }
    for s in stems:
        balance.append(rules.get(s, f"{s.title()} stem: gain-stage peak near -10 dBFS, clean mud before adding loudness"))
    warnings = []
    if req.current_lufs > -8:
        warnings.append("Stems already very loud: lower stem gains 2-3 dB before bus limiting or transients will flatten")
    if req.current_lufs < -18:
        warnings.append("Stems quiet: raise balance first, then limiter input in 1 dB steps; do not normalize each stem")
    return StemResponse(stem_balance=balance,
        bus_processing=["Sum stems with master fader at 0, premaster peak near -6 dBFS before mastering chain",
                        "Bus comp 1.5:1-2:1, attack 30 ms, release 150-250 ms, 0.5-1.5 dB reduction",
                        "Stereo: mono below 80-100 Hz; widen only synths/FX above 200 Hz",
                        f"Limiter true-peak ON, ceiling {ceiling}; match {target} without pumping"],
        loudness_target=f"{target}, ceiling {ceiling} ({req.platform})",
        checklist=[f"Genre: {req.genre} | Stems: {', '.join(stems)}",
                   "All stems same start point, same sample rate, WAV 24-bit, normalize OFF",
                   "Null check: stems summed should match premaster balance; no missing FX tails",
                   "Keep instrumental, clean and acapella stem exports beside the master"],
        warnings=warnings or ["No loudness red flags from the number provided; verify with true-peak meter"],
        note="Stem mastering plan with exact values; it does not process or master your audio files.")


# ------------------------------------------------------------- Export Pipeline
def export_pipeline(req: ExportRequest) -> ExportResponse:
    slug = lambda s: re.sub(r"[^A-Za-z0-9]+", "_", s).strip("_")
    base = f"{slug(req.artist)}_-_{slug(req.title)}"
    platforms = [p.strip().lower() for p in req.platforms.split(",") if p.strip()]
    names = [f"{base}_{req.version}_MASTER_24bit_48k.wav",
             f"{base}_{req.version}_INSTRUMENTAL_24bit_48k.wav",
             f"{base}_{req.version}_CLEAN_24bit_48k.wav",
             f"{base}_{req.version}_ACAPELLA_24bit_48k.wav",
             f"{base}_{req.version}_DJ_EXTENDED_24bit_48k.wav",
             f"{base}_{req.version}_PREVIEW_320kbps.mp3"]
    formats = ["Master: WAV 24-bit/48 kHz, true-peak -1.0 dBTP streaming / -0.3 dBTP DJ version",
               "Preview/social: MP3 320 kbps or AAC 256 kbps, never as the only master",
               "Video/social audio: WAV 48 kHz for editors; loudness -14 LUFS YouTube/TikTok-safe",
               "Stems: WAV 24-bit, same start, normalize OFF, folder STEMS_v01"]
    if any("spotify" in p or "apple" in p or "tidal" in p for p in platforms):
        formats.append("Streaming delivery: WAV 24-bit via distributor, -14 LUFS Spotify/Tidal, -16 LUFS Apple Music target")
    if any("dj" in p or "pool" in p or "beatport" in p for p in platforms):
        formats.append("DJ pool/club: extended intro/outro 16-32 bars, WAV or AIFF, key/BPM in filename metadata")
    return ExportResponse(file_names=names, formats=formats,
        metadata=[f"Artist: {req.artist} | Title: {req.title} | Version: {req.version} | Genre: {req.genre}",
                  "Embed: title, artist, album/single, year, genre, ISRC if assigned, explicit flag if needed",
                  "Cover art: 3000x3000 JPG/PNG, sRGB, no URLs/social handles for streaming stores",
                  "Credits file: writers, producers, featured artists, splits, sample clearances"],
        release_checklist=["Listen full exports start-to-finish; check tails, clicks, silence at head/tail",
                           "Upload private/unlisted preview first; verify loudness after platform processing",
                           "Pitch playlists 7+ days before release when distributor allows",
                           "Archive project, stems, masters and artwork in two places with version folder"],
        folder_structure=[f"{base}/01_PROJECT", f"{base}/02_STEMS", f"{base}/03_MASTERS",
                          f"{base}/04_ARTWORK", f"{base}/05_PROMO", f"{base}/06_CREDITS_METADATA"],
        note="Export and release plan with exact names/formats; it does not export from your DAW or upload for you.")


# --------------------------------------------------------------- Cover Director
def cover_director(req: CoverRequest) -> CoverResponse:
    vibe = _norm(req.vibe)
    genre = _norm(req.genre)
    if "acid" in vibe or "dubstep" in genre:
        scene = "a giant glowing lemon sliced open like a speaker cone, ultraviolet light leaking from the bass waves"
        palette = ["Void black #0A0A0F", "Ultraviolet #7C4DFF", "Acid cyan #00D2FF", "Lemon highlight #E8FF47"]
        typeface = "condensed extra-bold sans, tight tracking, slight italic for motion"
    elif "dark" in vibe or "techno" in genre:
        scene = "a lone chrome monolith in fog, one red signal light, brutal warehouse geometry"
        palette = ["Charcoal #111116", "Signal red #FF2A2A", "Concrete gray #8A8A92", "Bone white #F2EFE6"]
        typeface = "industrial grotesk, all caps, wide letter spacing"
    elif "melodic" in vibe or "pop" in genre:
        scene = "the artist silhouette inside a sunrise gradient, soft glass shapes and floating particles"
        palette = ["Deep violet #2B1055", "Coral #FF7A59", "Sky cyan #59D7FF", "Warm white #FFF6E9"]
        typeface = "clean geometric sans, sentence case title, generous breathing room"
    else:
        scene = f"one bold symbolic object that visualizes {req.title}, dramatic rim light, uncluttered background"
        palette = [c.strip() for c in req.colors.split(",") if c.strip()] or ["black", "violet", "cyan"]
        typeface = "bold display sans, readable at thumbnail size"
    return CoverResponse(
        concept=f"{req.artist} — {req.title}: {scene}. One hero object, no collage, instant read for {req.audience}.",
        image_prompt=(f"Album cover art direction, square 1:1, {scene}, {req.genre} energy, {req.vibe} mood, "
                      f"palette {', '.join(palette)}, cinematic contrast, ultra clean composition, "
                      "no text, no letters, no watermark, leave negative space at top for artist name and bottom for title"),
        typography=[f"Artist: {typeface}; top third, largest text after the hero object",
                    "Title: same family, 55-65% of artist size, bottom third",
                    "Thumbnail test: artist + title readable at 80x80 px; if not, remove words or enlarge",
                    "Keep 8% safe margin on every edge; no URLs or social handles for streaming stores"],
        color_palette=palette,
        formats=["Streaming cover: 3000x3000 px, JPG or PNG, sRGB",
                 "Social vertical: 1080x1920 px story/reel cover, hero object centered above title",
                 "Social square/post: 1080x1080 px and 1080x1350 px crops",
                 "Video thumbnail: 1280x720 px, title max 4 words, face/object on one side"],
        checklist=["Export text and no-text versions", "Check grayscale contrast and small-size readability",
                   "Confirm image rights/license and font license before commercial release",
                   "Archive layered source file plus final exports with version names"],
        note="Art direction, image prompt, typography and format plan only; it does not generate the image or clear rights.")


# --------------------------------------------------------------- Lyric Hook
def lyric_hook(req: LyricRequest) -> LyricResponse:
    theme = req.theme.strip().rstrip(".")
    style = _norm(req.style)
    words = [w.strip() for w in req.keywords.split(",") if w.strip()] or ["bass", "light", "night"]
    w1, w2, w3 = (words + words + words)[:3]
    if "rap" in style:
        hook = [f"{theme}, turn the pressure up", f"Whole room jumping when the {w1} hit us",
                f"No small talk, let the {w2} lift us", f"Run it back, run it back, that's the ritual"]
        scheme = "AABB couplets, end rhymes on bars 2 and 4; internal rhyme before each drop"
        tips = ["Record the hook twice: lead centered, shout doubles left/right at -8 dB",
                "Leave the last word before the drop dry and short for impact"]
    elif "dj" in style or "chant" in style or "host" in style:
        hook = [f"Hands up — {theme}!", f"When I say {w1}, you say {w2}!",
                f"One more time, make the whole floor move!", f"Surprise locked, let the bass talk!"]
        scheme = "Call-and-response chant, 4 bars, repeat line 1 as the crowd answer"
        tips = ["Keep each line under 2 seconds at performance tempo", "Never name the surprise artist or track"]
    else:
        hook = [f"{theme}, shining through the night", f"Your heartbeat turns the {w1} into light",
                f"Hold me in the {w2}, don't let go", f"We rise with the {w3}, then we glow"]
        scheme = "ABAB hook: night/light slant rhyme, go/glow perfect rhyme; title in line 1"
        tips = ["Sing line 1 close and intimate, open vowels on lines 3-4",
                "Stack harmony a third above on the title phrase only"]
    bars = "8 bars" if req.bpm >= 130 else "4 bars"
    return LyricResponse(
        hook_lines=hook,
        verse_start=[f"Started with a whisper, now the {w1} is calling",
                     f"Every little heartbeat got the whole room falling",
                     f"Paint it in {req.mood} colors, let the future in",
                     f"This is where the story and the bass begin"],
        structure=[f"Intro tag: 2 bars, title phrase whispered", f"Hook: {bars}, repeat twice",
                   "Verse: 8 bars, story detail, end on a question", f"Pre-drop: 4 bars, shorten lines, raise pitch",
                   "Drop/chorus: hook chant, space for crowd answer", "Outro: title phrase + artist tag"],
        rhyme_scheme=scheme,
        performance_tips=tips + [f"Tempo map: write at {req.bpm:g} BPM; mark breaths every 2 bars",
                                 "Clear samples/interpolations and register splits before release"],
        note="Original short hook and structure plan only; it does not record vocals or guarantee chart performance.")


# --------------------------------------------------------------- Release Planner
def release_planner(req: ReleaseRequest) -> ReleaseResponse:
    days = 14 if req.days <= 21 else 30
    if days == 14:
        timeline = ["Day -14: lock master, cover, credits, ISRC/distributor upload",
                    "Day -10: pitch playlists and DJ pools; send private preview to 10 DJs",
                    "Day -7: teaser 1 hook video + cover reveal; open pre-save",
                    "Day -4: behind-the-scenes production clip; lyric/hook challenge post",
                    "Day -2: countdown story, email/message list, schedule release posts",
                    "Day 0: release live post, pin links, reply to every comment in first 2 hours",
                    "Day +2: performance clip with strongest 15 seconds",
                    "Day +5: DJ support repost, remix/stem teaser, pitch follow-ups",
                    "Day +9: lyric visual or live session", "Day +14: metrics review and next-single decision"]
    else:
        timeline = ["Day -30: lock master, cover, credits, splits, distributor upload",
                    "Day -25: audience warm-up: studio clip, story poll, cover options",
                    "Day -21: playlist/DJ pool pitch; private preview to DJs and creators",
                    "Day -14: pre-save live, teaser 1 hook, press/blog one-sheet sent",
                    "Day -10: production breakdown video and lyric snippet",
                    "Day -7: creator seeding, dance/challenge prompt, countdown series",
                    "Day -3: listening-party announcement, email/message list",
                    "Day 0: release live post, pin links, live Q&A, reply fast for 2 hours",
                    "Day +3: strongest hook clip with captions and comment prompt",
                    "Day +7: DJ support compilation, remix/stem teaser",
                    "Day +14: acoustic/live/visualizer version", "Day +21: fan content repost and playlist follow-up",
                    "Day +30: metrics review, retarget savers, announce next release"]
    return ReleaseResponse(
        timeline=timeline,
        content_plan=["Hook first: 3 short videos using the same 7-15 second title moment",
                      "Proof: studio session, mix/master before-after, cover design process",
                      "Participation: duet/stitch prompt, lyric fill-in, DJ transition challenge",
                      f"Platforms: {req.platforms}; native captions and cover frame for every post"],
        pitch=(f"{req.artist} releases '{req.title}', a {req.genre} single built for {req.goal}. "
               "Private preview, clean/extended versions, cover and credits are ready; "
               "early DJ support and playlist consideration are welcome."),
        checklist=["Master, clean, instrumental and extended versions exported",
                   "Cover 3000x3000, credits/splits, ISRC, explicit flag and lyrics checked",
                   "Pre-save, smart link, artist profiles and pinned posts updated",
                   "Pitch sent before distributor deadline; follow-up dates in calendar"],
        metrics=["Saves per listener and playlist adds, not streams alone",
                 "Completion rate on hook videos and shares per 1,000 views",
                 "DJ plays/downloads, comments naming the title hook, follower conversion"],
        note=f"{days}-day release plan and pitch text only; it does not distribute the song or guarantee playlist placement.")

# --------------------------------------------------------------- Autonomous Assistant
_SPECIALISTS = [
    (("trend", "genre", "city", "set theme"), "POFI Trend Scout", "scan genre, city and vibe; return BPM and energy arc"),
    (("host", "announce", "radio show", "locutor", "surprise"), "POFI Locutor", "write no-spoiler host copy"),
    (("order tracks", "track order", "playlist", "set list"), "POFI Set Producer", "order tracks by BPM, energy and Camelot key"),
    (("jingle", "slogan", "chant"), "POFI Jingle Hook", "create sonic identity, hook and chant"),
    (("crowd", "dancefloor", "audience energy"), "POFI Crowd Reader", "read crowd energy and choose the next DJ move"),
    (("promo", "caption", "hashtag", "social"), "POFI Promo Writer", "write promo copy and social captions"),
    (("mix", "muddy", "kick", "bass clash"), "POFI Mix Doctor", "diagnose mix problems with exact starting values"),
    (("vocal", "singer", "rapper", "microphone"), "POFI Vocal Chain", "build the vocal recording and processing chain"),
    (("master", "lufs", "loudness"), "POFI Mastering Coach", "set loudness target and mastering checklist"),
    (("daw", "ableton", "fl studio", "logic"), "POFI DAW Automator", "plan DAW template, routing and automation"),
    (("stem",), "POFI Stem Master", "balance stems and prepare stem-master checklist"),
    (("export", "metadata", "file name"), "POFI Export Pipeline", "prepare formats, names, metadata and folders"),
    (("cover", "artwork", "poster"), "POFI Cover Director", "direct cover concept, prompt and typography"),
    (("lyric", "hook", "verse"), "POFI Lyric Hook", "write original hook and song structure"),
    (("release", "launch", "playlist pitch"), "POFI Release Planner", "build release timeline, content and pitch"),
]
_SENSITIVE = ("delete", "erase", "format", "pay", "buy", "purchase", "spend", "password", "secret", "unlock", "publish", "send email", "transfer")

def _delegations(text: str) -> list[str]:
    low = _norm(text)
    found = [f"{name}: {job}" for keys, name, job in _SPECIALISTS if any(k in low for k in keys)]
    return found or ["POFI Task Agent: break the goal into owned, verifiable tasks",
                     "POFI Voice Assistant: turn the next safe step into a spoken command"]

def autonomous_assistant(req: AssistantRequest) -> AssistantResponse:
    delegation = _delegations(req.goal + " " + req.context)
    sensitive = any(w in _norm(req.goal + " " + req.constraints) for w in _SENSITIVE)
    plan = ["1. Lock the objective, deadline, constraints and definition of done",
            "2. Recall context and list assets already available",
            "3. Delegate specialist work agent-to-agent; run independent tasks in parallel (max 4)",
            "4. Verify every result against the checklist before announcing or publishing",
            "5. Report what is done, what is blocked and the single next action"]
    if sensitive:
        plan.insert(3, "3b. Stop for explicit human confirmation before any sensitive, destructive or spending step")
    return AssistantResponse(
        objective=f"{req.goal.strip()} — deadline: {req.deadline}",
        plan=plan, delegation=delegation,
        memory_context=[f"Context to remember: {req.context}", f"Constraints: {req.constraints}",
                        "House rule: never reveal the surprise artist or track",
                        "Keep a checkpoint after each verified step so work can resume"],
        checklist=["Objective and deadline confirmed", "Specialists assigned with one owner per task",
                   "Sensitive steps confirmed by the human", "Outputs verified, not assumed",
                   "Final report: done / blocked / next action"],
        next_action=f"Start with {delegation[0].split(':')[0]} and verify its output before continuing.",
        note="Autonomous-assistant brain: it plans, delegates by protocol and verifies. It does not control real devices, accounts or payments without a connected integration and human confirmation.")

# --------------------------------------------------------------- Task Agent
def task_agent(req: TaskRequest) -> TaskResponse:
    parts = [p.strip(" .") for p in re.split(r",|;|\band then\b|\bthen\b|\band\b", req.command) if len(p.strip()) > 3]
    if not parts:
        parts = [req.command.strip()]
    tasks, owners, verification = [], [], []
    for i, part in enumerate(parts[:12], 1):
        owner = _delegations(part)[0].split(":")[0]
        tasks.append(f"T{i}. {part[0].upper() + part[1:]}")
        owners.append(f"T{i} -> {owner} ({req.team})")
        verification.append(f"T{i}: evidence required — output, file, link, screenshot or test result; no evidence, not done")
    priorities = [f"P0: {tasks[0]}", "P1: tasks that unblock other specialists",
                  "P2: polish, promo and optional improvements",
                  f"Deadline guard: re-plan if any P0 task slips past {req.deadline}"]
    risks = ["Ambiguous command: confirm objective before delegating",
             "Sensitive or destructive step: explicit human confirmation required",
             "Specialist offline: reassign, never silently drop the task",
             "Unverified claim: mark blocked until evidence exists"]
    return TaskResponse(tasks=tasks, priorities=priorities, owners=owners,
                        verification=verification, risks=risks,
                        note="Task planning and verification protocol only; execution happens through connected agents/tools and human confirmation for sensitive steps.")

# --------------------------------------------------------------- Voice Assistant
def voice_assistant(req: VoiceRequest) -> VoiceResponse:
    cmd = _norm(req.command); ctx = _norm(req.context)
    sensitive = any(w in cmd for w in _SENSITIVE)
    if any(w in cmd for w in ("radio", "show", "announce", "surprise", "host")):
        intent, action = "radio_show_control", "Delegate to POFI Locutor + POFI Crowd Reader: announce with no spoiler and read crowd energy"
        reply = "On it. The surprise stays locked until it drops."
    elif any(w in cmd for w in ("mix", "vocal", "master", "record", "studio", "daw", "ableton", "logic", "fl studio")):
        intent, action = "studio_assistant", "Delegate to POFI Mix Doctor / Vocal Chain / Mastering Coach / DAW Automator with exact starting values"
        reply = "Studio mode. I will prepare the chain and checklist."
    elif any(w in cmd for w in ("light", "lights", "temperature", "door", "lock", "home", "room")):
        intent, action = "home_control_request", "Prepare the home action and require a connected home integration before executing"
        reply = "I can prepare that, but I need a connected home integration to execute it."
    elif any(w in cmd for w in ("remind", "schedule", "task", "plan", "organize")):
        intent, action = "task_planning", "Delegate to POFI Task Agent: priorities, owners and verification"
        reply = "Planned. I will track it until it is verified done."
    else:
        intent, action = "general_assistant", "Delegate to POFI Autonomous Assistant: plan, assign specialists and verify"
        reply = "On it. I will plan it, delegate it and verify the result."
    confirmation = sensitive and not req.confirmed
    if confirmation:
        action = "STOP: sensitive action detected. Ask for explicit confirmation before delegating or executing: " + action
        reply = "That is a sensitive action. Confirm explicitly and I will continue."
    return VoiceResponse(intent=intent, action=action,
        safety=("Sensitive: explicit confirmation required" if sensitive else "Safe: no destructive, spending or secret step detected")
               + f"; context={ctx or 'general'}",
        confirmation_required=confirmation, spoken_reply=reply,
        note="Voice-command brain for radio, studio and home: it detects intent and delegates by protocol. It does not control real devices without a connected integration.")

# --------------------------------------------------------------- Loop Library (free)
def loop_library(req: LoopRequest) -> LoopResponse:
    genre = _norm(req.genre) or "electronic"; bpm = round(req.bpm)
    swing = "0-8% swing" if bpm >= 130 else "12-18% swing"
    recipes = [
        f"Drums {req.bars} bars: kick on 1 and the 'and' before 3, snare/clap on 2 and 4, closed hats 16ths at {swing}, open hat offbeat, ghost snare at -18 dB",
        f"Bass {req.bars} bars in {req.key}: root notes locked to kick, octave jump on bar {max(1, req.bars-1)}, filter cutoff 300 Hz -> 2.5 kHz, sidechain release {round(60000/bpm/4)} ms",
        f"Synth {req.bars} bars in {req.key}: two-note motif, answer phrase in the last bar, detune +7 cents, delay dotted 1/8 at {round(60000/bpm*0.75)} ms, feedback 28%",
        f"FX {req.bars} bars: reverse cymbal into bar 1, noise riser last 2 bars, impact on the drop, silence for 1 beat before the drop",
        f"Percussion top loop: shaker 16ths high-passed at 6 kHz, tambourine on offbeats, volume -16 dB under the kick",
    ]
    return LoopResponse(recipes=recipes,
        usage=[f"Set project to {bpm} BPM and {req.key}; record or program each recipe as your own original loop",
               "Print dry and wet versions; keep one empty bar version for transitions",
               "Chop bar 4 differently for intro, drop and outro so the loop never feels static",
               "Layer only one sub-bass loop at a time; check mono compatibility below 120 Hz"],
        naming=[f"{genre}_{bpm}bpm_{req.key.replace(' ', '').replace('/', '-')}_drums_{req.bars}bar.wav",
                f"{genre}_{bpm}bpm_bass_{req.bars}bar.wav", f"{genre}_{bpm}bpm_synth_{req.bars}bar.wav"],
        licensing=["These are original recipes you perform/program yourself: no copyrighted audio is delivered",
                   "If you sample anyone else, clear the sample or replace it before release",
                   "Keep project files and MIDI so you can prove how the loop was made"],
        note="Free gift: loop recipes and usage plan only. It does not deliver audio files or copyrighted loops.")

# --------------------------------------------------------------- Preset Pack (free)
def preset_pack(req: PresetRequest) -> PresetResponse:
    daw = {"ableton": "Ableton Live", "fl studio": "FL Studio", "fl": "FL Studio", "logic": "Logic Pro", "logic pro": "Logic Pro"}.get(_norm(req.daw), req.daw.title())
    presets = [
        "Acid Bass preset: saw oscillator, filter cutoff 450 Hz, resonance 65%, env amount 55%, decay 220 ms, drive 18%, mono below 120 Hz",
        "Reese Bass preset: two saws detuned +/-18 cents, low-pass 900 Hz, chorus rate 0.4 Hz depth 12%, sidechain release 110 ms at 140 BPM",
        "Lead preset: square + saw, unison 5 voices detune 14 cents, delay dotted 1/8 feedback 30%, reverb decay 1.8 s pre-delay 25 ms",
        "Vocal preset: high-pass 80 Hz, de-esser 6.5 kHz -4 dB, comp 3:1 attack 8 ms release 90 ms, presence +2 dB at 4 kHz, delay throw 1/4",
        "Mix bus preset: glue comp 2:1 attack 30 ms release auto 1-2 dB reduction, saturation 8%, limiter ceiling -1 dBTP for streaming",
        "DJ FX preset: filter sweep 200 Hz -> 12 kHz over 4 bars, echo freeze 1/8, noise riser -18 dB, impact at drop",
    ]
    return PresetResponse(presets=presets,
        routing=[f"In {daw}: save each preset in a user folder named POFI Free Presets / {req.genre}",
                 "Route bass and kick to a LOW bus, vocals to VOX bus, FX returns to FX bus",
                 "Put sidechain after EQ on bass; put limiter last on master only"],
        tweaks=["Tune filter cutoff to the key: lower key, lower cutoff; higher key, open the filter",
                "If it sounds harsh, cut 3-5 kHz by 2 dB before adding more reverb",
                "Save a dry version of every preset so you can re-mix later"],
        note="Free gift: preset recipes and exact starting values only. It does not download preset files.")

# --------------------------------------------------------------- Plugin Rack (free)
def plugin_rack(req: PluginRequest) -> PluginResponse:
    budget = _norm(req.budget)
    paid = budget not in ("free", "0", "no budget", "gratis")
    recommendations = [
        "EQ: stock DAW EQ first; upgrade only when you need dynamic EQ or linear phase",
        "Compressor: stock compressor + one character comp for vocals and bus glue",
        "Limiter/metering: true-peak limiter and LUFS meter are the highest-value mastering tools",
        "Reverb/delay: one plate, one hall, one dotted delay; learn three spaces deeply",
        "Saturation: gentle tape/console saturation on buses, 5-12% mix",
        "Synth: one wavetable synth you know deeply beats ten synths you barely open",
    ]
    if paid:
        recommendations.append(f"With budget '{req.budget}': buy in this order only after free tools are mastered")
    return PluginResponse(recommendations=recommendations,
        free_alternatives=["Free EQ/comp/limiter: your DAW stock plugins are enough to release music",
                           "Free synth: Vital or Surge XT class wavetable synth",
                           "Free saturation/reverb/delay: stock devices plus free community plugins from trusted sources only",
                           "Free metering: DAW loudness meter or a free LUFS meter; verify true peak before export"],
        accessories=["Closed-back headphones for tracking, open-back or monitors for mixing if the room allows",
                     "Audio interface with clean preamp and direct monitoring; MIDI keyboard 25-49 keys",
                     "Pop filter, shock mount, balanced cables, backup drive and labeled cable kit",
                     "DJ controller or mixer with recording output for live sets and radio"],
        buying_order=["1. Headphones/monitors you trust", "2. Interface + microphone chain",
                      "3. LUFS/true-peak metering and limiter", "4. One synth + one vocal chain",
                      "5. Only then: color plugins, sample packs and expansions"],
        note="Free gift: plugin and accessory recommendations with free alternatives. It does not download plugins or files; buy only from official sources.")

# --------------------------------------------------------------- Architecture Planner (free)
def architecture_planner(req: ArchitectureRequest) -> ArchitectureResponse:
    area = req.width_m * req.depth_m
    density = req.capacity / area if area else 0
    dance = round(area * 0.55); stage = round(area * 0.15)
    return ArchitectureResponse(
        concept=f"{req.style} {req.space}: {req.purpose}. One clear focal stage, one dance floor, quiet edges for bar/chill, service spine hidden behind the stage.",
        layout=[f"Stage/DJ zone: {stage} m2 at the short end, centered, raised 0.6-1.0 m, backstage behind it",
                f"Dance floor: {dance} m2 in front of stage, no columns inside the main sight cone",
                "Bar and chill: along both long walls, outside the dance-floor flow",
                "Entry, coat check and toilets: near entry, never crossing the dance floor",
                "FOH/sound desk: center-rear of dance floor with clear sight to stage",
                "Emergency exits: at least two opposite sides, marked and never blocked"],
        measurements=[f"Footprint: {req.width_m:g} x {req.depth_m:g} m = {area:g} m2",
                      f"Capacity target: {req.capacity} people = {density:.2f} people/m2 overall",
                      "Comfort guide: dance floor 0.7-1.0 m2/person; above 1.5 people/m2 feels packed",
                      "Ceiling: 4 m minimum for lighting truss and haze; 5-6 m preferred",
                      "Corridors: 1.8 m minimum main flow, 1.2 m secondary, doors 0.9 m clear"],
        flow=["Arrival: entry -> wristband -> coat check -> bar edge -> dance floor",
              "Peak: bar queues stay on walls; runners use the service spine, not the floor",
              "Exit: two directions, lit signs, no merchandise or cables in exit paths"],
        safety=["Verify local occupancy, fire exits, alarms and permits with the venue and authority",
                "No open flame; haze only if detectors/venue allow it",
                "Cable ramps everywhere the public walks; distro and breakers labeled",
                "This is a planning concept, not a stamped architectural or structural design"],
        note="Free gift: architecture concept, layout, measurements and flow plan only. It does not replace a licensed architect, engineer, venue approval or permits.")

# --------------------------------------------------------------- Stage Montage (free)
def stage_montage(req: StageRequest) -> StageResponse:
    return StageResponse(
        rig=[f"Stage deck: {req.stage_width_m:g} m wide, 4-6 m deep, 0.6-1.0 m high, stairs both sides with handrail",
             "DJ table center, CDJs/controller at 1.0-1.1 m height, backup laptop and USBs ready",
             "Lighting truss: front wash + back beams + lasers above crowd head height, safety cables on every fixture",
             "LED wall or projection behind DJ, content 16:9, brightness checked against haze",
             "Backline power: separate audio and lighting circuits, labeled distro, spare cables"],
        lighting=["Wash: ultraviolet/cyan base for POFI identity, warm amber accents for faces",
                  "Beams/lasers: slow sweeps in breaks, fast hits only on drops, never into eyes at close range",
                  "Strobe: short bursts only, warning at entry for photosensitive guests",
                  "House lights: emergency override reachable by stage manager in one action"],
        sound=[f"PA sized for {req.capacity} people in a {req.venue}: mains flown or stacked with delay fills if depth > 25 m",
               "Subs centered or cardioid, crossover and limiter set before doors",
               "DJ monitor: one wedge or booth monitor per side, independent volume",
               "Soundcheck: pink noise, walk the floor, fix dead spots before doors; respect local dB limit"],
        schedule=["T-8h: rig, truss, power, PA hang/stack", "T-5h: lighting focus, LED content, lasers",
                  "T-3h: soundcheck, DJ changeover test, backup playback test",
                  "T-1h: safety walk, exits, cable ramps, signs, radios",
                  "Show: stage manager calls cues; one person owns stop-show authority",
                  "Load-out: house lights up, crowd out first, then de-rig"],
        safety_checklist=["Truss/rigging inspected by qualified rigger; no DIY flown loads",
                          "Fire exits clear, extinguishers visible, occupancy counted",
                          "Lasers/strobe/haze comply with venue and local rules",
                          "Cables ramped, distro labeled, liquids away from power",
                          "Medical/security/comms plan agreed before doors"],
        note="Free gift: stage montage plan, rig/lighting/sound lists and safety checklist only. Rigging, electrical and laser work must be done by qualified professionals.")

# --------------------------------------------------------------- 3D Blueprint (free)
def blueprint_3d(req: BlueprintRequest) -> BlueprintResponse:
    return BlueprintResponse(
        views=["Top plan: footprint, doors, stage, dance floor, bar, exits with dimensions",
               "Front elevation: stage, DJ booth, LED wall, truss height, speaker stacks",
               "Side section: ceiling height, sight lines, speaker aim, lighting angles",
               "Isometric 3/4 view: hero shot for pitch and social media",
               "Walkthrough camera: entry -> dance floor -> booth -> backstage"],
        dimensions=[f"Overall: {req.width_m:g} m wide x {req.depth_m:g} m deep x {req.height_m:g} m high",
                    "DJ booth: 2.4 m wide x 0.8 m deep x 1.1 m high worktop",
                    "LED wall: 6 x 3 m at 3.5 m bottom edge if ceiling allows",
                    "Human scale figures: 1.75 m; door 0.9 x 2.1 m; stairs 0.18 m risers"],
        materials=["Matte black stage decks and booth front with ultraviolet edge light strips",
                   "Brushed metal truss, black speaker stacks, cyan accent panels",
                   "Concrete floor with marked dance-floor zone; haze for beam visibility",
                   "LED wall emissive content: POFI purple/cyan, no pure white full-screen flashes"],
        modeling_steps=[f"In {req.tool}: set units to meters, block out footprint and ceiling first",
                        "Model stage, booth, stacks, truss and LED wall as separate named objects",
                        "Add scale figures, doors and exits before details",
                        "Assign materials, then lighting: ambient low, booth key light, beam cones",
                        "Render top/front/side/isometric stills, then a 10-second walkthrough"],
        model_prompt=f"3D architectural visualization of {req.project}, {req.style}, {req.width_m:g}x{req.depth_m:g}x{req.height_m:g} meters, DJ booth center stage, LED wall, lighting truss, speaker stacks, warehouse rave, ultraviolet and cyan light, haze, scale people silhouettes, clean blueprint labels, isometric view, no text artifacts",
        export_checklist=["Export FBX/GLB with applied scale and named objects",
                          "Textures packed or in /textures folder, power-of-two sizes",
                          "Separate collision meshes for Unity/Unreal; LODs for crowd-facing props",
                          "PDF plan set: top, front, side, isometric with dimension labels"],
        note="Free gift: 3D blueprint plan, views, materials, modeling steps and prompt only. It does not render, model or export files for you.")

# --------------------------------------------------------------- Unity Builder (free)
def unity_builder(req: UnityRequest) -> UnityResponse:
    return UnityResponse(
        scene_plan=[f"Scene: {req.project} ({req.style}) — entry, dance floor, DJ booth, stage, chill zone",
                    "Prefabs: Booth, SpeakerStack, TrussLight, LaserBeam, CrowdAgent, LEDWall, Bar",
                    "Lighting: baked ambient + real-time spot/beam lights with light cookies",
                    "Audio: AudioSource at booth, spatial blend, mixer groups Music/Voice/FX/UI",
                    "Timeline: intro, build, drop, breakdown cues synced to BPM"],
        scripts=["BpmClock.cs: beat events from BPM, drives lights, crowd bounce and LED pulses",
                 "CrowdAgent.cs: simple steering + bounce on beat, LOD by distance",
                 "LaserRig.cs: rotate/sweep beams, color palette, strobe safety limiter",
                 "DjBoothInteract.cs: grab faders/buttons in XR, haptics on beat drop",
                 "ShowDirector.cs: cue list, scene states, emergency house-light override"],
        xr_setup=[f"Platform target: {req.platform}; use OpenXR + XR Interaction Toolkit",
                  "Quest: single-pass instanced rendering, foveated rendering, 72/90 Hz target",
                  "Comfort: teleport + snap turn options, vignette on smooth move, seated mode",
                  "Meta glasses/AR companion: lightweight overlay scene, voice-first, no heavy shaders"],
        optimization=["Keep draw calls low: GPU instancing for crowd and lights, texture atlases",
                      "Bake static lighting; limit real-time shadow-casting lights to 1-2",
                      "LOD groups on booth/stacks; occlusion culling for backstage/bar zones",
                      "Profile with Unity Profiler on device, not only in editor"],
        build_checklist=["Android/Quest build: IL2CPP, ARM64, Vulkan, correct package id and icons",
                         "PC build: resolution/quality presets, controller + keyboard fallback",
                         "Test on real headset: frame rate, comfort, audio sync, recentering",
                         "Store assets: screenshots, trailer, privacy policy, age rating"],
        note="Free gift: Unity scene/script/XR/optimization plan with example architecture only. It does not build, compile or deploy a Unity project or headset app.")

# --------------------------------------------------------------- Meta Glasses AR (free)
def glasses_ar(req: GlassesRequest) -> GlassesResponse:
    return GlassesResponse(
        concept=f"{req.experience} on {req.device}: a voice-first AR radio layer for {req.context}. The glasses listen, show tiny glanceable cards, and never block the real party.",
        ux_flow=["Wake: voice command or tap starts CYCLONE FM mode",
                 "Glance card: now playing vibe, BPM and energy — never the surprise artist/track",
                 "Crowd cue: haptic/audio nudge before the drop, host voice in ear",
                 "Capture: hands-free photo/video of the booth, auto-caption for social",
                 "Exit: one tap stops overlay and recording indicators stay honest"],
        gestures=["Voice: 'POFI, start the show', 'POFI, crowd energy?', 'POFI, capture this'",
                  "Tap: confirm / next card; long-press: stop overlay",
                  "Head nod/shake: yes/no only when a question is on screen",
                  "Phone fallback: full controls, text input and accessibility settings"],
        prototype_steps=["Prototype 1: phone AR overlay with BPM/energy card and voice commands",
                         "Prototype 2: glasses audio-only host + capture, test battery and latency",
                         "Prototype 3: glanceable display cards, brightness and readability in dark venue",
                         "Field test: 10 users, measure comfort, privacy understanding and drop-cue timing"],
        privacy_safety=["Recording light always visible; announce recording in venue signage",
                        "No face recognition, no identifying strangers, no secret recording",
                        "Location and audio processed with consent; easy delete of captures",
                        "Never overlay while driving; keep field of view clear and text minimal"],
        note="Free gift: Meta glasses / AR experience concept, UX, gestures and prototype plan only. It does not deploy to glasses, access cameras or bypass platform rules.")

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

# --------------------------------------------------------------- Supplements (3 credits, half price)
SUPPLEMENTS = {
 "unity": ("POFI Unity Supplement", ["BpmClock: beat = 60/BPM, pulse scale 1.0->1.08 on kick, laser hue rotate 0.02/beat", "CrowdAgent: 300 instanced avatars, bounce amplitude by energy 0-1, LOD at 15 m", "URP preset: bloom threshold 0.9 intensity 0.6, fog density 0.015, MSAA 4x PC / 2x Quest"], ["Scene: Booth / Crowd / Lasers / LEDWall prefabs, one directional + baked emissive", "Timeline: intro 8 bars, build 16, drop markers every 4 bars synced to audio clock", "Input: keyboard 1-8 scenes, MIDI CC1 energy, OSC /pofi/energy from show control"], ["AudioSource.time drives beat phase; never use frame count for sync", "Addressables for skins/venues; quality tiers auto by FPS <45", "Build: IL2CPP, ASTC textures Quest, target 72 fps, profiler markers on"], ["Test on target device, not only editor", "No strobe above 3 flashes/sec without warning", "Backup project + version control before package imports"]),
 "blender": ("POFI Blender Supplement", ["Cycles: 128 samples preview / 512 final, denoiser OpenImageDenoise, clamp indirect 10", "Eevee: bloom 0.6, volumetric steps 64, shadow cube 1024 for fast stage previews", "Material: ultraviolet #7C4DFF, magenta #B026FF, cyan #00D2FF, roughness 0.35 metal 0.1"], ["Blockout in meters, camera 35 mm, rule-of-thirds booth center", "Geometry Nodes: truss repeat, LED panel grid, crowd instances with random scale 0.95-1.05", "Compositor: glare fog glow threshold 0.8, lens distortion 0.01, color management AgX"], ["Python script plan: batch rename, origin to geometry, export GLB/FBX per collection", "Render queue: stills 3000x3000 cover, turntable 240 frames, transparent PNG layers", "Asset library: booth, truss, lasers, speakers as linked collections"], ["Apply scale before export", "Pack textures or use relative paths", "Check normals and UVs before Unity import"]),
 "fl_studio": ("POFI FL Studio Supplement", ["Mixer template: Kick, Bass, Drums, Synths, Vocal, FX, PreMaster; Fruity Limiter ceiling -1.0 dB", "Sidechain: Fruity Peak Controller on kick -> bass volume, base 80% amount 35%, release by BPM", "Piano roll: ghost notes on, scale highlighting F minor, strum 0.02 for chords"], ["Playlist: Intro/Build/Drop/Break/Drop2/Outro markers, Edison record stems grouped", "Automation clips: filter cutoff 200 Hz->8 kHz build, reverb wet 12%->28% break", "Gross Beat / HalfTime on FX bus only, printed to audio before mix"], ["PDC on, buffer 512 mix / 128 record, smart disable plugins", "Consolidate CPU-heavy synths, freeze as WAV 32-bit float", "Export: master WAV 24-bit, MP3 320, stems zipped with BPM/key in filename"], ["Check mono compatibility", "No clipping on mixer inserts", "Save version v01/v02, never overwrite master"]),
 "logic_pro": ("POFI Logic Pro Supplement", ["Template: Drums stack, Bass, Music, Vocal stack, FX sends A reverb B delay", "Vocal: gain -12 dBFS peaks, de-esser 6 kHz, EQ HPF 80 Hz, comp 3:1 attack 10 ms release 120 ms", "Master: loudness meter target -14 LUFS streaming, true peak -1.0 dBTP"], ["Flex Pitch/Time for vocal alignment, Smart Tempo for live stems", "Track stacks + summing for stems, VCA for crowd/FX rides", "Automation: latch vocal rides +-2 dB, filter sweep on build bus"], ["Low latency mode while recording, buffer 64/128; mix at 512/1024", "Freeze tracks, bounce in place synths before mastering", "Export: WAV 24-bit 48 kHz, AAC, instrumental, clean, acapella"], ["Check phase on layered kicks", "Name regions with BPM/key", "Project alternatives before major edits"]),
 "audition": ("POFI Audition Supplement", ["Voice cleanup: DeNoise reduce 6-10 dB, DeReverb 20-35%, EQ HPF 70 Hz presence +2 dB 4 kHz", "Dynamics: single-band comp threshold -18 dB ratio 3:1 attack 8 ms release 150 ms", "Loudness: match -16 LUFS podcast / -14 LUFS video, true peak -1.5 dBTP"], ["Multitrack radio: Host, Music bed -18 dB under voice, SFX, Jingles, Master", "Essential Sound: Dialogue clarity 4, dynamics 5, EQ podcast voice preset as start", "Markers every segment, export range per clip with naming"], ["Batch process: normalize, fade 10 ms, silence trim -45 dB, convert 48 kHz WAV", "Auto-ducking music under host sidechain, release 300 ms", "Spectral edit whistles/clicks before dynamics"], ["Listen on phone speaker", "No clipped true peaks", "Keep raw recording untouched, edit copies"]),
 "rekordbox": ("POFI Rekordbox Supplement", ["Grid: analyze dynamic for live recordings, normal for electronic; verify downbeat at drop", "Hot cues: A intro, B build, C drop, D break, E outro; memory cues for mix points", "Key: Camelot +1/-1 or relative major/minor, energy tag 1-10 in comments"], ["Crates: Open / Peak / Close / Emergency, intelligent playlist BPM +-6 and key compatible", "Export USB: FAT32/exFAT per player, Device Library Plus if needed, test on CDJ/XDJ", "Performance: quantize 1 beat, slip mode, beat FX echo 1/2, release FX vinyl brake"], ["My Tag: acid, vocal, tool, acapella; rating for proven floor tracks", "History to playlist after gig, backup collection XML + database", "Sync manager only after backup, never format USB without copy"], ["Test USB on second player", "Check grids on top 20 tracks", "Carry backup USB and headphones"]),
 "virtual_dj": ("POFI Virtual DJ Supplement", ["Stems 2.0: vocal/instrumental pads, isolate kick/bass for transitions", "FX: echo out 1/2 beat, filter sweep, gate for build, sampler jingles on pads", "Video: logo overlay, camera source, shader visuals audio-reactive, crossfader video link"], ["Mapping: pads hot cue/stems/FX, jog sensitivity, brake time 0.5 s", "Automix only for dinner/opening, manual peak set, history recording on", "Broadcast: OBS virtual camera/audio, limiter -1 dB, backup playlist loaded"], ["Script verbs plan: deck play sync, stem vocal mute, video effect select", "Database backup, analyze BPM/key, fix grids before show", "Latency: ASIO/CoreAudio buffer 128-256, exclusive mode on"], ["Test controller mapping at home", "Backup laptop playlist offline", "Check video output resolution/refresh"]),
 "live_lights_video": ("POFI Live Lights Video Supplement", ["DMX map: Universe 1 movers, 2 wash/strobes, 3 LED bars; address plan no overlap", "Resolume: 3 layers logo/visuals/FX, BPM sync tap, FFT audio input, slice LED wall", "OBS: scenes Host / Booth / Crowd / Logo, NDI or capture, audio delay matched to video"], ["Show cues: intro cyan slow, build magenta chase, drop white hit + lasers, break ultraviolet wash", "Timecode/Ableton Link/MIDI clock from DJ software, grandMA/Chamsys/QLC+ cue list", "Safety: haze level, laser zones above heads, strobe warning, emergency blackout button"], ["OSC/MIDI mapping: energy fader, scene triggers 1-8, blackout always mapped", "Record multicam ISO + program, backup visuals local SSD, UPS for control laptop", "Rehearse cue sheet with DJ markers, never reveal surprise track in visuals/text"], ["Test DMX termination and cable runs", "Check flicker on camera shutter", "Backup show file and spare cables"]),
}
def _supplement(key, req):
    name, presets, workflow, automation, checklist = SUPPLEMENTS[key]
    beat_ms = round(60000 / max(req.bpm,1))
    return SupplementResponse(
        summary=f"{name} — half price, 3 credits. Goal: {req.goal}. Genre {req.genre} at {req.bpm} BPM (one beat = {beat_ms} ms), level {req.level}" + (f", platform {req.platform}." if req.platform else "."),
        presets=presets, workflow=workflow, automation=automation, checklist=checklist,
        note=f"Half-price supplement: presets, workflow and automation plan for {name.replace('POFI ','').replace(' Supplement','')} only. It does not install binary plugins, control software/devices in real time, or replace licensed tools; apply the values in your own licensed setup.")
def unity_supplement(req): return _supplement("unity", req)
def blender_supplement(req): return _supplement("blender", req)
def fl_studio_supplement(req): return _supplement("fl_studio", req)
def logic_pro_supplement(req): return _supplement("logic_pro", req)
def audition_supplement(req): return _supplement("audition", req)
def rekordbox_supplement(req): return _supplement("rekordbox", req)
def virtual_dj_supplement(req): return _supplement("virtual_dj", req)
def live_lights_video_supplement(req): return _supplement("live_lights_video", req)

# --------------------------------------------------------------- UI/UX line
UI_AGENTS = {
 "ui_designer": ("POFI UI Designer", "FREE", ["12-column grid desktop, 4-column mobile, 8 pt spacing scale, safe margins 24/32/48 px", "Hierarchy: one hero action per screen, title 32/40, section 20/28, body 16/24, caption 13/18", "Home tiles keep exact positions; selected tile only gets glow/scale, never move original icons", "Dark canvas #0A0A0F, panels #14141F, ultraviolet #7C4DFF, magenta #B026FF, cyan #00D2FF"], ["App shell: top bar, side rail desktop, bottom nav mobile, focus ring cyan 3 px", "Cards: cover, title, status chip, primary action; radius 16, padding 16/20", "Buttons: primary ultraviolet, secondary outline, danger red only for destructive confirm", "Sliders/knobs for BPM, energy, volume with numeric readout and keyboard arrows"], ["Visual prompt: dark DJ radio app UI, ultraviolet and cyan neon, big readable tiles, booth hero, clean hierarchy, no tiny text, 16:9 and 9:16 variants", "Wireframe order: goal -> home -> show -> studio -> library -> settings", "Prototype states: empty, loading skeleton, playing, error with retry, offline local mode"]),
 "ux_flow": ("POFI UX Flow", "3 credits (half price)", ["Flow map: Onboard -> Home -> Start Show -> Live -> Recap, max 3 taps to live", "Screens: Home, Radio, Studio, Library, Assistant, Settings; one job per screen", "States: empty, loading, success, error, offline, permission denied with plain-language recovery", "Accessibility: WCAG AA contrast, 48 px touch targets, focus order, screen-reader labels, reduced motion"], ["Navigation: bottom nav mobile, rail desktop, D-pad TV with visible focus and Back always exits one level", "Forms: one question per step, inline validation, autosave draft, confirm before destructive/pay actions", "Feedback: toast + status chip + sound/haptic optional; never rely on color alone", "Error copy: what happened, what is safe, one retry button"], ["Test script: 5 users start show, change energy, find master export, recover from offline", "Metrics: time to live, task success, errors per flow, abandonment screen", "Handoff: flow diagram, screen list, state matrix, accessibility checklist"]),
 "design_system": ("POFI Design System", "3 credits (half price)", ["Tokens: color.bg #0A0A0F, surface #14141F, primary #7C4DFF, accent #B026FF, cyan #00D2FF, text #F5F5FA, muted #A7A7B8", "Type scale: display 40/44, title 32/40, heading 20/28, body 16/24, caption 13/18; weights 400/600/800", "Spacing 4/8/12/16/24/32/48, radius 8/16/24, shadow only for floating panels, border 1 px #26263A", "Motion: 160 ms hover, 240 ms screen, spring tile select; respect prefers-reduced-motion"], ["Components: Button, Tile, Card, Chip, Slider, Knob, Toggle, Modal, Toast, PlayerBar, FocusRing", "Variants: default/hover/focus/active/disabled/loading/error for every interactive component", "Icons: 24 px grid, 2 px stroke, filled only for active nav; never redraw protected original icons", "Themes: dark default, high-contrast, TV overscan-safe with larger type"], ["CSS variables: --pofi-bg, --pofi-primary, --pofi-accent, --pofi-cyan, --pofi-radius, --pofi-space", "Figma variables mirror code tokens; name tokens by role, not by raw color", "QA: contrast check, token lint, component story for each state"]),
 "mobile_ui": ("POFI Mobile UI", "FREE", ["Responsive: phone 360-430 px single column, tablet 768 two columns, desktop 1280 rail + grid, TV 1920 overscan safe", "Thumb zone: primary actions bottom, destructive actions away from edges, 48-56 px targets", "TV/remote: D-pad focus visible, rows remember position, Back hierarchy, voice search fallback", "Keyboard: Tab order logical, arrows move tiles, Enter opens, Esc closes, shortcuts listed in help"], ["Player: mini-player persists, full player swipe up, lock-screen controls, offline badge", "Lists: virtualized, skeleton rows, pull-to-refresh only where safe, empty state with one action", "Input: voice first for radio, text fallback, large numeric keypad for BPM/LUFS", "Safe areas: notch, gesture bar, TV overscan 5 percent, no cut tiles at edges"], ["Breakpoints: 0/600/900/1280/1920; test 360x800, 768x1024, 1280x720, 1920x1080", "Performance: first screen under 2 s on mid phone, images lazy, animations transform/opacity only", "Offline: cached home/library, queued actions, clear sync status when back online"]),
}
def _ui(key, req):
    name, price, layout, components, flow = UI_AGENTS[key]
    return UiResponse(
        summary=f"{name} — {price}. Product: {req.product}. Platform: {req.platform}. Goal: {req.goal}. Style: {req.style}. Audience: {req.audience}.",
        layout=layout, components=components, flow=flow,
        tokens=["color.bg #0A0A0F; surface #14141F; primary #7C4DFF; accent #B026FF; cyan #00D2FF; text #F5F5FA", "spacing 8 pt scale; radius 16; focus ring cyan 3 px; touch target minimum 48 px", "type: title 32/40, heading 20/28, body 16/24, caption 13/18"],
        code_example=["<section class=\"pofi-screen\"><header>...</header><main class=\"pofi-grid\">tiles</main><nav>bottom/rail</nav></section>", ".pofi-tile:focus-visible{outline:3px solid #00D2FF; outline-offset:3px}", "@media (max-width:600px){.pofi-grid{grid-template-columns:1fr}} @media (min-width:1280px){.pofi-grid{grid-template-columns:repeat(4,1fr)}}"],
        checklist=["One primary action per screen", "Contrast AA and visible focus on every control", "Empty/loading/error/offline states designed", "Test phone, desktop, TV remote and keyboard", "Original icons/tiles unchanged unless owner orders it"],
        note=f"{'Free gift' if price=='FREE' else 'Half-price'} UI/UX agent: layout, components, flow, tokens, specs and example code only. It does not generate a final image, ship an app, or replace designer/developer review.")
def ui_designer(req): return _ui("ui_designer", req)
def ux_flow(req): return _ui("ux_flow", req)
def design_system(req): return _ui("design_system", req)
def mobile_ui(req): return _ui("mobile_ui", req)

# --------------------------------------------------------------- Builders 40-44
BUILDER_AGENTS = {
 "backend_builder": ("POFI Backend Builder", "3 credits", [
   "API first: REST resources + WebSocket events, OpenAPI contract, version /v1, idempotency keys on writes",
   "Services: auth, catalog, radio/show, studio jobs, marketplace, notifications; one deployable first, split only when measured",
   "Data: PostgreSQL source of truth, Redis cache/queues, object storage for media; migrations versioned and reversible",
   "Jobs: queue workers for mastering/export/video, retry with backoff, dead-letter queue, progress events"],
  ["backend/ api/ workers/ db/migrations/ auth/ storage/ observability/ tests/",
   "Tables: users, roles, projects, tracks, shows, jobs, listings, orders, audit_log",
   "Endpoints: POST /auth/login, GET/POST /projects, POST /jobs, GET /jobs/{id}, WS /events",
   "Local-first mode: SQLite + local files on Mac, same API contract as cloud"],
  ["1) Contract: OpenAPI + examples before code; 2) Auth: sessions/JWT short-lived, refresh rotation, RBAC",
   "3) Build vertical slice: login -> project -> job -> progress -> download, tested end to end",
   "4) Harden: rate limits, validation, backups, health checks, structured logs, error budget",
   "5) Deploy: container, env secrets outside repo, staging smoke test, rollback plan"],
  ["Targets: p95 API <300 ms reads, queue ack <1 s, backups daily + restore drill monthly",
   "Security: least privilege, audit log, confirm before delete/pay/secret actions, no secrets in code",
   "Observability: request id, metrics, traces, alerts on queue depth and failed jobs"]),
 "monorepo_builder": ("POFI Monorepo Builder", "3 credits", [
   "Plate system like POFI Placa 23 Ollama: each plate is one module with one job, numbered folders and clear ports",
   "Example plate: PLACA-23-OLLAMA-MOTOR-LOCAL with 01 nucleus, 02 model manager, 03 loader, 04 inference, 05 memory, 06 parameters, 07 local API, 08 sessions, 09 resources, 10 versions",
   "Connections: top port requests from POFI Brain/Morty, side ports storage/security/observability, bottom port coordination",
   "Rule: no plate depends on cloud to run; external services are optional adapters behind local interfaces"],
  ["POFI-PLACAS/ PLACA-XX-NAME/ 01-core/ 02-manager/ 03-loader/ 04-engine/ 05-memory/ 06-params/ 07-api-local/ 08-sessions/ 09-monitor/ 10-versions/",
   "Each plate: README, CONTRACT.md, ports.json, tests/, examples/, CHANGELOG.md",
   "Shared: packages/contracts, packages/ui-tokens, tools/scripts, docs/blueprints",
   "Naming: PLACA-number-name, folders numbered, ports documented, no hidden dependencies"],
  ["1) Draw blueprint: plate, modules, ports, data flow; 2) Create folders and contracts",
   "3) Build module by module with tests; 4) Connect plates through local API/events only",
   "5) Verify offline, restart persistence, backup/checkpoint, then mark plate complete"],
  ["Port map example: Hub 3100, Backend 3102, Gateway 3109, Voice 3118, Core 3120, Ollama 11434",
   "Acceptance: defined -> installed -> functional -> tested -> integrated -> offline verified",
   "Blueprint labels: title, floor/plate, top/side/bottom ports, module boxes, local models, no external dependency"]),
 "board_3d_creator": ("POFI 3D Board Creator", "FREE", [
   "Free 3D board/card creator plan like the POFI Placa 23 engineering board: dark PCB, central chip, module chips, ports, traces and labels",
   "Composition: title top-left, blueprint notes top-right, central core chip, 8-10 module chips around, side connectors, bottom bus port",
   "Style: near-black board #0A0A0F, ultraviolet #7C4DFF, magenta #B026FF, cyan #00D2FF, white labels, subtle glow",
   "Deliverables plan: 2D blueprint, 3D model spec, image prompt, Blender/Unity build steps, export sizes"],
  ["Board: rounded rectangle, beveled edge, screw holes, silkscreen grid, coordinate rulers 01-16 / A-K",
   "Chips: central core with pins, module chips with folder labels, capacitors, resistors, LED points",
   "Ports: top connector, left/right metal connectors, bottom bus; traces connect modules to core",
   "Labels: plate number, floor, module names, port names, local-only badge, version"],
  ["1) Sketch grid and hierarchy; 2) Place core + modules; 3) Route traces without crossing labels",
   "4) Model in Blender: board, chips, pins, ports, emissive traces; camera orthographic top view",
   "5) Render variants: blueprint 2D, glossy 3D, transparent PNG, Unity/AR ready GLB"],
  ["Image prompt: orthographic top-down engineering blueprint of a dark AI motherboard, central OLLAMA CORE chip, ten labeled module chips, ultraviolet magenta cyan traces, side metal ports, bottom bus connector, clean white typography, premium product render",
   "Exports: 3840x2160 blueprint, 3000x3000 card, GLB/FBX for Unity, SVG labels layer",
   "Readability: labels minimum 18 px at final size, contrast AA, no tiny unreadable text"]),
 "photo_video": ("POFI Photo Video", "3 credits", [
   "Photo-to-video plan: one photo becomes a moving scene with zoom, parallax, rhythm cuts and script",
   "Formats: 9:16 reel, 1:1 post, 16:9 YouTube; safe zones for captions and platform UI",
   "Motion: slow push-in, subject parallax layers, light sweep, beat-synced pulse at BPM, drop reveal",
   "Script: hook 0-2 s, build 2-8 s, reveal/drop, call to action; never reveal surprise artist/track"],
  ["Scenes: Hook close-up, Wide context, Detail sweep, Drop reveal, Logo/end card",
   "Layers: background, subject cutout, foreground particles, text, logo, captions",
   "Audio: beat grid, voice line, riser, impact, music bed ducked under voice",
   "Exports: MP4 H.264, captions burned + SRT, poster frame, thumbnail"],
  ["1) Choose hero photo and crop; 2) Separate layers; 3) Animate camera and lights",
   "4) Cut on beat, add captions/voice; 5) Export and check phone/TV safe zones",
   "Tools plan: CapCut/Premiere/After Effects/Runway-style workflow, values given step by step"],
  ["Specs: 1080x1920 30 fps reel, 1920x1080 30 fps wide, loudness -14 LUFS, true peak -1 dBTP",
   "Motion values: zoom 100->112 percent, parallax 12-24 px, pulse scale 1.0->1.04 on kick",
   "Check face/logo not covered by captions or platform buttons"]),
 "pdf_video": ("POFI PDF Video", "3 credits", [
   "PDF-to-video plan: document becomes scenes with voice, subtitles, highlights and chapter cards",
   "Structure: cover hook, problem, key points, diagram zoom, example, summary, call to action",
   "Voice: short lines, one idea per scene, natural pauses, Spanish/English script options",
   "Subtitles: burned captions + SRT, large readable type, highlight keywords in cyan"],
  ["Scenes: Title, Agenda, Page highlight, Diagram zoom, Quote, Checklist, End card",
   "Assets: page renders, cropped diagrams, icons, logo, background music bed",
   "Timing: 6-10 s per idea, 130-150 words per minute voice, chapter markers",
   "Exports: 16:9 lesson, 9:16 clips per chapter, MP4 + SRT + thumbnail + description"],
  ["1) Extract outline and key pages; 2) Write scene script; 3) Record/generate voice",
   "4) Animate highlights/zooms synced to voice; 5) Captions, loudness, export, QA",
   "Tools plan: PDF render, editor timeline, TTS/voice, caption file, chapter metadata"],
  ["Specs: 1920x1080 30 fps, voice -16 LUFS, music bed -24 dB under voice, captions 42 px minimum",
   "Accessibility: captions, transcript, high contrast, no flashing above 3 per second",
   "Rights: only use PDFs/images/music you own or are licensed to publish"]),
 "board_exploded_video": ("POFI Board Exploded Video", "FREE", [
   "Free AI exploded-view video plan: a board/card opens in layers and every internal component floats out in 3D and 2D",
   "Scenes: closed board hero, screws/ports release, chips rise, traces light up, module labels, exploded blueprint, reassembly",
   "Components: central core, memory, power, ports, capacitors, resistors, LEDs, bus connector and module chips",
   "Prompts for image/video AI plus Blender/Unity camera, timing, captions and export specs"],
  ["Layers: top shell/labels, chips, pins, traces, PCB, bottom ports; each layer separated on Z axis",
   "2D blueprint: orthographic top view, coordinate grid, callout lines, module names, port names",
   "3D view: slow orbit, exploded spacing 18-32 mm visual units, emissive ultraviolet/magenta/cyan traces",
   "Exports: 9:16 reel, 16:9 lesson, transparent PNG frames, GLB/FBX exploded model spec"],
  ["1) Choose board photo/blueprint; 2) List components and labels; 3) Build layer order",
   "4) Generate keyframes: closed, opening, exploded, labeled, reassembled; 5) Animate between keyframes",
   "6) Add voice/captions/beat cuts; 7) Export and check label readability on phone and TV"],
  ["Video prompt: dark AI motherboard explodes into floating layers, central core chip rises first, module chips and ports separate cleanly, ultraviolet magenta cyan traces glow, labels appear, orthographic engineering blueprint, premium product film",
   "Specs: 1080x1920 and 1920x1080, 30 fps, 8-15 s, captions minimum 42 px, loudness -14 LUFS",
   "Safety/readability: no flashing above 3 per second, labels never covered, components keep identity and position logic"]),
 "neural_network": ("POFI Neural Network", "3 credits", [
   "Visual neural network plan: nodes, memory, learning loop and agent connections for POFI OS / Zordon / Morty",
   "Architecture: input layer, memory/wiki layer, router/orchestrator, specialist agents, safety/Rick, output/action layer",
   "Learning: capture result, score evidence, store correction, update routing weights, never self-authorize sensitive actions",
   "Deliverables: blueprint, node map, data contracts, example code, metrics and offline-first deployment plan"],
  ["Nodes: Cyclone authority, Zordon memory, Morty orchestrator max 4, Strange/Tony/Dexter/Neo/Bob/Designer/Anna/Bender/Akane/L/Rick specialists",
   "Edges: task, context, memory recall, result, QA, audit; every edge has id, timestamp, owner and evidence",
   "Memory: local wiki/vector index, transactional writes, corrections replace old claims, backup/checkpoint",
   "Visual: dark board, glowing nodes, pulses along edges, node size by load, color by role, labels readable"],
  ["1) Map nodes and jobs; 2) Define contracts and permissions; 3) Build router + queue + memory",
   "4) Add specialist adapters; 5) Add QA/audit and learning log; 6) Test offline and restart recovery",
   "Example code plan: Node(id, role, tools), Edge(from,to,type), route(task)->specialists, remember(result,evidence)"],
  ["Metrics: task success, time, retries, memory hits, QA pass, user confirmation, no duplicate execution",
   "Safety: Cyclone is maximum authority; delete/install/spend/secrets/firmware always need explicit confirmation",
   "Offline: local models first, local storage, no indispensable external service; sync only when owner approves"]),

 "building_architecture_pro": ("POFI Building Architecture Pro", "15 credits", [
   "Premium complete POFI Building blueprint: the whole building for sale as architecture, floors, plates, agents, ports, central command, monorepo and offline operation",
   "Floors: lobby/control, radio floor, studio floor, artist floor, assistant floor, architecture/3D/Unity/AR floor, security floor, memory/Zordon floor, plate/monorepo floor",
   "Central command: Cyclone maximum authority, Morty orchestrator max 4 specialists, Zordon memory, Rick security/audit, Core health/checkpoint/offline",
   "Offline-first: local Mac center, local models, localhost services, no indispensable cloud; internet only for preparation or owner-approved maintenance"],
  ["Building: POFI-BUILDING/ floors/ plates/ agents/ ports/ command/ memory/ security/ media/ studio/ radio/ docs/ tests/",
   "Plates: PLACA-23-OLLAMA local engine plus radio, voice, memory, queue, storage, functions, flows, brain, connector and media plates",
   "Agents: Trend/Locutor/Set/Jingle/Crowd/Promo, Mix/Vocal/Mastering/DAW/Stem/Export, Cover/Lyric/Release, Assistant/Task/Voice, UI/Backend/Monorepo/3D/Video/Neural",
   "Ports: Hub 3100, Backend 3102, Gateway 3109, Voice 3118, Core 3120, Edificio 3200, P24 3240, Ollama 11434; every port documented with owner and health check"],
  ["1) Blueprint: floors, plates, agents, ports, data flow and authority; 2) Monorepo folders and contracts per plate",
   "3) Build floor by floor: command, memory, security, radio, studio, assistant, visual/3D; 4) Connect only through local API/events",
   "5) Test each plate: defined -> installed -> functional -> tested -> integrated -> offline verified",
   "6) Restart/checkpoint/backup proof, Ethernet+Wi-Fi off proof, then mark building complete; never claim full offline before proof"],
  ["Blueprint deliverables: 2D engineering plan, floor map, plate cards, port map, agent roster, monorepo tree, offline checklist, sales bundle map",
   "Safety: delete/install/spend/secrets/firmware/unlock always need explicit Cyclone confirmation; agents never self-authorize",
   "Acceptance: health green, Morty delegates max 4, Zordon recalls, Rick blocks sensitive, radio no-spoiler, restart recovery, offline proof"]),
}
def _builder(key, req):
    name, price, plan, structure, steps, specs = BUILDER_AGENTS[key]
    return BuilderResponse(
        summary=f"{name} — {price}. Project: {req.project}. Goal: {req.goal}. Platform: {req.platform}. Style: {req.style}. Audience: {req.audience}.",
        plan=plan, structure=structure, steps=steps, specs=specs,
        checklist=["One clear deliverable and acceptance test", "Local-first/offline path where possible", "Rights/licenses checked for assets", "Test on phone, desktop and TV when visual", "Backup/version before publishing"],
        note=f"{'Free gift' if price=='FREE' else ('Premium' if price=='15 credits' else 'Half-price')} builder agent: plans, specs, structure and step-by-step workflow only. It does not construct anything by itself; it does not render a final video/3D model, train a final neural network, deploy a backend, or publish anything by itself; use the plan in your tools and verify the result.")
def backend_builder(req): return _builder("backend_builder", req)
def monorepo_builder(req): return _builder("monorepo_builder", req)
def board_3d_creator(req): return _builder("board_3d_creator", req)
def photo_video(req): return _builder("photo_video", req)
def pdf_video(req): return _builder("pdf_video", req)
def board_exploded_video(req): return _builder("board_exploded_video", req)
def neural_network(req): return _builder("neural_network", req)
def building_architecture_pro(req): return _builder("building_architecture_pro", req)
