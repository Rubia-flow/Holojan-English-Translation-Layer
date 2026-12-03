import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def load_json(relative_path: str):
    return json.loads((ROOT / relative_path).read_text(encoding="utf-8"))


def test_established_mahjong_terms_are_preserved():
    data = load_json("data/glossary/mahjong_terms.json")
    actual = {entry["source"]: entry["display"] for entry in data["entries"]}
    established = {
        "カン": "KAN", "ロン": "RON", "チー": "CHI", "ポン": "PON",
        "ツモ": "TSUMO", "立直": "RIICHI", "聴牌": "TENPAI", "ドラ": "DORA",
    }
    assert {source: actual.get(source) for source in established} == established


def test_tile_markers_follow_requested_convention():
    data = load_json("data/glossary/tile_markers.json")
    assert data["placement"] == "top_right"
    assert data["preserve_original_tile_art"] is True
    for suit in ("manzu", "souzu", "pinzu"):
        assert list(data["suits"][suit]["markers"].values()) == [str(i) for i in range(1, 10)]
    assert data["honors"] == {
        "east": "E", "south": "S", "west": "W", "north": "N",
        "white_dragon": "WH", "green_dragon": "GR", "red_dragon": "RD",
    }
