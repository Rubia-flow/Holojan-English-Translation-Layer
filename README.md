# Holojan English Translation Layer

An unofficial Windows desktop overlay to help English-speaking players understand Hololive Mahjong (Holojan), while keeping the original game visible and unchanged.

> **Current development: M1 implementation in progress.** The control panel, transparent overlay surface, monitor capture worker, live preview, and controls are being implemented on the `milestone/m1-overlay-capture` branch. This is not yet a verified user-ready release.

## Product principles
- Draw English labels in a separate transparent overlay; do not modify the game or its assets.
- Preserve original Japanese text and tile artwork.
- Use established Riichi Mahjong terms: カン → **KAN**, ロン → **RON**, チー → **CHI**, ポン → **PON**, ツモ → **TSUMO**, 立直 → **RIICHI**, 聴牌 → **TENPAI**, ドラ → **DORA**.
- Add small top-right tile identity markers: manzu/souzu/pinzu ranks **1–9**, winds **E/S/W/N**, dragons **WH/GR/RD**.
- Translation and tile markers must be independently configurable.
- Prefer local processing. If recognition confidence is low, do not guess.

## M1 application controls
- Choose a physical monitor and refresh the monitor list.
- Start/stop background screen capture and inspect its live preview.
- Show/hide a transparent always-on-top overlay.
- Enable/disable mouse click-through.
- Toggle the overlay's test indicator.
- Adjust overlay opacity and capture interval.
- Persist monitor and overlay settings between launches.

M1 is infrastructure only: it does not translate Japanese text or identify Mahjong tiles yet. The capture preview is a monitor preview and may include other visible desktop windows.

## Platform
Windows desktop first. Browser and mobile support are future targets and may need separate capture/overlay implementations.

## Planned pipeline
Capture selected Holojan monitor/region → detect text and tile regions → OCR/classify → confidence filter → glossary lookup → render translated labels and tile markers in a separate overlay.

## Milestones
| Milestone | Goal | Status |
|---|---|---|
| M0 | Repository foundation, glossary and conventions | Complete |
| M1 | Transparent overlay and screen capture | Implementation / verification in progress |
| M2 | Japanese UI OCR and glossary translation | Not implemented |
| M3 | Mahjong tile recognition and corner markers | Not implemented |
| M4 | Dynamic table layout tracking | Not implemented |
| M5 | Performance, scaling and reliability | Not implemented |
| M6 | Packaged release and end-to-end verification | Not implemented |

## Development setup
Python 3.11+ (PowerShell):
```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
pytest
holojan-overlay
```

## Releases
Each milestone needs acceptance criteria and tests. Tag verified checkpoints. Do not call a milestone playable merely because the app starts; verify every control and feature against real Holojan gameplay. A GitHub release is prepared when the milestone is ready for user testing, with a build and explicit test instructions.

## Disclaimer
Unofficial fan-made utility; not affiliated with or endorsed by COVER Corporation, Aiming Inc., or Hololive. Game names, assets, character art and third-party materials remain the property of their owners. Do not redistribute extracted game assets or proprietary files.
