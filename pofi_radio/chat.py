"""Free-text parsing (ASI:One) -> models, and response formatting.

English prompts are first-class (genre/city/minutes, context/energy);
the original Spanish keys (genero/ciudad/minutos, contexto/energia)
still work. All replies are in English.
"""
from __future__ import annotations

import json
import re
import unicodedata

from .logic import crowd_reader, jingle_hook, locutor, promo_writer, set_producer, trend_scout
from .models import (CrowdRequest, JingleRequest, LocutorRequest, PromoRequest,
                     SetRequest, Track, TrendRequest)

GENEROS = ["uk garage", "bass house", "dubstep", "hyperpop", "techno",
           "house", "trap", "drum and bass", "edm"]
VIBES = ["acid", "dark", "euphoric", "chill", "heavy", "melodic",
         "festival", "underground",
         # Spanish values still accepted, answered in English:
         "ácido", "acido", "oscuro", "eufórico", "euforico",
         "pesado", "melódico", "melodico"]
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


def trend_desde_texto(texto: str) -> str:
    if texto.strip().startswith("{"):
        req = _json_req(texto, TrendRequest)
    else:
        kv = _kv(texto)
        bajo = texto.lower()
        genero = kv.get("genero") or next((g for g in GENEROS if g in bajo), "dubstep")
        vibe = kv.get("vibe") or next((v for v in VIBES if v in bajo), "acid")
        mins = re.search(r"(\d+)\s*(?:minutes?|mins?|minutos)", bajo)
        minutos = int(kv.get("minutos") or (mins.group(1) if mins else 60))
        ciudad = kv.get("ciudad", "San Francisco")
        m = re.search(r"\b(?:in|en)\s+([A-Z][\w]+(?:\s+[A-Z][\w]+)?)", texto)
        if m and "ciudad" not in kv:
            ciudad = m.group(1)
        req = TrendRequest(genero=genero, ciudad=ciudad, vibe=vibe, minutos=minutos)
    r = trend_scout(req)
    return (
        f"🎧 Trend Scout — {r.genero} in {r.ciudad}, {r.vibe} vibe\n"
        f"Recommended BPM: {r.bpm_recomendado}\n\nBooth signals:\n"
        + "\n".join(f"• {s}" for s in r.senales)
        + "\n\nSet themes:\n" + "\n".join(f"• {t}" for t in r.temas_de_set)
        + "\n\nEnergy arc:\n" + "\n".join(f"• {a}" for a in r.arco_de_energia)
        + "\n\nSuggested searches:\n" + "\n".join(f"• {b}" for b in r.busquedas_sugeridas)
        + f"\n\n{r.nota}"
    )


def locutor_desde_texto(texto: str) -> str:
    if texto.strip().startswith("{"):
        req = _json_req(texto, LocutorRequest)
    else:
        kv = _kv(texto)
        bajo = texto.lower()
        vibe = kv.get("vibe") or next((v for v in VIBES if v in bajo), "acid")
        req = LocutorRequest(
            contexto=kv.get("contexto", "CYCLONE FM live"),
            vibe=vibe,
            energia=int(kv.get("energia", 8)),
            ciudad=kv.get("ciudad", "San Francisco"),
            artista_sorpresa=kv.get("artista_sorpresa", ""),
            tema_sorpresa=kv.get("tema_sorpresa", ""),
        )
    r = locutor(req)
    aviso = ""
    if any(p in _norm(texto) for p in ASKS_TO_REVEAL):
        aviso = ("I never reveal the surprise: that is a CYCLONE FM rule. "
                 "Here is your spoiler-free host script.\n\n")
    return (f"{aviso}🎙️ Host script ({r.duracion_estimada_seg}s approx., "
            f"surprise protected: {'yes' if r.sorpresa_protegida else 'check'}):"
            f"\n\n“{r.locucion}”")


def set_desde_texto(texto: str) -> str:
    texto = texto.strip()
    if texto.startswith("{"):
        req = _json_req(texto, SetRequest)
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
            return ("Send me the tracks, one per line:\n"
                    "Name, BPM, energy(1-10), Camelot key\n"
                    "Example:\nAcid Intro, 140, 6, 8A\nDry Hit, 142, 9, 8A")
        req = SetRequest(tracks=tracks)
    r = set_producer(req)
    salida = [f"🎚️ Set order ({r.duracion_total_min} min):"]
    salida += [f"{i + 1}. {n}" for i, n in enumerate(r.orden)]
    salida.append("\nTransitions:")
    salida += [f"• {t.desde} → {t.hacia} [{t.compatibilidad}/100]: {t.nota}"
               for t in r.transiciones]
    if r.avisos:
        salida.append("\n⚠️ Warnings:")
        salida += [f"• {a}" for a in r.avisos]
    return "\n".join(salida)


def jingle_desde_texto(texto: str) -> str:
    if texto.strip().startswith("{"):
        req = _json_req(texto, JingleRequest)
    else:
        kv = _kv(texto)
        req = JingleRequest(
            brand=kv.get("brand", "CYCLONE FM"),
            vibe=kv.get("vibe", "acid"),
            genre=kv.get("genre", kv.get("genero", "dubstep")),
            city=kv.get("city", kv.get("ciudad", "San Francisco")),
            surprise_artist=kv.get("surprise_artist", ""),
            surprise_track=kv.get("surprise_track", ""),
        )
    r = jingle_hook(req)
    return (f"🎵 Jingle Hook\nHook: “{r.hook}”\nSlogan: {r.slogan}\n"
            f"Chant: {r.chant}\nSurprise protected: {'yes' if r.surprise_protected else 'check'}")


def crowd_desde_texto(texto: str) -> str:
    if texto.strip().startswith("{"):
        req = _json_req(texto, CrowdRequest)
    else:
        kv = _kv(texto)
        req = CrowdRequest(
            crowd_size=int(kv.get("crowd_size", kv.get("crowd", 300))),
            energy=int(kv.get("energy", kv.get("energia", 6))),
            time=kv.get("time", "midnight"),
            vibe=kv.get("vibe", "acid"),
            genre=kv.get("genre", kv.get("genero", "dubstep")),
        )
    r = crowd_reader(req)
    return (f"👥 Crowd Reader\nState: {r.crowd_state}\nNext move: {r.next_move}\n"
            f"BPM shift: {r.bpm_shift}\nHost cue: “{r.host_cue}”\nRisk: {r.risk}")


def promo_desde_texto(texto: str) -> str:
    if texto.strip().startswith("{"):
        req = _json_req(texto, PromoRequest)
    else:
        kv = _kv(texto)
        req = PromoRequest(
            event=kv.get("event", "CYCLONE FM live"),
            city=kv.get("city", kv.get("ciudad", "San Francisco")),
            genre=kv.get("genre", kv.get("genero", "dubstep")),
            vibe=kv.get("vibe", "acid"),
            date=kv.get("date", "tonight"),
            surprise_artist=kv.get("surprise_artist", ""),
            surprise_track=kv.get("surprise_track", ""),
        )
    r = promo_writer(req)
    return (f"📣 Promo Writer\nHeadline: {r.headline}\n\n{r.promo_copy}\n\n"
            f"Social caption: {r.social_caption}\n{' '.join(r.hashtags)}\n"
            f"Surprise protected: {'yes' if r.surprise_protected else 'check'}")
