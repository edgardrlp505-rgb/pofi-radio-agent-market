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


def mix_desde_texto(texto: str) -> str:
    from .logic import mix_doctor
    from .models import MixRequest
    if texto.strip().startswith("{"):
        req = _json_req(texto, MixRequest)
    else:
        kv = _kv(texto)
        req = MixRequest(genre=kv.get("genre", "dubstep"),
                         problems=kv.get("problems", kv.get("problem", texto)),
                         bpm=float(kv.get("bpm", 140)),
                         reference=kv.get("reference", ""))
    r = mix_doctor(req)
    sec = lambda title, items: f"\n{title}:\n" + "\n".join(f"• {x}" for x in items)
    return ("🎛️ Mix Doctor" + sec("Diagnosis", r.diagnosis) + sec("EQ steps", r.eq_steps)
            + sec("Compression", r.compression_steps) + sec("Sidechain", r.sidechain_steps)
            + sec("Checklist", r.checklist) + f"\n\n{r.note}")


def vocal_desde_texto(texto: str) -> str:
    from .logic import vocal_chain
    from .models import VocalRequest
    if texto.strip().startswith("{"):
        req = _json_req(texto, VocalRequest)
    else:
        kv = _kv(texto)
        req = VocalRequest(style=kv.get("style", "singer"), genre=kv.get("genre", "pop"),
                           problem=kv.get("problem", kv.get("problems", "harsh sibilance, vocal buried")),
                           microphone=kv.get("microphone", kv.get("mic", "condenser")))
    r = vocal_chain(req)
    return ("🎤 Vocal Chain\n" + "\n".join(r.chain)
            + "\n\nSettings:\n" + "\n".join(f"• {x}" for x in r.settings)
            + "\n\nRecording tips:\n" + "\n".join(f"• {x}" for x in r.recording_tips)
            + f"\n\n{r.note}")


def master_desde_texto(texto: str) -> str:
    from .logic import mastering_coach
    from .models import MasterRequest
    if texto.strip().startswith("{"):
        req = _json_req(texto, MasterRequest)
    else:
        kv = _kv(texto)
        req = MasterRequest(genre=kv.get("genre", "dubstep"), platform=kv.get("platform", "spotify"),
                            current_lufs=float(kv.get("current_lufs", kv.get("lufs", -10))),
                            true_peak_db=float(kv.get("true_peak_db", kv.get("true_peak", -0.2))))
    r = mastering_coach(req)
    return (f"💿 Mastering Coach\nTarget: {r.target_lufs}\nTrue-peak ceiling: {r.true_peak_ceiling}\n\n"
            + "\n".join(r.chain)
            + "\n\nExport checklist:\n" + "\n".join(f"• {x}" for x in r.export_checklist)
            + "\n\nWarnings:\n" + "\n".join(f"• {x}" for x in r.warnings)
            + f"\n\n{r.note}")



def daw_desde_texto(texto: str) -> str:
    from .logic import daw_automator
    from .models import DawRequest
    if texto.strip().startswith("{"):
        req = _json_req(texto, DawRequest)
    else:
        kv = _kv(texto)
        req = DawRequest(daw=kv.get("daw", texto), goal=kv.get("goal", "vocal recording template with sidechain and export stems"),
                         genre=kv.get("genre", "dubstep"), level=kv.get("level", "intermediate"))
    r = daw_automator(req)
    sec = lambda title, items: f"\n{title}:\n" + "\n".join(f"• {x}" for x in items)
    return (f"🎛️ DAW Automator — {r.daw}" + sec("Template", r.template)
            + sec("Routing", r.routing_steps) + sec("Macros & shortcuts", r.macros_shortcuts)
            + sec("Automation", r.automation_steps) + sec("Checklist", r.checklist) + f"\n\n{r.note}")


