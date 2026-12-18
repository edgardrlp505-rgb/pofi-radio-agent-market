"""Lógica local determinista de POFI Radio Agent Market.

Sin API keys, sin red, sin LLM: reglas de DJ/radio de Cyclone / DJ LOPZY
codificadas. Misma entrada -> misma salida (verificable en demo).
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
)


def _norm(texto: str) -> str:
    texto = unicodedata.normalize("NFKD", texto.lower())
    return "".join(c for c in texto if not unicodedata.combining(c)).strip()


def _pick(semilla: str, opciones: list[str], n: int) -> list[str]:
    """Selección determinista por hash: estable entre ejecuciones."""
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
# Regla dura de CYCLONE FM: NUNCA revelar artista/tema que viene. Es sorpresa.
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
    # Verificación de la regla: la sorpresa no puede aparecer, ni por accidente.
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
        return 50  # sin clave conocida: neutro, no inventa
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
    # doble/mitad de tempo también mezcla (trap half-time <-> dubstep)
    if abs(a.bpm * 2 - b.bpm) < 4 or abs(a.bpm - b.bpm * 2) < 4:
        bpm = max(bpm, 80)
    energia = max(0.0, 100 - abs(b.energia - energia_objetivo) * 18)
    return 0.45 * bpm + 0.30 * _compat_clave(a.clave, b.clave) + 0.25 * energia


def set_producer(req: SetRequest) -> SetResponse:
    tracks = list(req.tracks)
    if not tracks:
        return SetResponse(orden=[], transiciones=[], duracion_total_min=0,
                           avisos=["Sin tracks: envía al menos uno."])
    # Apertura: el más cercano a la energía inicial, sin quemar el pico.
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
