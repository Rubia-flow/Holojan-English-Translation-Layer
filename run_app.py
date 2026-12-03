"""PyInstaller entry point for the Windows desktop build."""
import sys


if "--smoke-ocr" in sys.argv:
    from holojan_overlay.ocr_smoke import run_ocr_smoke

    print("Running packaged Japanese OCR model initialization and inference...")
    run_ocr_smoke()
    raise SystemExit(0)


from holojan_overlay.main import main

raise SystemExit(main())