def stem_desde_texto(texto: str) -> str:
    from .logic import stem_master
    from .models import StemRequest
    if texto.strip().startswith("{"):
        req = _json_req(texto, StemRequest)
    else:
        kv = _kv(texto)
        req = StemRequest(genre=kv.get("genre", "dubstep"),
                          stems=kv.get("stems", "drums, bass, vocals, synths, fx"),
                          platform=kv.get("platform", "spotify"),
                          current_lufs=float(kv.get("current_lufs", kv.get("lufs", -11))))
    r = stem_master(req)
    sec = lambda title, items: f"\n{title}:\n" + "\n".join(f"• {x}" for x in items)
    return ("🎚️ Stem Master" + sec("Stem balance", r.stem_balance)
            + sec("Bus processing", r.bus_processing)
            + f"\nLoudness target: {r.loudness_target}"
            + sec("Checklist", r.checklist) + sec("Warnings", r.warnings) + f"\n\n{r.note}")


def export_desde_texto(texto: str) -> str:
    from .logic import export_pipeline
    from .models import ExportRequest
    if texto.strip().startswith("{"):
        req = _json_req(texto, ExportRequest)
    else:
        kv = _kv(texto)
        req = ExportRequest(artist=kv.get("artist", "DJ LOPZY"), title=kv.get("title", "Lemon Juice"),
                            version=kv.get("version", "v1"),
                            platforms=kv.get("platforms", "spotify, youtube, soundcloud, dj pool"),
                            genre=kv.get("genre", "dubstep"))
    r = export_pipeline(req)
    sec = lambda title, items: f"\n{title}:\n" + "\n".join(f"• {x}" for x in items)
    return ("🚀 Export Pipeline" + sec("File names", r.file_names) + sec("Formats", r.formats)
            + sec("Metadata", r.metadata) + sec("Folders", r.folder_structure)
            + sec("Release checklist", r.release_checklist) + f"\n\n{r.note}")


def cover_desde_texto(texto: str) -> str:
    from .logic import cover_director
    from .models import CoverRequest
    if texto.strip().startswith("{"):
        req = _json_req(texto, CoverRequest)
    else:
        kv = _kv(texto)
        req = CoverRequest(artist=kv.get("artist", "DJ LOPZY"), title=kv.get("title", "Lemon Juice"),
                           genre=kv.get("genre", "dubstep"), vibe=kv.get("vibe", "acid"),
                           audience=kv.get("audience", "rave and streaming listeners"),
                           colors=kv.get("colors", "black, ultraviolet, cyan"))
    r = cover_director(req)
    sec = lambda title, items: f"\n{title}:\n" + "\n".join(f"• {x}" for x in items)
    return (f"🎨 Cover Director\nConcept: {r.concept}\n\nImage prompt:\n{r.image_prompt}"
            + sec("Typography", r.typography) + sec("Color palette", r.color_palette)
            + sec("Formats", r.formats) + sec("Checklist", r.checklist) + f"\n\n{r.note}")


def lyric_desde_texto(texto: str) -> str:
    from .logic import lyric_hook
    from .models import LyricRequest
    if texto.strip().startswith("{"):
        req = _json_req(texto, LyricRequest)
    else:
        kv = _kv(texto)
        req = LyricRequest(theme=kv.get("theme", "lemon juice for your ears"),
                           style=kv.get("style", "singer"), genre=kv.get("genre", "dubstep"),
                           mood=kv.get("mood", kv.get("vibe", "acid")),
                           bpm=float(kv.get("bpm", 140)),
                           keywords=kv.get("keywords", "surprise, bass, morning"))
    r = lyric_hook(req)
    sec = lambda title, items: f"\n{title}:\n" + "\n".join(f"• {x}" for x in items)
    return ("✍️ Lyric Hook" + sec("Hook", r.hook_lines) + sec("Verse start", r.verse_start)
            + sec("Structure", r.structure) + f"\nRhyme scheme: {r.rhyme_scheme}"
            + sec("Performance tips", r.performance_tips) + f"\n\n{r.note}")


