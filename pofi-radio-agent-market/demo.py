"""60-second demo: the 3 agents chained as in the final project.

Trend Scout (signals) -> Set Producer (order) -> Locutor (hosting
without revealing the surprise). No network, no API keys.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from pofi_radio.chat import locutor_desde_texto, set_desde_texto, trend_desde_texto

print("=" * 70)
print("1) TREND SCOUT")
print(trend_desde_texto("acid dubstep in San Francisco, 60 minute set"))
print("=" * 70)
print("2) SET PRODUCER")
print(set_desde_texto(
    "Acid Intro, 140, 5, 8A, 210\n"
    "Lemon Juice, 142, 7, 8A, 195\n"
    "Dry Hit, 145, 9, 9A, 180\n"
    "Guarded Surprise, 150, 10, 8A, 200\n"
    "Melodic Breather, 138, 6, 8B, 220"))
print("=" * 70)
print("3) LOCUTOR (the surprise is NOT revealed)")
print(locutor_desde_texto(
    "context=CYCLONE FM live, vibe=acid, energy=9, city=San Francisco"))
