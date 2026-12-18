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