def release_desde_texto(texto: str) -> str:
    from .logic import release_planner
    from .models import ReleaseRequest
    if texto.strip().startswith("{"):
        req = _json_req(texto, ReleaseRequest)
    else:
        kv = _kv(texto)
        req = ReleaseRequest(artist=kv.get("artist", "DJ LOPZY"), title=kv.get("title", "Lemon Juice"),
                             genre=kv.get("genre", "dubstep"), days=int(kv.get("days", 30)),
                             platforms=kv.get("platforms", "spotify, youtube, tiktok, soundcloud"),
                             goal=kv.get("goal", "streams, saves and DJ support"))
    r = release_planner(req)
    sec = lambda title, items: f"\n{title}:\n" + "\n".join(f"• {x}" for x in items)
    return ("📅 Release Planner" + sec("Timeline", r.timeline) + sec("Content plan", r.content_plan)
            + f"\n\nPitch:\n{r.pitch}" + sec("Checklist", r.checklist)
            + sec("Metrics", r.metrics) + f"\n\n{r.note}")

def assistant_desde_texto(texto: str) -> str:
    from .logic import autonomous_assistant
    from .models import AssistantRequest
    if texto.strip().startswith("{"):
        req = _json_req(texto, AssistantRequest)
    else:
        kv = _kv(texto)
        req = AssistantRequest(goal=(__import__("re").search(r"goal\s*=\s*(.+?)(?=,\s*(?:context|constraints|deadline)\s*=|$)", texto).group(1) if "goal=" in texto else kv.get("goal", texto)), context=kv.get("context", "radio, studio and release assets ready"),
                               constraints=kv.get("constraints", "no spoilers, ask before spending or deleting"),
                               deadline=kv.get("deadline", "today"))
    r = autonomous_assistant(req)
    sec = lambda title, items: f"\n{title}:\n" + "\n".join(f"• {x}" for x in items)
    return (f"🤖 POFI Autonomous Assistant\nObjective: {r.objective}" + sec("Plan", r.plan)
            + sec("Delegation", r.delegation) + sec("Memory context", r.memory_context)
            + sec("Checklist", r.checklist) + f"\n\nNext action: {r.next_action}\n\n{r.note}")

def task_desde_texto(texto: str) -> str:
    from .logic import task_agent
    from .models import TaskRequest
    if texto.strip().startswith("{"):
        req = _json_req(texto, TaskRequest)
    else:
        kv = _kv(texto)
        req = TaskRequest(command=(__import__("re").search(r"command\s*=\s*(.+?)(?=,\s*(?:deadline|team)\s*=|$)", texto).group(1) if "command=" in texto else kv.get("command", texto)), deadline=kv.get("deadline", "today"),
                          team=kv.get("team", "POFI specialists"))
    r = task_agent(req)
    sec = lambda title, items: f"\n{title}:\n" + "\n".join(f"• {x}" for x in items)
    return ("✅ POFI Task Agent" + sec("Tasks", r.tasks) + sec("Priorities", r.priorities)
            + sec("Owners", r.owners) + sec("Verification", r.verification)
            + sec("Risks", r.risks) + f"\n\n{r.note}")

def voice_desde_texto(texto: str) -> str:
    from .logic import voice_assistant
    from .models import VoiceRequest
    if texto.strip().startswith("{"):
        req = _json_req(texto, VoiceRequest)
    else:
        kv = _kv(texto)
        req = VoiceRequest(command=(__import__("re").search(r"command\s*=\s*(.+?)(?=,\s*(?:context|confirmed)\s*=|$)", texto).group(1) if "command=" in texto else kv.get("command", texto)), context=kv.get("context", "studio"),
                           confirmed=kv.get("confirmed", "false").lower() in ("true", "yes", "1"))
    r = voice_assistant(req)
    return (f"🎙️ POFI Voice Assistant\nIntent: {r.intent}\nAction: {r.action}\n"
            f"Safety: {r.safety}\nConfirmation required: {'yes' if r.confirmation_required else 'no'}\n"
            f"Spoken reply: {r.spoken_reply}\n\n{r.note}")

