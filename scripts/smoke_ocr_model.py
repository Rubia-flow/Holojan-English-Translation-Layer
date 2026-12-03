"""CI smoke test for Japanese OCR model loading and text recognition."""
from holojan_overlay.ocr_smoke import run_ocr_smoke


if __name__ == "__main__":
    print("Running Japanese OCR model initialization and inference smoke test...")
    run_ocr_smoke()
