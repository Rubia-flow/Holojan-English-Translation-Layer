"""PyInstaller entry point for the Windows desktop build."""
import sys


if "--smoke-ocr" in sys.argv:
    import numpy as np

    from holojan_overlay.ocr import create_ocr_engine

    print("Initializing bundled Japanese OCR engine...")
    engine = create_ocr_engine()
    result = engine(np.zeros((480, 640, 3), dtype=np.uint8))
    print(f"Packaged OCR inference completed: {type(result).__name__}")
    raise SystemExit(0)


from holojan_overlay.main import main

raise SystemExit(main())