def loop_desde_texto(texto: str) -> str:
    from .logic import loop_library
    from .models import LoopRequest
    if texto.strip().startswith("{"):
        req = _json_req(texto, LoopRequest)
    else:
        kv = _kv(texto)
        req = LoopRequest(genre=kv.get("genre", "dubstep"), bpm=float(kv.get("bpm", 140)),
                          key=kv.get("key", "F minor / 4A"), vibe=kv.get("vibe", "acid"),
                          instrument=kv.get("instrument", "drums, bass, synth, fx"),
                          bars=int(kv.get("bars", 4)))
    r = loop_library(req)
    sec = lambda title, items: f"\n{title}:\n" + "\n".join(f"• {x}" for x in items)
    return ("🔁 POFI Loop Library — FREE" + sec("Loop recipes", r.recipes) + sec("How to use", r.usage)
            + sec("File names", r.naming) + sec("Licensing", r.licensing) + f"\n\n{r.note}")

def preset_desde_texto(texto: str) -> str:
    from .logic import preset_pack
    from .models import PresetRequest
    if texto.strip().startswith("{"):
        req = _json_req(texto, PresetRequest)
    else:
        kv = _kv(texto)
        req = PresetRequest(daw=kv.get("daw", "ableton"), genre=kv.get("genre", "dubstep"),
                            preset_type=kv.get("preset_type", kv.get("type", "synth, mix and vocal")),
                            vibe=kv.get("vibe", "acid"))
    r = preset_pack(req)
    sec = lambda title, items: f"\n{title}:\n" + "\n".join(f"• {x}" for x in items)
    return ("🎛️ POFI Preset Pack — FREE" + sec("Presets", r.presets) + sec("Routing", r.routing)
            + sec("Tweaks", r.tweaks) + f"\n\n{r.note}")

def plugin_desde_texto(texto: str) -> str:
    from .logic import plugin_rack
    from .models import PluginRequest
    if texto.strip().startswith("{"):
        req = _json_req(texto, PluginRequest)
    else:
        kv = _kv(texto)
        req = PluginRequest(budget=kv.get("budget", "free"), use=kv.get("use", "mixing, mastering, vocals and DJ production"),
                            daw=kv.get("daw", "ableton"), level=kv.get("level", "producer"))
    r = plugin_rack(req)
    sec = lambda title, items: f"\n{title}:\n" + "\n".join(f"• {x}" for x in items)
    return ("🧩 POFI Plugin Rack — FREE" + sec("Recommendations", r.recommendations)
            + sec("Free alternatives", r.free_alternatives) + sec("Accessories", r.accessories)
            + sec("Buying order", r.buying_order) + f"\n\n{r.note}")

def architecture_desde_texto(texto: str) -> str:
    from .logic import architecture_planner
    from .models import ArchitectureRequest
    if texto.strip().startswith("{"):
        req = _json_req(texto, ArchitectureRequest)
    else:
        kv = _kv(texto)
        req = ArchitectureRequest(space=kv.get("space", "warehouse rave venue"),
            purpose=kv.get("purpose", "DJ stage, dance floor, bar and chill zone"),
            width_m=float(kv.get("width_m", kv.get("width", 30))),
            depth_m=float(kv.get("depth_m", kv.get("depth", 20))),
            capacity=int(kv.get("capacity", 600)), style=kv.get("style", "industrial acid rave"))
    r = architecture_planner(req)
    sec = lambda title, items: f"\n{title}:\n" + "\n".join(f"• {x}" for x in items)
    return ("🏗️ POFI Architecture Planner — FREE\nConcept: " + r.concept
            + sec("Layout", r.layout) + sec("Measurements", r.measurements)
            + sec("Flow", r.flow) + sec("Safety", r.safety) + f"\n\n{r.note}")

