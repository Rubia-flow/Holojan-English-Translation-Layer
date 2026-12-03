"""PyInstaller entry point for the Windows desktop build."""
import os
import sys


if "--smoke-ocr" in sys.argv:
    # Windowed PyInstaller builds have no console; provide safe streams for library logging.
    sys.stdout = open(os.devnull, "w", encoding="utf-8")
    sys.stderr = open(os.devnull, "w", encoding="utf-8")
    from holojan_overlay.ocr_smoke import run_ocr_smoke

    run_ocr_smoke()
    raise SystemExit(0)


from holojan_overlay.main import main

raise SystemExit(main())
