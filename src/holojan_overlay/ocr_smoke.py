"""Shared smoke-test image and inference for the configured Japanese OCR engine."""
from __future__ import annotations

import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from .ocr import create_ocr_engine


def make_sample_frame() -> np.ndarray:
    image = Image.new("RGB", (640, 240), "white")
    draw = ImageDraw.Draw(image)
    font = None
    japanese_font = False
    for candidate in (
        "C:/Windows/Fonts/meiryo.ttc",
        "C:/Windows/Fonts/msgothic.ttc",
        "C:/Windows/Fonts/YuGothM.ttc",
    ):
        try:
            font = ImageFont.truetype(candidate, 96)
            japanese_font = True
            break
        except OSError:
            continue
    if font is None:
        font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 96)
    text = "カン" if japanese_font else "KAN"
    draw.text((36, 38), text, fill="black", font=font, stroke_width=1)
    return np.asarray(image)


def run_ocr_smoke() -> list[str]:
    """Load the configured models and require at least one detected text line."""
    engine = create_ocr_engine()
    result = engine(make_sample_frame())
    texts = getattr(result, "txts", None)
    if texts is None or len(texts) == 0:
        raise RuntimeError("OCR inference returned no text; recognition was not verified.")
    recognized = [str(text) for text in texts]
    if sys.stdout is not None:
        print(f"OCR model initialization and text recognition succeeded: {ascii(recognized)}")
    return recognized
