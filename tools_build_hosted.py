"""Generate hosted/*.py: one single file per agent to paste into an
Agentverse Hosted Agent (no local imports). Run after changing logic."""
import pathlib, re
RAIZ = pathlib.Path(__file__).parent

def limpiar(texto: str) -> str:
    texto = re.sub(r'\A\s*"""[\s\S]*?"""', "", texto, count=1)
    texto = re.sub(r"from __future__ import annotations\n", "", texto)
    texto = re.sub(r"from \.[\w.]* import \([\s\S]*?\)\n", "", texto)
    texto = re.sub(r"from \.[\w.]* import [^\n]*\n", "", texto)
    lineas = []
    for linea in texto.splitlines():
        if re.match(r"\s*(from \.|from pofi_radio|import sys|sys\.path)", linea):
            continue
        lineas.append(linea)
    return "\n".join(lineas).strip()

modelos = limpiar((RAIZ/"pofi_radio/models.py").read_text())
logica = limpiar((RAIZ/"pofi_radio/logic.py").read_text())
chat = limpiar((RAIZ/"pofi_radio/chat.py").read_text())
fabrica = limpiar((RAIZ/"pofi_radio/factory.py").read_text())
# logic/chat import names from models: already defined above in the single file
for nombre in ("trend_scout_agent", "locutor_agent", "set_producer_agent", "jingle_hook_agent", "crowd_reader_agent", "promo_writer_agent", "mix_doctor_agent", "vocal_chain_agent", "mastering_coach_agent", "daw_automator_agent", "stem_master_agent", "export_pipeline_agent", "cover_director_agent", "lyric_hook_agent", "release_planner_agent", "autonomous_assistant_agent", "task_agent_agent", "voice_assistant_agent", "loop_library_agent", "preset_pack_agent", "plugin_rack_agent", "architecture_planner_agent", "stage_montage_agent", "blueprint_3d_agent", "unity_builder_agent", "glasses_ar_agent", "connector_hub_agent", "unity_supplement_agent", "blender_supplement_agent", "fl_studio_supplement_agent", "logic_pro_supplement_agent", "audition_supplement_agent", "rekordbox_supplement_agent", "virtual_dj_supplement_agent", "live_lights_video_supplement_agent"):
    agente = limpiar((RAIZ/f"agents/{nombre}.py").read_text())
    agente = agente.replace('if __name__ == "__main__":\n    agent.run()', "")
    contenido = (
        f'"""POFI Radio Agent Market — {nombre} (hosted version, single file).\n'
        "Paste the whole file into Agentverse > Launch an Agent > Create an Agent (Blank).\n"
        "No API keys. By Cyclone / DJ LOPZY (POFI / CYCLONE FM).\n"
        '"""\nimport os\nos.environ.setdefault("POFI_HOSTED", "1")\n\n'
        + "\n\n\n".join([modelos, logica, chat, fabrica, agente]) + "\n"
    )
    destino = RAIZ/"hosted"/f"{nombre}.py"
    destino.write_text(contenido)
    print(destino.name, len(contenido), "bytes")
