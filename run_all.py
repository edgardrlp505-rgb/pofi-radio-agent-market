"""Run all 47 agents together (Bureau) for the local demo / marketplace."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from uagents import Bureau
from agents.trend_scout_agent import agent as trend
from agents.locutor_agent import agent as locutor
from agents.set_producer_agent import agent as productor
from agents.jingle_hook_agent import agent as jingle
from agents.crowd_reader_agent import agent as crowd
from agents.promo_writer_agent import agent as promo
from agents.mix_doctor_agent import agent as mix
from agents.vocal_chain_agent import agent as vocal
from agents.mastering_coach_agent import agent as master
from agents.daw_automator_agent import agent as daw
from agents.stem_master_agent import agent as stem
from agents.export_pipeline_agent import agent as export
from agents.cover_director_agent import agent as cover
from agents.lyric_hook_agent import agent as lyric
from agents.release_planner_agent import agent as release
from agents.autonomous_assistant_agent import agent as assistant
from agents.task_agent_agent import agent as tasker
from agents.voice_assistant_agent import agent as voice
from agents.loop_library_agent import agent as loops
from agents.preset_pack_agent import agent as presets
from agents.plugin_rack_agent import agent as plugins
from agents.architecture_planner_agent import agent as architecture
from agents.stage_montage_agent import agent as stage
from agents.blueprint_3d_agent import agent as blueprint
from agents.unity_builder_agent import agent as unity
from agents.glasses_ar_agent import agent as glasses
from agents.connector_hub_agent import agent as connector
from agents.unity_supplement_agent import agent as unity_supp
from agents.blender_supplement_agent import agent as blender_supp
from agents.fl_studio_supplement_agent import agent as fl_studio_supp
from agents.logic_pro_supplement_agent import agent as logic_pro_supp
from agents.audition_supplement_agent import agent as audition_supp
from agents.rekordbox_supplement_agent import agent as rekordbox_supp
from agents.virtual_dj_supplement_agent import agent as virtual_dj_supp
from agents.live_lights_video_supplement_agent import agent as live_lights_video_supp
from agents.ui_designer_agent import agent as ui_designer_a
from agents.ux_flow_agent import agent as ux_flow_a
from agents.design_system_agent import agent as design_system_a
from agents.mobile_ui_agent import agent as mobile_ui_a
from agents.backend_builder_agent import agent as backend_builder_a
from agents.monorepo_builder_agent import agent as monorepo_builder_a
from agents.board_3d_creator_agent import agent as board_3d_creator_a
from agents.photo_video_agent import agent as photo_video_a
from agents.pdf_video_agent import agent as pdf_video_a
from agents.board_exploded_video_agent import agent as board_exploded_video_a
from agents.neural_network_agent import agent as neural_network_a
from agents.building_architecture_pro_agent import agent as building_architecture_pro_a

bureau = Bureau(port=8100, endpoint=["http://127.0.0.1:8100/submit"])
for a in (trend, locutor, productor, jingle, crowd, promo, mix, vocal, master, daw, stem, export, cover, lyric, release, assistant, tasker, voice, loops, presets, plugins, architecture, stage, blueprint, unity, glasses, connector, unity_supp, blender_supp, fl_studio_supp, logic_pro_supp, audition_supp, rekordbox_supp, virtual_dj_supp, live_lights_video_supp, ui_designer_a, ux_flow_a, design_system_a, mobile_ui_a, backend_builder_a, monorepo_builder_a, board_3d_creator_a, photo_video_a, pdf_video_a, board_exploded_video_a, neural_network_a, building_architecture_pro_a):
    bureau.add(a)
    print(f"{a.name}: {a.address}")

if __name__ == "__main__":
    bureau.run()
