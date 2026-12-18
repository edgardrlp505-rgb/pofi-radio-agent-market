"""Real tests for logic, chat and construction of the 3 agents."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from pofi_radio.chat import locutor_desde_texto, set_desde_texto, trend_desde_texto
from pofi_radio.logic import locutor, set_producer, trend_scout
from pofi_radio.models import LocutorRequest, SetRequest, Track, TrendRequest


def test_trend_scout_dubstep_sf():
    r = trend_scout(TrendRequest(genero="dubstep", ciudad="San Francisco",
                                 vibe="ácido", minutos=60))
    assert r.bpm_recomendado == "138-150"
    assert len(r.senales) >= 4 and any("San Francisco" in s for s in r.senales)
    assert len(r.arco_de_energia) == 4
    assert "sin datos en vivo" in r.nota  # honesty: it never invents trends


def test_trend_determinista():
    a = trend_scout(TrendRequest(genero="uk garage", ciudad="Madrid", vibe="oscuro"))
    b = trend_scout(TrendRequest(genero="uk garage", ciudad="Madrid", vibe="oscuro"))
    assert a == b


def test_locutor_nunca_revela_sorpresa():
    r = locutor(LocutorRequest(contexto="CYCLONE FM en vivo", vibe="ácido",
                               energia=9, artista_sorpresa="Skrillex",
                               tema_sorpresa="Bangarang"))
    assert "skrillex" not in r.locucion.lower()
    assert "bangarang" not in r.locucion.lower()
    assert r.sorpresa_protegida is True
    assert r.duracion_estimada_seg >= 4


def test_set_producer_ordena_y_avisa():
    tracks = [
        Track(nombre="Pico Ácido", bpm=150, energia=10, clave="2B"),
        Track(nombre="Intro", bpm=140, energia=5, clave="8A"),
        Track(nombre="Golpe", bpm=142, energia=8, clave="8A"),
        Track(nombre="Groove", bpm=141, energia=7, clave="9A"),
    ]
    r = set_producer(SetRequest(tracks=tracks, energia_inicial=5, energia_pico=10))
    assert r.orden[0] == "Intro"            # opens gently, does not burn the peak
    assert set(r.orden) == {t.nombre for t in tracks}
    assert len(r.transiciones) == 3
    assert r.duracion_total_min > 0


def test_chat_texto_libre():
    assert "Trend Scout" in trend_desde_texto("dubstep ácido en San Francisco")
    assert "Locución" in locutor_desde_texto("locución ácida energía=9")
    salida = set_desde_texto("Intro, 140, 5, 8A\nGolpe, 142, 9, 8A")
    assert "Orden del set" in salida and "Intro" in salida


def test_chat_json():
    salida = trend_desde_texto('{"genero":"trap","ciudad":"Miami","vibe":"pesado","minutos":45}')
    assert "trap" in salida and "Miami" in salida


def test_tres_agentes_se_construyen_con_chat_protocol():
    from agents.locutor_agent import agent as a2
    from agents.set_producer_agent import agent as a3
    from agents.trend_scout_agent import agent as a1
    for agente in (a1, a2, a3):
        assert agente.address.startswith("agent1")
        # chat protocol + structured protocol included
        assert len(agente.protocols) >= 2, agente.name
