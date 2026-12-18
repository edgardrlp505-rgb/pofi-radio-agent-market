"""Run all 3 agents together (Bureau) for the local demo / marketplace."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from uagents import Bureau
from agents.trend_scout_agent import agent as trend
from agents.locutor_agent import agent as locutor
from agents.set_producer_agent import agent as productor

bureau = Bureau(port=8100, endpoint=["http://127.0.0.1:8100/submit"])
for a in (trend, locutor, productor):
    bureau.add(a)
    print(f"{a.name}: {a.address}")

if __name__ == "__main__":
    bureau.run()
