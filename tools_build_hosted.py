"""Genera hosted/*.py: un solo archivo por agente para pegar en
Agentverse Hosted Agent (sin imports locales). Ejecutar tras cambiar lógica."""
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
# logic/chat importan nombres de models: ya están definidos arriba en el archivo único
for nombre in ("trend_scout_agent", "locutor_agent", "set_producer_agent"):
    agente = limpiar((RAIZ/f"agents/{nombre}.py").read_text())
    agente = agente.replace('if __name__ == "__main__":\n    agent.run()', "")
    contenido = (
        f'"""POFI Radio Agent Market — {nombre} (versión hosted, un solo archivo).\n'
        "Pegar completo en Agentverse > Launch an Agent > Create an Agent (Blank).\n"
        "Sin API keys. Autor: Cyclone / DJ LOPZY (POFI / CYCLONE FM).\n"
        '"""\nimport os\nos.environ.setdefault("POFI_HOSTED", "1")\n\n'
        + "\n\n\n".join([modelos, logica, chat, fabrica, agente]) + "\n"
    )
    destino = RAIZ/"hosted"/f"{nombre}.py"
    destino.write_text(contenido)
    print(destino.name, len(contenido), "bytes")
