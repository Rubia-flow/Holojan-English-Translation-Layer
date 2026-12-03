from types import SimpleNamespace

from holojan_overlay.ocr import load_glossary, translate_ocr_result


def test_glossary_contains_established_mahjong_terms():
    glossary = load_glossary()
    assert glossary["カン"] == "KAN"
    assert glossary["ロン"] == "RON"
    assert glossary["立直"] == "RIICHI"


def test_ocr_translation_uses_exact_terms_and_confidence_threshold():
    result = SimpleNamespace(
        boxes=[
            [[10, 20], [50, 20], [50, 40], [10, 40]],
            [[60, 20], [90, 20], [90, 40], [60, 40]],
            [[100, 20], [130, 20], [130, 40], [100, 40]],
        ],
        txts=("カン", "ロン", "未知の文字"),
        scores=(0.98, 0.60, 0.99),
    )
    labels = translate_ocr_result(result, {"カン": "KAN", "ロン": "RON"}, 0.75)
    assert len(labels) == 1
    assert labels[0].display == "KAN"
    assert (labels[0].x, labels[0].y, labels[0].width, labels[0].height) == (10, 20, 40, 20)


def test_empty_ocr_result_is_safe():
    assert translate_ocr_result(None, {}) == []


def test_glossary_includes_common_game_ui_and_scoring_terms():
    glossary = load_glossary()
    assert glossary["設定"] == "Settings"
    assert glossary["東風戦"] == "East-only game"
    assert glossary["役満"] == "Yakuman"


def test_numpy_ocr_arrays_are_supported_without_ambiguous_truth_checks():
    import numpy as np

    result = SimpleNamespace(
        boxes=np.array([[[1, 2], [11, 2], [11, 12], [1, 12]]]),
        txts=np.array(["カン"]),
        scores=np.array([0.99]),
    )
    labels = translate_ocr_result(result, {"カン": "KAN"})
    assert [label.display for label in labels] == ["KAN"]
