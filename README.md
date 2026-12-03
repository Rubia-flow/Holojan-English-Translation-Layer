# Holojan English Translation Layer

An unofficial Windows desktop overlay for understanding Hololive Mahjong (Holojan) in English while keeping the original game visible and unchanged.

## What the app can do now

The current development build provides the M1 desktop foundation:

- Select and refresh the physical monitor used for Holojan.
- Capture the selected monitor in a background worker and preview the live feed.
- Display a transparent, always-on-top overlay over the selected monitor.
- Show or hide the overlay, toggle mouse click-through, show/hide its test indicator, and adjust opacity.
- Configure the capture interval and retain selected settings between launches.

**M1 automated verification:** Windows CI has passed the automated tests, Python syntax check, Windows executable build, and packaged-app startup smoke test. Real Holojan gameplay, click-through behavior, and multi-monitor/DPI behavior still require desktop verification. M2 is now being implemented on the same branch.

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

- Japanese UI text recognition and glossary-backed English labels, positioned over the source text.
- Mahjong tile recognition with small top-right identity markers: manzu/souzu/pinzu ranks **1–9**, winds **E/S/W/N**, dragons **WH/GR/RD**.
- Layout tracking for changing table states, resolution scaling, and overlap avoidance.
- Performance tuning, diagnostics, and a reliable packaged Windows release.
- Browser/mobile support may be explored later; those platforms need separate capture and overlay implementations.

## Milestones

| Milestone | Goal | Status |
|---|---|---|
| M0 | Repository foundation, glossary and conventions | Complete |
| M1 | Transparent overlay and screen capture | Implemented; CI verified; real-game verification pending |
| M2 | Japanese UI OCR and glossary translation layer | Core OCR/glossary overlay implemented; CI and real-game validation pending |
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

The Japanese OCR engine downloads its recognition models on first use and runs locally after setup. The first OCR startup can take longer than subsequent starts.

## Releases and verification

Milestones are developed and reviewed separately. A GitHub testing release is prepared only when the milestone's actual controls/features exist, automated checks pass, and the packaged application can start. Each testing release should include known limitations and a focused checklist. An application opening does not mean every feature is complete.

## Disclaimer

Unofficial fan-made utility; not affiliated with or endorsed by COVER Corporation, Aiming Inc., or Hololive. Game names, assets, character art and third-party materials remain the property of their owners. Do not redistribute extracted game assets or proprietary files.
