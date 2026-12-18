"""Demo de 60 segundos: los 3 agentes encadenados como en el proyecto final.

Trend Scout (señales) -> Set Producer (orden) -> Locutor (presentación
sin revelar la sorpresa). Sin red, sin API keys.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pofi_radio.chat import locutor_desde_texto, set_desde_texto, trend_desde_texto

print("=" * 70)
print("1) TREND SCOUT")
print(trend_desde_texto("dubstep ácido en San Francisco, set de 60 minutos"))
print("=" * 70)
print("2) SET PRODUCER")
print(set_desde_texto(
    "Intro Ácido, 140, 5, 8A, 210\n"
    "Juguito de Limón, 142, 7, 8A, 195\n"
    "Golpe Seco, 145, 9, 9A, 180\n"
    "Sorpresa Guardada, 150, 10, 8A, 200\n"
    "Respiro Melódico, 138, 6, 8B, 220"))
print("=" * 70)
print("3) LOCUTOR (la sorpresa NO se revela)")
print(locutor_desde_texto(
    "contexto=CYCLONE FM en vivo, vibe=ácido, energia=9, ciudad=San Francisco"))
