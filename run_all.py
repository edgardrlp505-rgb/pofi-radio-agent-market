"""Run all 6 agents together (Bureau) for the local demo / marketplace."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from uagents import Bureau
from agents.trend_scout_agent import agent as trend
from agents.locutor_agent import agent as locutor
from agents.set_producer_agent import agent as productor
from agents.jingle_hook_agent import agent as jingle
from agents.crowd_reader_agent import agent as crowd
from agents.promo_writer_agent import agent as promo

bureau = Bureau(port=8100, endpoint=["http://127.0.0.1:8100/submit"])
for a in (trend, locutor, productor, jingle, crowd, promo):
    bureau.add(a)
    print(f"{a.name}: {a.address}")

if __name__ == "__main__":
    bureau.run()
