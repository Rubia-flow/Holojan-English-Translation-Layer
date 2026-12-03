"""Japanese OCR and conservative glossary translation for M2."""
from __future__ import annotations

import json
import sys
from dataclasses import dataclass
from pathlib import Path
from threading import Event

import mss
import numpy as np
from PySide6.QtCore import QThread, Signal


@dataclass(frozen=True)
class TranslationLabel:
    source: str
    display: str
    x: int
    y: int
    width: int
    height: int
    confidence: float


def load_glossary(path: str | Path | None = None) -> dict[str, str]:
    if path is None:
        if getattr(sys, "frozen", False):
            root = Path(sys._MEIPASS)
        else:
            root = Path(__file__).resolve().parents[2]
        path = root / "data" / "glossary" / "mahjong_terms.json"
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    return {
        str(entry["source"]): str(entry["display"])
        for entry in data.get("entries", [])
        if entry.get("match") == "exact" and entry.get("source") and entry.get("display")
    }


def create_ocr_engine():
    """Create the configured Japanese OCR engine; model loading occurs on first inference."""
    from rapidocr import EngineType, ModelType, OCRVersion, RapidOCR

    return RapidOCR(params={
        "Det.engine_type": EngineType.ONNXRUNTIME,
        "Rec.engine_type": EngineType.ONNXRUNTIME,
        "Rec.lang_type": "japan",
        "Rec.model_type": ModelType.MOBILE,
        "Rec.ocr_version": OCRVersion.PPOCRV4,
    })


def translate_ocr_result(result, glossary: dict[str, str], min_confidence: float = 0.75) -> list[TranslationLabel]:
    """Translate only exact, known glossary strings; unknown text is deliberately omitted."""
    if result is None:
        return []
    boxes = getattr(result, "boxes", None)
    texts = getattr(result, "txts", None)
    scores = getattr(result, "scores", None)
    if texts is None:
        texts = ()
    if scores is None:
        scores = ()
    if boxes is None:
        return []
    labels = []
    for box, text, score in zip(boxes, texts, scores):
        source = str(text).strip()
        confidence = float(score)
        display = glossary.get(source)
        if not display or confidence < min_confidence:
            continue
        xs = [float(point[0]) for point in box]
        ys = [float(point[1]) for point in box]
        left, top = int(min(xs)), int(min(ys))
        right, bottom = int(max(xs)), int(max(ys))
        labels.append(TranslationLabel(
            source, display, left, top, max(1, right-left), max(1, bottom-top), confidence
        ))
    return labels


class JapaneseOCRWorker(QThread):
    """Capture and OCR a monitor off the UI thread; emits only glossary-backed labels."""

    labels_ready = Signal(list)
    status = Signal(str)
    error = Signal(str)

    def __init__(self, monitor_index: int, interval_ms: int = 900,
                 min_confidence: float = 0.75, parent=None):
        super().__init__(parent)
        self.monitor_index = monitor_index
        self.interval_ms = max(500, interval_ms)
        self.min_confidence = min(1.0, max(0.0, min_confidence))
        self._stop_event = Event()

    def stop(self):
        self._stop_event.set()
        self.requestInterruption()

    def run(self):
        try:
            # Validate the capture target before spending time downloading/loading models.
            with mss.MSS() as capture:
                if self.monitor_index <= 0 or self.monitor_index >= len(capture.monitors):
                    raise ValueError(f"Monitor {self.monitor_index} is no longer available")
                monitor = capture.monitors[self.monitor_index]
                self.status.emit("Loading Japanese OCR model (first launch may take longer)…")
                engine = create_ocr_engine()
                glossary = load_glossary()
                previous_labels = None
                model_ready = False
                while not self._stop_event.is_set() and not self.isInterruptionRequested():
                    shot = capture.grab(monitor)
                    frame = np.frombuffer(shot.rgb, dtype=np.uint8).reshape(
                        shot.height, shot.width, 3
                    )[:, :, ::-1].copy()
                    result = engine(frame)
                    if not model_ready:
                        self.status.emit("Japanese OCR ready · glossary-only translation")
                        model_ready = True
                    labels = translate_ocr_result(result, glossary, self.min_confidence)
                    # Avoid repainting the overlay when recognized content has not changed.
                    # Emit an empty list once when labels disappear so stale text is cleared.
                    if labels != previous_labels:
                        self.labels_ready.emit(labels)
                        previous_labels = labels
                    self.msleep(self.interval_ms)
        except Exception as exc:
            self.error.emit(str(exc))
