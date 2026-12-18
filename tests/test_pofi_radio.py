"""Real tests for logic, chat and construction of the 3 agents."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pofi_radio.chat import locutor_desde_texto, set_desde_texto, trend_desde_texto
from pofi_radio.logic import locutor, set_producer, trend_scout
from pofi_radio.models import LocutorRequest, SetRequest, Track, TrendRequest


def test_trend_scout_dubstep_sf():
    r = trend_scout(TrendRequest(genero="dubstep", ciudad="San Francisco",
                                 vibe="acid", minutos=60))
    assert r.bpm_recomendado == "138-150"
    assert len(r.senales) >= 4 and any("San Francisco" in s for s in r.senales)
    assert len(r.arco_de_energia) == 4
    assert "no live data" in r.nota  # honesty: it never invents trends


def test_trend_determinista():
    a = trend_scout(TrendRequest(genero="uk garage", ciudad="Madrid", vibe="dark"))
    b = trend_scout(TrendRequest(genero="uk garage", ciudad="Madrid", vibe="dark"))
    assert a == b


def test_locutor_nunca_revela_sorpresa():
    r = locutor(LocutorRequest(contexto="CYCLONE FM live", vibe="acid",
                               energia=9, artista_sorpresa="Skrillex",
                               tema_sorpresa="Bangarang"))
    assert "skrillex" not in r.locucion.lower()
    assert "bangarang" not in r.locucion.lower()
    assert r.sorpresa_protegida is True
    assert r.duracion_estimada_seg >= 4


def test_set_producer_ordena_y_avisa():
    tracks = [
        Track(nombre="Acid Peak", bpm=150, energia=10, clave="2B"),
        Track(nombre="Intro", bpm=140, energia=5, clave="8A"),
        Track(nombre="Dry Hit", bpm=142, energia=8, clave="8A"),
        Track(nombre="Groove", bpm=141, energia=7, clave="9A"),
    ]
    r = set_producer(SetRequest(tracks=tracks, energia_inicial=5, energia_pico=10))
    assert r.orden[0] == "Intro"            # opens gently, does not burn the peak
    assert set(r.orden) == {t.nombre for t in tracks}
    assert len(r.transiciones) == 3
    assert r.duracion_total_min > 0


def test_chat_texto_libre():
    trend = trend_desde_texto("acid dubstep in San Francisco, 60 minute set")
    assert "Trend Scout" in trend and "Booth signals" in trend
    host = locutor_desde_texto(
        "context=CYCLONE FM live, vibe=acid, energy=9, city=San Francisco")
    assert "Host script" in host and "surprise protected: yes" in host
    # legacy Spanish keys still work, answer stays English
    assert "Host script" in locutor_desde_texto(
        "contexto=CYCLONE FM en vivo, vibe=ácido, energia=9, ciudad=San Francisco")
    salida = set_desde_texto("Intro, 140, 5, 8A\nDry Hit, 142, 9, 8A")
    assert "Set order" in salida and "Transitions" in salida and "Intro" in salida


def test_chat_json():
    salida = trend_desde_texto(
        '{"genre":"trap","city":"Miami","vibe":"heavy","minutes":45}')
    assert "trap" in salida and "Miami" in salida and "Booth signals" in salida
    legacy = trend_desde_texto(
        '{"genero":"trap","ciudad":"Miami","vibe":"pesado","minutos":45}')
    assert "heavy vibe" in legacy


def test_tres_agentes_se_construyen_con_chat_protocol():
    from agents.locutor_agent import agent as a2
    from agents.set_producer_agent import agent as a3
    from agents.trend_scout_agent import agent as a1
    for agente in (a1, a2, a3):
        assert agente.address.startswith("agent1")
        # chat protocol + structured protocol included
        assert len(agente.protocols) >= 2, agente.name


def test_new_agents_logic_and_chat():
    from pofi_radio.chat import crowd_desde_texto, jingle_desde_texto, promo_desde_texto
    from pofi_radio.logic import crowd_reader, jingle_hook, promo_writer
    from pofi_radio.models import CrowdRequest, JingleRequest, PromoRequest
    j = jingle_hook(JingleRequest(surprise_artist="Skrillex", surprise_track="Bangarang"))
    assert j.surprise_protected and "skrillex" not in (j.hook + j.slogan).lower()
    c = crowd_reader(CrowdRequest(crowd_size=600, energy=7))
    assert "hot" in c.crowd_state and c.next_move
    pr = promo_writer(PromoRequest(surprise_artist="Skrillex"))
    assert pr.surprise_protected and "skrillex" not in pr.promo_copy.lower()
    assert "Jingle Hook" in jingle_desde_texto("brand=CYCLONE FM, vibe=acid, genre=dubstep, city=San Francisco")
    assert "Crowd Reader" in crowd_desde_texto("crowd_size=600, energy=7, time=midnight, vibe=acid, genre=dubstep")
    assert "Promo Writer" in promo_desde_texto("event=CYCLONE FM live, city=San Francisco, genre=dubstep, vibe=acid, date=tonight")


def test_new_agents_construct():
    from agents.crowd_reader_agent import agent as a5
    from agents.jingle_hook_agent import agent as a4
    from agents.promo_writer_agent import agent as a6
    for agente in (a4, a5, a6):
        assert agente.address.startswith("agent1")
        assert len(agente.protocols) >= 2


def test_audio_agents_logic_and_chat():
    from pofi_radio.chat import master_desde_texto, mix_desde_texto, vocal_desde_texto
    from pofi_radio.logic import mastering_coach, mix_doctor, vocal_chain
    from pofi_radio.models import MasterRequest, MixRequest, VocalRequest
    m = mix_doctor(MixRequest(genre="dubstep", problems="muddy low end, kick and bass clash, vocal buried", bpm=140))
    assert any("250-400 Hz" in x for x in m.eq_steps)
    assert any("Sidechain" in x and "107 ms" in x for x in m.sidechain_steps)
    assert "does not edit" in m.note
    v = vocal_chain(VocalRequest(style="rapper", genre="trap", problem="harsh sibilance"))
    assert any("De-esser" in x and "5-8 kHz" in x for x in v.chain)
    assert any("Ad-lib" in x for x in v.chain)
    ma = mastering_coach(MasterRequest(platform="spotify", current_lufs=-7, true_peak_db=-0.2))
    assert "-14 LUFS" in ma.target_lufs and ma.true_peak_ceiling == "-1.0 dBTP"
    assert len(ma.warnings) >= 2
    assert "Mix Doctor" in mix_desde_texto("genre=dubstep, problems=muddy kick bass clash, bpm=140")
    assert "Vocal Chain" in vocal_desde_texto("style=singer, genre=pop, problem=harsh sibilance")
    assert "Mastering Coach" in master_desde_texto("genre=dubstep, platform=apple, current_lufs=-12, true_peak_db=-1")


def test_audio_agents_construct():
    from agents.mastering_coach_agent import agent as a9
    from agents.mix_doctor_agent import agent as a7
    from agents.vocal_chain_agent import agent as a8
    for agente in (a7, a8, a9):
        assert agente.address.startswith("agent1")
        assert len(agente.protocols) >= 2



def test_production_agents_logic_and_chat():
    from pofi_radio.chat import daw_desde_texto, export_desde_texto, stem_desde_texto
    from pofi_radio.logic import daw_automator, export_pipeline, stem_master
    from pofi_radio.models import DawRequest, ExportRequest, StemRequest
    for daw in ("fl studio", "ableton", "logic pro"):
        d = daw_automator(DawRequest(daw=daw, goal="vocal recording template with sidechain and export stems"))
        assert d.template and d.routing_steps and d.macros_shortcuts
        assert "does not control" in d.note
    assert daw_automator(DawRequest(daw="fl studio")).daw == "FL Studio"
    assert daw_automator(DawRequest(daw="logic pro")).daw == "Logic Pro"
    s = stem_master(StemRequest(stems="drums+bass+vocals+synths+fx", platform="spotify", current_lufs=-7))
    assert len(s.stem_balance) == 5 and "-14 LUFS" in s.loudness_target
    assert s.warnings and "does not process" in s.note
    e = export_pipeline(ExportRequest(artist="DJ LOPZY", title="Lemon Juice", version="v2"))
    assert any("DJ_LOPZY_-_Lemon_Juice_v2_MASTER" in x for x in e.file_names)
    assert e.metadata and e.folder_structure and "does not export" in e.note
    assert "DAW Automator" in daw_desde_texto("daw=ableton, goal=vocal template sidechain export stems, genre=dubstep")
    assert "Stem Master" in stem_desde_texto("genre=dubstep, stems=drums+bass+vocals+fx, platform=spotify, current_lufs=-11")
    assert "Export Pipeline" in export_desde_texto("artist=DJ LOPZY, title=Lemon Juice, version=v1, genre=dubstep")


def test_production_agents_construct():
    from agents.daw_automator_agent import agent as a10
    from agents.export_pipeline_agent import agent as a12
    from agents.stem_master_agent import agent as a11
    for agente in (a10, a11, a12):
        assert agente.address.startswith("agent1")
        assert len(agente.protocols) >= 2


def test_artistic_agents_logic_and_chat():
    from pofi_radio.chat import cover_desde_texto, lyric_desde_texto, release_desde_texto
    from pofi_radio.logic import cover_director, lyric_hook, release_planner
    from pofi_radio.models import CoverRequest, LyricRequest, ReleaseRequest
    c = cover_director(CoverRequest(artist="DJ LOPZY", title="Lemon Juice", genre="dubstep", vibe="acid"))
    assert "3000x3000" in " ".join(c.formats) and "does not generate" in c.note
    assert "no text" in c.image_prompt and c.typography and c.color_palette
    for style in ("singer", "rapper", "dj chant"):
        ly = lyric_hook(LyricRequest(style=style, theme="lemon juice for your ears", bpm=140))
        assert len(ly.hook_lines) == 4 and ly.structure and ly.rhyme_scheme
    assert "Call-and-response" in lyric_hook(LyricRequest(style="dj chant")).rhyme_scheme
    r14 = release_planner(ReleaseRequest(days=14))
    r30 = release_planner(ReleaseRequest(days=30))
    assert r14.timeline[0].startswith("Day -14") and r30.timeline[0].startswith("Day -30")
    assert "does not distribute" in r30.note and r30.pitch
    assert "Cover Director" in cover_desde_texto("artist=DJ LOPZY, title=Lemon Juice, genre=dubstep, vibe=acid")
    assert "Lyric Hook" in lyric_desde_texto("theme=lemon juice for your ears, style=singer, genre=dubstep, mood=acid, bpm=140")
    assert "Release Planner" in release_desde_texto("artist=DJ LOPZY, title=Lemon Juice, genre=dubstep, days=30")


def test_artistic_agents_construct():
    from agents.cover_director_agent import agent as a13
    from agents.lyric_hook_agent import agent as a14
    from agents.release_planner_agent import agent as a15
    for agente in (a13, a14, a15):
        assert agente.address.startswith("agent1")
        assert len(agente.protocols) >= 2

def test_autonomous_assistant_agents_logic_and_chat():
    from pofi_radio.chat import assistant_desde_texto, task_desde_texto, voice_desde_texto
    from pofi_radio.logic import autonomous_assistant, task_agent, voice_assistant
    from pofi_radio.models import AssistantRequest, TaskRequest, VoiceRequest
    a = autonomous_assistant(AssistantRequest(goal="launch the radio show, master the track and promote the release"))
    assert any("POFI Locutor" in x for x in a.delegation)
    assert any("Mastering Coach" in x for x in a.delegation)
    assert a.next_action and "does not control real devices" in a.note
    t = task_agent(TaskRequest(command="prepare the show, mix the vocal and promote the release"))
    assert len(t.tasks) == 3 and len(t.owners) == 3 and t.verification
    v = voice_assistant(VoiceRequest(command="start the radio show and announce the surprise"))
    assert v.intent == "radio_show_control" and not v.confirmation_required
    s = voice_assistant(VoiceRequest(command="delete the files and pay the invoice"))
    assert s.confirmation_required and "STOP" in s.action
    assert "Autonomous Assistant" in assistant_desde_texto("goal=launch radio show and release promo, deadline=today")
    assert "Task Agent" in task_desde_texto("command=prepare show and promote release, deadline=today")
    assert "Voice Assistant" in voice_desde_texto("command=start the radio show, context=studio")

def test_autonomous_assistant_agents_construct():
    from agents.autonomous_assistant_agent import agent as a16
    from agents.task_agent_agent import agent as a17
    from agents.voice_assistant_agent import agent as a18
    for agente in (a16, a17, a18):
        assert agente.address.startswith("agent1")
        assert len(agente.protocols) >= 2

def test_free_gift_agents_logic_and_chat():
    from pofi_radio.chat import loop_desde_texto, plugin_desde_texto, preset_desde_texto
    from pofi_radio.logic import loop_library, plugin_rack, preset_pack
    from pofi_radio.models import LoopRequest, PluginRequest, PresetRequest
    lo = loop_library(LoopRequest(genre="dubstep", bpm=140, key="F minor / 4A", bars=4))
    assert len(lo.recipes) == 5 and "no copyrighted audio" in " ".join(lo.licensing)
    assert "does not deliver audio" in lo.note
    pr = preset_pack(PresetRequest(daw="ableton", genre="dubstep"))
    assert len(pr.presets) == 6 and "Ableton Live" in pr.routing[0]
    assert "does not download" in pr.note
    pl = plugin_rack(PluginRequest(budget="free"))
    assert pl.free_alternatives and pl.accessories and pl.buying_order
    assert "does not download" in pl.note
    assert "Loop Library" in loop_desde_texto("genre=dubstep, bpm=140, key=F minor, bars=4")
    assert "Preset Pack" in preset_desde_texto("daw=ableton, genre=dubstep, vibe=acid")
    assert "Plugin Rack" in plugin_desde_texto("budget=free, daw=ableton, level=producer")

def test_free_gift_agents_construct():
    from agents.loop_library_agent import agent as a19
    from agents.plugin_rack_agent import agent as a21
    from agents.preset_pack_agent import agent as a20
    for agente in (a19, a20, a21):
        assert agente.address.startswith("agent1")
        assert len(agente.protocols) >= 2

def test_free_architecture_agents_logic_and_chat():
    from pofi_radio.chat import (architecture_desde_texto, blueprint_desde_texto,
        glasses_desde_texto, stage_desde_texto, unity_desde_texto)
    from pofi_radio.logic import (architecture_planner, blueprint_3d, glasses_ar,
        stage_montage, unity_builder)
    from pofi_radio.models import (ArchitectureRequest, BlueprintRequest,
        GlassesRequest, StageRequest, UnityRequest)
    a = architecture_planner(ArchitectureRequest(width_m=30, depth_m=20, capacity=600))
    assert "600 m2" in " ".join(a.measurements) and "licensed architect" in a.note
    s = stage_montage(StageRequest(capacity=600, stage_width_m=8))
    assert s.rig and s.lighting and s.sound and "qualified professionals" in s.note
    b = blueprint_3d(BlueprintRequest(width_m=8, depth_m=5, height_m=4, tool="Blender"))
    assert "8 m wide x 5 m deep x 4 m high" in " ".join(b.dimensions)
    assert "does not render" in b.note and b.model_prompt
    u = unity_builder(UnityRequest(platform="Meta Quest and PC"))
    assert any("BpmClock.cs" in x for x in u.scripts) and "does not build" in u.note
    g = glasses_ar(GlassesRequest(device="Meta glasses"))
    assert g.ux_flow and g.gestures and "does not deploy" in g.note
    assert "Architecture Planner" in architecture_desde_texto("space=warehouse rave venue, width_m=30, depth_m=20, capacity=600")
    assert "Stage Montage" in stage_desde_texto("event=CYCLONE FM warehouse rave, capacity=600, stage_width_m=8")
    assert "3D Blueprint" in blueprint_desde_texto("project=POFI DJ booth, width_m=8, depth_m=5, height_m=4, tool=Blender")
    assert "Unity Builder" in unity_desde_texto("project=POFI virtual rave club, platform=Meta Quest and PC")
    assert "Meta Glasses AR" in glasses_desde_texto("experience=CYCLONE FM live AR overlay, device=Meta glasses")

def test_free_architecture_agents_construct():
    from agents.architecture_planner_agent import agent as a22
    from agents.blueprint_3d_agent import agent as a24
    from agents.glasses_ar_agent import agent as a26
    from agents.stage_montage_agent import agent as a23
    from agents.unity_builder_agent import agent as a25
    for agente in (a22, a23, a24, a25, a26):
        assert agente.address.startswith("agent1")
        assert len(agente.protocols) >= 2

def test_connector_hub_logic_and_chat():
    from pofi_radio.chat import connector_desde_texto
    from pofi_radio.logic import connector_hub
    from pofi_radio.models import ConnectorRequest
    r = connector_hub(ConnectorRequest(device="Android phone", command="start the radio show",
        target="Roku TV, Samsung Tizen, Windows PC, ChromeOS laptop, Linux box, iOS tablet, macOS studio"))
    joined = " ".join(r.protocol_route)
    for name in ("Android","iOS","Linux","macOS","Tizen","Roku","Windows","ChromeOS"):
        assert name in joined
    assert r.api_plan and r.shortcuts and r.integration_steps and r.security
    assert r.confirmation_required is False
    assert "does not control real devices" in r.note
    s = connector_hub(ConnectorRequest(command="delete files and pay invoice"))
    assert s.confirmation_required is True and "explicit owner confirmation" in s.note
    assert "Connector Hub" in connector_desde_texto("device=Android phone, command=start the radio show, target=Roku TV and macOS studio")

def test_connector_hub_agent_constructs():
    from agents.connector_hub_agent import agent
    assert agent.address.startswith("agent1")
    assert len(agent.protocols) >= 2

def test_supplement_agents_logic_and_chat():
    from pofi_radio.chat import (audition_supplement_desde_texto, blender_supplement_desde_texto,
        fl_studio_supplement_desde_texto, live_lights_video_supplement_desde_texto,
        logic_pro_supplement_desde_texto, rekordbox_supplement_desde_texto,
        unity_supplement_desde_texto, virtual_dj_supplement_desde_texto)
    from pofi_radio.logic import (audition_supplement, blender_supplement, fl_studio_supplement,
        live_lights_video_supplement, logic_pro_supplement, rekordbox_supplement,
        unity_supplement, virtual_dj_supplement)
    from pofi_radio.models import SupplementRequest
    funcs = [unity_supplement, blender_supplement, fl_studio_supplement, logic_pro_supplement,
             audition_supplement, rekordbox_supplement, virtual_dj_supplement, live_lights_video_supplement]
    for fn in funcs:
        r = fn(SupplementRequest(goal="test show", genre="dubstep", bpm=140))
        assert r.presets and r.workflow and r.automation and r.checklist
        assert "3 credits" in r.summary and "429 ms" in r.summary
        assert "does not install binary plugins" in r.note
    assert "DMX" in " ".join(live_lights_video_supplement(SupplementRequest()).presets)
    chats = [unity_supplement_desde_texto, blender_supplement_desde_texto, fl_studio_supplement_desde_texto,
             logic_pro_supplement_desde_texto, audition_supplement_desde_texto, rekordbox_supplement_desde_texto,
             virtual_dj_supplement_desde_texto, live_lights_video_supplement_desde_texto]
    for chat in chats:
        out = chat("goal=test show, genre=dubstep, bpm=140, level=producer")
        assert "3 credits (half price)" in out and "Presets" in out

def test_supplement_agents_construct():
    from agents.audition_supplement_agent import agent as a32
    from agents.blender_supplement_agent import agent as a29
    from agents.fl_studio_supplement_agent import agent as a30
    from agents.live_lights_video_supplement_agent import agent as a35
    from agents.logic_pro_supplement_agent import agent as a31
    from agents.rekordbox_supplement_agent import agent as a33
    from agents.unity_supplement_agent import agent as a28
    from agents.virtual_dj_supplement_agent import agent as a34
    for agente in (a28,a29,a30,a31,a32,a33,a34,a35):
        assert agente.address.startswith("agent1")
        assert len(agente.protocols) >= 2

def test_ui_agents_logic_and_chat():
    from pofi_radio.chat import (design_system_desde_texto, mobile_ui_desde_texto,
        ui_designer_desde_texto, ux_flow_desde_texto)
    from pofi_radio.logic import design_system, mobile_ui, ui_designer, ux_flow
    from pofi_radio.models import UiRequest
    for fn, price in [(ui_designer,"FREE"),(ux_flow,"3 credits"),(design_system,"3 credits"),(mobile_ui,"FREE")]:
        r=fn(UiRequest())
        assert price in r.summary and r.layout and r.components and r.flow and r.tokens and r.code_example
        assert "does not generate a final image" in r.note
    assert "#0A0A0F" in " ".join(design_system(UiRequest()).tokens)
    assert "FREE" in ui_designer_desde_texto("product=POFI app, platform=mobile")
    assert "3 credits (half price)" in ux_flow_desde_texto("product=POFI app")
    assert "Design System" in design_system_desde_texto("product=POFI app")
    assert "FREE" in mobile_ui_desde_texto("product=POFI app, platform=TV")

def test_ui_agents_construct():
    from agents.design_system_agent import agent as a38
    from agents.mobile_ui_agent import agent as a39
    from agents.ui_designer_agent import agent as a36
    from agents.ux_flow_agent import agent as a37
    for agente in (a36,a37,a38,a39):
        assert agente.address.startswith("agent1")
        assert len(agente.protocols) >= 2

def test_builder_agents_logic_and_chat():
    from pofi_radio.chat import (backend_builder_desde_texto, board_3d_creator_desde_texto,
        monorepo_builder_desde_texto, pdf_video_desde_texto, photo_video_desde_texto)
    from pofi_radio.logic import backend_builder, board_3d_creator, monorepo_builder, pdf_video, photo_video
    from pofi_radio.models import BuilderRequest
    for fn, price in [(backend_builder,"3 credits"),(monorepo_builder,"3 credits"),(board_3d_creator,"FREE"),(photo_video,"3 credits"),(pdf_video,"3 credits")]:
        r=fn(BuilderRequest())
        assert price in r.summary and r.plan and r.structure and r.steps and r.specs and r.checklist
        assert "does not render a final video/3D model" in r.note
    assert "Placa 23" in " ".join(monorepo_builder(BuilderRequest()).plan)
    assert "central" in " ".join(board_3d_creator(BuilderRequest()).plan).lower()
    assert "FREE" in board_3d_creator_desde_texto("project=POFI board")
    assert "Backend Builder" in backend_builder_desde_texto("project=POFI API")
    assert "PDF Video" in pdf_video_desde_texto("project=Ollama PDF")
    assert "Photo Video" in photo_video_desde_texto("project=rave photo")

def test_builder_agents_construct():
    from agents.backend_builder_agent import agent as a40
    from agents.board_3d_creator_agent import agent as a42
    from agents.monorepo_builder_agent import agent as a41
    from agents.pdf_video_agent import agent as a44
    from agents.photo_video_agent import agent as a43
    for agente in (a40,a41,a42,a43,a44):
        assert agente.address.startswith("agent1")
        assert len(agente.protocols) >= 2


def test_board_neural_agents_logic_and_chat():
    from pofi_radio.chat import board_exploded_video_desde_texto, neural_network_desde_texto
    from pofi_radio.logic import board_exploded_video, neural_network
    from pofi_radio.models import BuilderRequest
    for fn, price in [(board_exploded_video,"FREE"),(neural_network,"3 credits")]:
        r=fn(BuilderRequest())
        assert price in r.summary and r.plan and r.structure and r.steps and r.specs and r.checklist
        assert "does not render a final video/3D model" in r.note
        assert "train a final neural network" in r.note
    assert "exploded" in " ".join(board_exploded_video(BuilderRequest()).plan).lower()
    assert "Zordon" in " ".join(neural_network(BuilderRequest()).structure)
    assert "FREE" in board_exploded_video_desde_texto("project=POFI board")
    assert "Neural Network" in neural_network_desde_texto("project=POFI neural network")

def test_board_neural_agents_construct():
    from agents.board_exploded_video_agent import agent as a45
    from agents.neural_network_agent import agent as a46
    for agente in (a45,a46):
        assert agente.address.startswith("agent1")
        assert len(agente.protocols) >= 2

def test_building_architecture_pro_logic_and_chat():
    from pofi_radio.chat import building_architecture_pro_desde_texto
    from pofi_radio.logic import building_architecture_pro
    from pofi_radio.models import BuilderRequest
    r=building_architecture_pro(BuilderRequest())
    assert "15 credits" in r.summary and r.plan and r.structure and r.steps and r.specs
    assert "Premium" in r.note and "does not construct" in r.note
    assert "floors" in " ".join(r.plan).lower()
    assert "3100" in " ".join(r.structure)
    assert "Building Architecture Pro" in building_architecture_pro_desde_texto("project=POFI Building")

def test_building_architecture_pro_construct():
    from agents.building_architecture_pro_agent import agent as a47
    assert a47.address.startswith("agent1")
    assert len(a47.protocols) >= 2