def stage_desde_texto(texto: str) -> str:
    from .logic import stage_montage
    from .models import StageRequest
    if texto.strip().startswith("{"):
        req = _json_req(texto, StageRequest)
    else:
        kv = _kv(texto)
        req = StageRequest(event=kv.get("event", "CYCLONE FM warehouse rave"),
            venue=kv.get("venue", "warehouse"), capacity=int(kv.get("capacity", 600)),
            stage_width_m=float(kv.get("stage_width_m", kv.get("stage_width", 8))),
            show=kv.get("show", "DJ, lasers, LED wall, haze"))
    r = stage_montage(req)
    sec = lambda title, items: f"\n{title}:\n" + "\n".join(f"• {x}" for x in items)
    return ("🎪 POFI Stage Montage — FREE" + sec("Rig", r.rig) + sec("Lighting", r.lighting)
            + sec("Sound", r.sound) + sec("Schedule", r.schedule)
            + sec("Safety checklist", r.safety_checklist) + f"\n\n{r.note}")

def blueprint_desde_texto(texto: str) -> str:
    from .logic import blueprint_3d
    from .models import BlueprintRequest
    if texto.strip().startswith("{"):
        req = _json_req(texto, BlueprintRequest)
    else:
        kv = _kv(texto)
        req = BlueprintRequest(project=kv.get("project", "POFI DJ booth and stage"),
            style=kv.get("style", "industrial ultraviolet cyan"),
            width_m=float(kv.get("width_m", kv.get("width", 8))),
            depth_m=float(kv.get("depth_m", kv.get("depth", 5))),
            height_m=float(kv.get("height_m", kv.get("height", 4))),
            tool=kv.get("tool", "Blender"))
    r = blueprint_3d(req)
    sec = lambda title, items: f"\n{title}:\n" + "\n".join(f"• {x}" for x in items)
    return ("📐 POFI 3D Blueprint — FREE" + sec("Views", r.views) + sec("Dimensions", r.dimensions)
            + sec("Materials", r.materials) + sec("Modeling steps", r.modeling_steps)
            + f"\n\nModel prompt:\n{r.model_prompt}" + sec("Export checklist", r.export_checklist)
            + f"\n\n{r.note}")

def unity_desde_texto(texto: str) -> str:
    from .logic import unity_builder
    from .models import UnityRequest
    if texto.strip().startswith("{"):
        req = _json_req(texto, UnityRequest)
    else:
        kv = _kv(texto)
        req = UnityRequest(project=kv.get("project", "POFI virtual rave club"),
            platform=kv.get("platform", "Meta Quest and PC"),
            features=kv.get("features", "DJ booth, crowd, lasers, music sync, avatar"),
            style=kv.get("style", "acid warehouse"))
    r = unity_builder(req)
    sec = lambda title, items: f"\n{title}:\n" + "\n".join(f"• {x}" for x in items)
    return ("🎮 POFI Unity Builder — FREE" + sec("Scene plan", r.scene_plan)
            + sec("Scripts", r.scripts) + sec("XR setup", r.xr_setup)
            + sec("Optimization", r.optimization) + sec("Build checklist", r.build_checklist)
            + f"\n\n{r.note}")

def glasses_desde_texto(texto: str) -> str:
    from .logic import glasses_ar
    from .models import GlassesRequest
    if texto.strip().startswith("{"):
        req = _json_req(texto, GlassesRequest)
    else:
        kv = _kv(texto)
        req = GlassesRequest(experience=kv.get("experience", "CYCLONE FM live AR radio overlay"),
            device=kv.get("device", "Meta glasses"), context=kv.get("context", "rave, DJ set, city walk"),
            interaction=kv.get("interaction", "voice, tap, head movement"))
    r = glasses_ar(req)
    sec = lambda title, items: f"\n{title}:\n" + "\n".join(f"• {x}" for x in items)
    return ("🕶️ POFI Meta Glasses AR — FREE\nConcept: " + r.concept
            + sec("UX flow", r.ux_flow) + sec("Gestures and voice", r.gestures)
            + sec("Prototype steps", r.prototype_steps) + sec("Privacy and safety", r.privacy_safety)
            + f"\n\n{r.note}")

