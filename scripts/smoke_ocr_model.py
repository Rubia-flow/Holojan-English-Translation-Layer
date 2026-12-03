"""CI smoke test for Japanese OCR model loading and a real text inference."""
from __future__ import annotations

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from holojan_overlay.ocr import create_ocr_engine


def make_sample_frame() -> np.ndarray:
    image = Image.new("RGB", (640, 240), "white")
    draw = ImageDraw.Draw(image)
    font = None
    japanese_font = False
    for candidate in (
        r"C:\\Windows\\Fonts\\meiryo.ttc",
        r"C:\\Windows\\Fonts\\msgothic.ttc",
        r"C:\\Windows\\Fonts\\YuGothM.ttc",
    ):
        try:
            font = ImageFont.truetype(candidate, 96)
            japanese_font = True
            break
        except OSError:
            continue
    if font is None:
        font = ImageFont.truetype("arial.ttf", 96)
    draw.text((36, 38), "カン" if japanese_font else "KAN", fill="black", font=font, stroke_width=1)
    return np.asarray(image)


def main() -> None:
    print("Creating the configured Japanese PP-OCRv4 mobile engine...")
    engine = create_ocr_engine()
    print("Running inference on a high-contrast text sample (this triggers model loading)...")
    result = engine(make_sample_frame())
    texts = getattr(result, "txts", None)
    if texts is None or len(texts) == 0:
        raise RuntimeError("OCR inference returned no text; the recognition pipeline was not verified.")
    print(f"OCR model initialization and text recognition succeeded: {list(texts)!r}")


if __name__ == "__main__":
    main()
