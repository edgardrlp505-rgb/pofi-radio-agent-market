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


# ---------- Mix Doctor ----------
class MixRequest(Model):
    genre: str = Field(default="dubstep")
    problems: str = Field(default="muddy low end, kick and bass clash")
    bpm: float = Field(default=140, gt=40, lt=260)
    reference: str = Field(default="")


class MixResponse(Model):
    diagnosis: list[str]
    eq_steps: list[str]
    compression_steps: list[str]
    sidechain_steps: list[str]
    checklist: list[str]
    note: str


# ---------- Vocal Chain ----------
class VocalRequest(Model):
    style: str = Field(default="singer", description="singer, rapper, host, streamer")
    genre: str = Field(default="pop")
    problem: str = Field(default="harsh sibilance, vocal buried")
    microphone: str = Field(default="condenser")


class VocalResponse(Model):
    chain: list[str]
    settings: list[str]
    recording_tips: list[str]
    note: str


# ---------- Mastering Coach ----------
class MasterRequest(Model):
    genre: str = Field(default="dubstep")
    platform: str = Field(default="spotify")
    current_lufs: float = Field(default=-10.0, ge=-40, le=0)
    true_peak_db: float = Field(default=-0.2, ge=-12, le=3)


class MasterResponse(Model):
    target_lufs: str
    true_peak_ceiling: str
    chain: list[str]
    export_checklist: list[str]
    warnings: list[str]
    note: str


# ---------- DAW Automator ----------
class DawRequest(Model):
    daw: str = Field(default="ableton", description="fl studio, ableton or logic pro")
    goal: str = Field(default="vocal recording template with sidechain and export stems")
    genre: str = Field(default="dubstep")
    level: str = Field(default="intermediate")


class DawResponse(Model):
    daw: str
    template: list[str]
    routing_steps: list[str]
    macros_shortcuts: list[str]
    automation_steps: list[str]
    checklist: list[str]
    note: str


# ---------- Stem Master ----------
class StemRequest(Model):
    genre: str = Field(default="dubstep")
    stems: str = Field(default="drums, bass, vocals, synths, fx")
    platform: str = Field(default="spotify")
    current_lufs: float = Field(default=-11.0, ge=-40, le=0)


class StemResponse(Model):
    stem_balance: list[str]
    bus_processing: list[str]
    loudness_target: str
    checklist: list[str]
    warnings: list[str]
    note: str


# ---------- Export Pipeline ----------
class ExportRequest(Model):
    artist: str = Field(default="DJ LOPZY")
    title: str = Field(default="Lemon Juice")
    version: str = Field(default="v1")
    platforms: str = Field(default="spotify, youtube, soundcloud, dj pool")
    genre: str = Field(default="dubstep")


class ExportResponse(Model):
    file_names: list[str]
    formats: list[str]
    metadata: list[str]
    release_checklist: list[str]
    folder_structure: list[str]
    note: str


# ---------- Cover Director ----------
class CoverRequest(Model):
    artist: str = Field(default="DJ LOPZY")
    title: str = Field(default="Lemon Juice")
    genre: str = Field(default="dubstep")
    vibe: str = Field(default="acid")
    audience: str = Field(default="rave and streaming listeners")
    colors: str = Field(default="black, ultraviolet, cyan")


class CoverResponse(Model):
    concept: str
    image_prompt: str
    typography: list[str]
    color_palette: list[str]
    formats: list[str]
    checklist: list[str]
    note: str


# ---------- Lyric Hook ----------
class LyricRequest(Model):
    theme: str = Field(default="lemon juice for your ears")
    style: str = Field(default="singer", description="singer, rapper, dj chant or host")
    genre: str = Field(default="dubstep")
    mood: str = Field(default="acid")
    bpm: float = Field(default=140, gt=40, lt=260)
    keywords: str = Field(default="surprise, bass, morning")


class LyricResponse(Model):
    hook_lines: list[str]
    verse_start: list[str]
    structure: list[str]
    rhyme_scheme: str
    performance_tips: list[str]
    note: str


# ---------- Release Planner ----------
class ReleaseRequest(Model):
    artist: str = Field(default="DJ LOPZY")
    title: str = Field(default="Lemon Juice")
    genre: str = Field(default="dubstep")
    days: int = Field(default=30, ge=7, le=60)
    platforms: str = Field(default="spotify, youtube, tiktok, soundcloud")
    goal: str = Field(default="streams, saves and DJ support")


class ReleaseResponse(Model):
    timeline: list[str]
    content_plan: list[str]
    pitch: str
    checklist: list[str]
    metrics: list[str]
    note: str

# ---------- Autonomous Assistant ----------
class AssistantRequest(Model):
    goal: str = Field(default="launch tonight's CYCLONE FM show and release promo")
    context: str = Field(default="radio, studio and release assets ready")
    constraints: str = Field(default="no spoilers, ask before spending or deleting")
    deadline: str = Field(default="today")

class AssistantResponse(Model):
    objective: str
    plan: list[str]
    delegation: list[str]
    memory_context: list[str]
    checklist: list[str]
    next_action: str
    note: str

# ---------- Task Agent ----------
class TaskRequest(Model):
    command: str = Field(default="prepare the show, mix the vocal, master the track and promote the release")
    deadline: str = Field(default="today")
    team: str = Field(default="POFI specialists")

class TaskResponse(Model):
    tasks: list[str]
    priorities: list[str]
    owners: list[str]
    verification: list[str]
    risks: list[str]
    note: str

# ---------- Voice Assistant ----------
class VoiceRequest(Model):
    command: str = Field(default="start the radio show and announce the surprise without spoiling it")
    context: str = Field(default="studio")
    confirmed: bool = Field(default=False)

class VoiceResponse(Model):
    intent: str
    action: str
    safety: str
    confirmation_required: bool
    spoken_reply: str
    note: str

# ---------- Loop Library (free gift) ----------
class LoopRequest(Model):
    genre: str = Field(default="dubstep")
    bpm: float = Field(default=140, gt=40, lt=260)
    key: str = Field(default="F minor / 4A")
    vibe: str = Field(default="acid")
    instrument: str = Field(default="drums, bass, synth, fx")
    bars: int = Field(default=4, ge=1, le=16)

class LoopResponse(Model):
    recipes: list[str]
    usage: list[str]
    naming: list[str]
    licensing: list[str]
    note: str

# ---------- Preset Pack (free gift) ----------
class PresetRequest(Model):
    daw: str = Field(default="ableton")
    genre: str = Field(default="dubstep")
    preset_type: str = Field(default="synth, mix and vocal")
    vibe: str = Field(default="acid")

class PresetResponse(Model):
    presets: list[str]
    routing: list[str]
    tweaks: list[str]
    note: str

# ---------- Plugin Rack (free gift) ----------
class PluginRequest(Model):
    budget: str = Field(default="free")
    use: str = Field(default="mixing, mastering, vocals and DJ production")
    daw: str = Field(default="ableton")
    level: str = Field(default="producer")

class PluginResponse(Model):
    recommendations: list[str]
    free_alternatives: list[str]
    accessories: list[str]
    buying_order: list[str]
    note: str