def connector_desde_texto(texto: str) -> str:
    from .logic import connector_hub
    from .models import ConnectorRequest
    if texto.strip().startswith("{"):
        req = _json_req(texto, ConnectorRequest)
    else:
        kv = _kv(texto)
        req = ConnectorRequest(device=kv.get("device", "Android phone"),
            command=kv.get("command", "start the radio show and announce the surprise"),
            target=kv.get("target", "living room TV and studio Mac"),
            network=kv.get("network", "same Wi-Fi, local-first"),
            context=kv.get("context", "CYCLONE FM studio"))
    r = connector_hub(req)
    sec = lambda title, items: f"\n{title}:\n" + "\n".join(f"• {x}" for x in items)
    return ("🔌 POFI Connector Hub — 12 credits\n" + r.summary
            + sec("Protocol route", r.protocol_route) + sec("API plan", r.api_plan)
            + sec("Shortcuts", r.shortcuts) + sec("Integration steps", r.integration_steps)
            + sec("Security", r.security)
            + f"\n\nConfirmation required: {'yes' if r.confirmation_required else 'no'}\n{r.note}")

def _supplement_texto(texto, titulo, funcion):
    from .models import SupplementRequest
    if texto.strip().startswith("{"):
        req = _json_req(texto, SupplementRequest)
    else:
        kv = _kv(texto)
        req = SupplementRequest(goal=kv.get("goal", "build the show faster"),
            genre=kv.get("genre", kv.get("genero", "dubstep")),
            bpm=int(float(kv.get("bpm", 140))), level=kv.get("level", "producer"),
            platform=kv.get("platform", ""))
    r = funcion(req)
    sec = lambda title, items: f"\n{title}:\n" + "\n".join(f"• {x}" for x in items)
    return (f"🧩 {titulo} — 3 credits (half price)\n" + r.summary
            + sec("Presets", r.presets) + sec("Workflow", r.workflow)
            + sec("Automation", r.automation) + sec("Checklist", r.checklist)
            + f"\n\n{r.note}")

def unity_supplement_desde_texto(texto: str) -> str:
    from .logic import unity_supplement
    return _supplement_texto(texto, "POFI Unity Supplement", unity_supplement)

def blender_supplement_desde_texto(texto: str) -> str:
    from .logic import blender_supplement
    return _supplement_texto(texto, "POFI Blender Supplement", blender_supplement)

def fl_studio_supplement_desde_texto(texto: str) -> str:
    from .logic import fl_studio_supplement
    return _supplement_texto(texto, "POFI FL Studio Supplement", fl_studio_supplement)

def logic_pro_supplement_desde_texto(texto: str) -> str:
    from .logic import logic_pro_supplement
    return _supplement_texto(texto, "POFI Logic Pro Supplement", logic_pro_supplement)

def audition_supplement_desde_texto(texto: str) -> str:
    from .logic import audition_supplement
    return _supplement_texto(texto, "POFI Audition Supplement", audition_supplement)

def rekordbox_supplement_desde_texto(texto: str) -> str:
    from .logic import rekordbox_supplement
    return _supplement_texto(texto, "POFI Rekordbox Supplement", rekordbox_supplement)

def virtual_dj_supplement_desde_texto(texto: str) -> str:
    from .logic import virtual_dj_supplement
    return _supplement_texto(texto, "POFI Virtual DJ Supplement", virtual_dj_supplement)

def live_lights_video_supplement_desde_texto(texto: str) -> str:
    from .logic import live_lights_video_supplement
    return _supplement_texto(texto, "POFI Live Lights Video Supplement", live_lights_video_supplement)

