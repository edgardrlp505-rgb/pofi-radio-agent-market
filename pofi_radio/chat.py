"""Parseo de texto libre (ASI:One) -> modelos, y formato de respuestas."""
from __future__ import annotations

import json
import re

from .logic import locutor, set_producer, trend_scout
from .models import LocutorRequest, SetRequest, Track, TrendRequest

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
        # Líneas: Nombre, BPM, energía, claveCamelot[, duración_seg]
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
