"""Pydantic / uAgents models for POFI Radio Agent Market."""
from __future__ import annotations

from uagents import Field, Model  # uagents.Model/Field = Pydantic v1; do not mix with v2


# ---------- Trend Scout ----------
class TrendRequest(Model):
    genero: str = Field(default="dubstep", description="Main genre of the set (field name: genero)")
    ciudad: str = Field(default="San Francisco", description="City / scene (field name: ciudad)")
    vibe: str = Field(default="acid", description="Desired vibe: acid, dark, euphoric, chill...")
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
    contexto: str = Field(default="CYCLONE FM live", description="Show / moment (field name: contexto)")
    vibe: str = Field(default="acid")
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


# ---------- Jingle Hook ----------
class JingleRequest(Model):
    brand: str = Field(default="CYCLONE FM")
    vibe: str = Field(default="acid")
    genre: str = Field(default="dubstep")
    city: str = Field(default="San Francisco")
    surprise_artist: str = ""
    surprise_track: str = ""


class JingleResponse(Model):
    hook: str
    slogan: str
    chant: str
    surprise_protected: bool


# ---------- Crowd Reader ----------
class CrowdRequest(Model):
    crowd_size: int = Field(default=300, ge=0, le=1000000)
    energy: int = Field(default=6, ge=1, le=10)
    time: str = Field(default="midnight")
    vibe: str = Field(default="acid")
    genre: str = Field(default="dubstep")


class CrowdResponse(Model):
    crowd_state: str
    next_move: str
    bpm_shift: str
    host_cue: str
    risk: str


# ---------- Promo Writer ----------
class PromoRequest(Model):
    event: str = Field(default="CYCLONE FM live")
    city: str = Field(default="San Francisco")
    genre: str = Field(default="dubstep")
    vibe: str = Field(default="acid")
    date: str = Field(default="tonight")
    surprise_artist: str = ""
    surprise_track: str = ""


class PromoResponse(Model):
    headline: str
    promo_copy: str
    social_caption: str
    hashtags: list[str]
    surprise_protected: bool