def _ui_texto(texto, titulo, precio, funcion):
    from .models import UiRequest
    if texto.strip().startswith("{"):
        req = _json_req(texto, UiRequest)
    else:
        kv = _kv(texto)
        req = UiRequest(product=kv.get("product", "POFI radio and studio app"),
            platform=kv.get("platform", "mobile, TV and desktop"),
            goal=kv.get("goal", "start the show, mix, master and promote fast"),
            style=kv.get("style", "dark ultraviolet cyan, acid rave"),
            audience=kv.get("audience", "DJs, singers, producers and radio hosts"))
    r = funcion(req)
    sec = lambda title, items: f"\n{title}:\n" + "\n".join(f"• {x}" for x in items)
    return (f"🎨 {titulo} — {precio}\n" + r.summary + sec("Layout", r.layout)
            + sec("Components", r.components) + sec("Flow / prompt / handoff", r.flow)
            + sec("Tokens", r.tokens) + sec("Code example", r.code_example)
            + sec("Checklist", r.checklist) + f"\n\n{r.note}")

def ui_designer_desde_texto(texto: str) -> str:
    from .logic import ui_designer
    return _ui_texto(texto, "POFI UI Designer", "FREE", ui_designer)
def ux_flow_desde_texto(texto: str) -> str:
    from .logic import ux_flow
    return _ui_texto(texto, "POFI UX Flow", "3 credits (half price)", ux_flow)
def design_system_desde_texto(texto: str) -> str:
    from .logic import design_system
    return _ui_texto(texto, "POFI Design System", "3 credits (half price)", design_system)
def mobile_ui_desde_texto(texto: str) -> str:
    from .logic import mobile_ui
    return _ui_texto(texto, "POFI Mobile UI", "FREE", mobile_ui)

def _builder_texto(texto, titulo, precio, funcion):
    from .models import BuilderRequest
    if texto.strip().startswith("{"):
        req = _json_req(texto, BuilderRequest)
    else:
        kv = _kv(texto)
        req = BuilderRequest(
            project=kv.get("project", kv.get("product", kv.get("title", "POFI radio and studio platform"))),
            goal=kv.get("goal", "build it fast, local-first and ready to sell"),
            platform=kv.get("platform", kv.get("tool", kv.get("format", "local Mac, web, mobile and TV"))),
            style=kv.get("style", kv.get("vibe", "dark ultraviolet cyan, acid rave")),
            audience=kv.get("audience", "DJs, singers, producers and radio hosts"))
    r = funcion(req)
    sec = lambda title, items: f"\n{title}:\n" + "\n".join(f"• {x}" for x in items)
    return (f"🛠️ {titulo} — {precio}\n" + r.summary + sec("Plan", r.plan)
            + sec("Structure", r.structure) + sec("Steps", r.steps)
            + sec("Specs", r.specs) + sec("Checklist", r.checklist)
            + f"\n\n{r.note}")

def backend_builder_desde_texto(texto: str) -> str:
    from .logic import backend_builder
    return _builder_texto(texto, "POFI Backend Builder", "3 credits", backend_builder)
def monorepo_builder_desde_texto(texto: str) -> str:
    from .logic import monorepo_builder
    return _builder_texto(texto, "POFI Monorepo Builder", "3 credits", monorepo_builder)
def board_3d_creator_desde_texto(texto: str) -> str:
    from .logic import board_3d_creator
    return _builder_texto(texto, "POFI 3D Board Creator", "FREE", board_3d_creator)
def photo_video_desde_texto(texto: str) -> str:
    from .logic import photo_video
    return _builder_texto(texto, "POFI Photo Video", "3 credits", photo_video)
def pdf_video_desde_texto(texto: str) -> str:
    from .logic import pdf_video
    return _builder_texto(texto, "POFI PDF Video", "3 credits", pdf_video)

def board_exploded_video_desde_texto(texto: str) -> str:
    from .logic import board_exploded_video
    return _builder_texto(texto, "POFI Board Exploded Video", "FREE", board_exploded_video)
def neural_network_desde_texto(texto: str) -> str:
    from .logic import neural_network
    return _builder_texto(texto, "POFI Neural Network", "3 credits", neural_network)

def building_architecture_pro_desde_texto(texto: str) -> str:
    from .logic import building_architecture_pro
    return _builder_texto(texto, "POFI Building Architecture Pro", "15 credits", building_architecture_pro)
