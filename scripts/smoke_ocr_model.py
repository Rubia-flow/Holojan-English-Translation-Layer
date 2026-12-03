"""CI smoke test for first-run Japanese OCR model initialization and inference.

This intentionally uses a blank synthetic frame: the check is that RapidOCR can
load/download its configured Japanese model and execute one inference without
requiring a Holojan screenshot or producing a particular recognition result.
"""
from __future__ import annotations

import numpy as np
from rapidocr import RapidOCR


def main() -> None:
    print("Initializing RapidOCR Japanese PP-OCRv4 mobile model...")
    engine = RapidOCR(params={
        "Det.engine_type": "onnxruntime",
        "Rec.engine_type": "onnxruntime",
        "Rec.lang_type": "japan",
        "Rec.model_type": "mobile",
        "Rec.ocr_version": "PP-OCRv4",
    })
    print("Model initialized. Running one synthetic-frame inference...")
    frame = np.zeros((480, 640, 3), dtype=np.uint8)
    result = engine(frame)
    print(f"OCR inference completed; result type: {type(result).__name__}")


if __name__ == "__main__":
    main()
