# Holojan English Translation Layer

An unofficial Windows desktop overlay for understanding Hololive Mahjong (Holojan) in English while keeping the original game visible and unchanged.

## What the app can do now

The current development build provides the M1 desktop foundation:

- Select and refresh the physical monitor used for Holojan.
- Capture the selected monitor in a background worker and preview the live feed.
- Display a transparent, always-on-top overlay over the selected monitor.
- Run local Japanese OCR in a background worker and display exact glossary-backed English labels over recognized text.
- Use a 38-entry initial glossary for established Mahjong calls, scoring terms and common UI labels; unknown or low-confidence text remains untouched.
- Suppress overlay updates when recognized labels have not changed.
- Show or hide the overlay, toggle mouse click-through, show/hide its test indicator, and adjust opacity.
- Configure the capture interval and retain selected settings between launches.

**Automated verification:** Windows CI passed 22 automated tests, Python syntax checks, real Japanese OCR model initialization and text recognition, Windows executable packaging and startup, packaged OCR inference, and creation/upload of the Windows ZIP artifact. Real Holojan gameplay, physical click-through behavior, and multi-monitor/DPI behavior still require desktop verification. [View the successful Windows workflow](https://github.com/Rubia-flow/Holojan-English-Translation-Layer/actions/runs/47131855119).

## Translation behavior and terminology

The translation layer is designed to preserve Japanese game text and original tile artwork. English labels are drawn separately above the game.

Established Riichi Mahjong terms are preferred over literal translations:

| Japanese | Display term | Meaning |
|---|---|---|
| カン | **KAN** | Declare four identical tiles |
| ロン | **RON** | Win on another player's discard |
| チー | **CHI** | Call a sequence |
| ポン | **PON** | Call a triplet |
| ツモ | **TSUMO** | Win by self-draw |
| 立直 | **RIICHI** | Declare a ready hand |
| 聴牌 | **TENPAI** | One tile away from a winning hand |
| ドラ | **DORA** | Bonus tile |

Unknown or low-confidence text should remain unchanged rather than being guessed. Translation and tile markers are separate features.

## Planned capabilities

- Expand Holojan-specific labels from real screenshots and add configurable recognition regions.
- Mahjong tile recognition with small top-right identity markers: manzu/souzu/pinzu ranks **1–9**, winds **E/S/W/N**, dragons **WH/GR/RD**.
- Layout tracking for changing table states, resolution scaling, and overlap avoidance.
- Performance tuning, diagnostics, and a reliable packaged Windows release.
- Browser/mobile support may be explored later; those platforms need separate capture and overlay implementations.

## Milestones

| Milestone | Goal | Status |
|---|---|---|
| M0 | Repository foundation, glossary and conventions | Complete |
| M1 | Transparent overlay and screen capture | Implemented; CI verified; real-game and multi-display verification pending |
| M2 | Japanese UI OCR and glossary translation layer | Core OCR, 38-entry glossary and unchanged-result suppression implemented; model and packaged inference checks added, pending CI verification |
| M3 | Mahjong tile recognition and corner markers | Planned |
| M4 | Dynamic table layout tracking | Planned |
| M5 | Performance, scaling and reliability | Planned |
| M6 | End-to-end verification and public release | Planned |

## Development setup

Windows, Python 3.11+ (PowerShell):

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
pytest
holojan-overlay
```

The Windows testing package bundles the Japanese PP-OCRv4 recognition model and the packaged OCR inference check verifies it can load locally. No model download should be needed on first OCR use from that ZIP. When running from a source installation, RapidOCR may download its model files on first use, so an internet connection is required for that setup.

## Windows testing instructions

See [TESTING.md](TESTING.md) for extracting the Windows ZIP, first-run OCR setup, overlay checks, display compatibility checks and problem reporting.

## Releases and verification

Milestones are developed and reviewed separately. A GitHub testing release is prepared only when the milestone's actual controls/features exist, automated checks pass, and the packaged application can start. Each testing release should include known limitations and a focused checklist. An application opening does not mean every feature is complete.

## Disclaimer

Unofficial fan-made utility; not affiliated with or endorsed by COVER Corporation, Aiming Inc., or Hololive. Game names, assets, character art and third-party materials remain the property of their owners. Do not redistribute extracted game assets or proprietary files.
