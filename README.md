## Project links

- Repository : This Link Repo
- Releases : The link for release

| Japanese | Display term | Explanation |
|---|---|---|
| カン | **KAN** | Declare four identical tiles |
| ロン | **RON** | Win on another player's discard |
| チー | **CHI** | Call a sequence |
| ポン | **PON** | Call a triplet |
| ツモ | **TSUMO** | Win by self-draw |
| 立直 | **RIICHI** | Declare a ready hand |
| 聴牌 | **TENPAI** | One tile away from a winning hand |
| ドラ | **DORA** | Bonus tile |

---
### Translation priority

| Detected text | Translation path | Example output |
|---|---|---|
| Established Mahjong term | Glossary takes priority | カン → **KAN** |
| Ordinary game UI text | Offline Japanese-to-English fallback | English wording that fits the UI |
| Player/talent name | Preserve recognized proper noun | Keep the name unchanged |

# Holojan English Translation Layer

An unofficial desktop overlay to help English-speaking players understand Hololive Mahjong (Holojan), while keeping the original game visible and unchanged.

> **Status: M0 — foundation only.** This commit establishes the glossary, conventions, project layout and tests. A functional overlay, screen capture, OCR and tile recognition are not implemented yet.

## Principles
- Draw English labels in a separate transparent overlay; do not modify the game or its assets.
- Preserve original Japanese text and tile artwork.
- Use established Riichi Mahjong terms: カン → **KAN**, ロン → **RON**, チー → **CHI**, ポン → **PON**, ツモ → **TSUMO**, 立直 → **RIICHI**, 聴牌 → **TENPAI**, ドラ → **DORA**.
- Add small top-right tile identity markers: manzu/souzu/pinzu ranks **1–9**, winds **E/S/W/N**, dragons **WH/GR/RD**.
- Translation and tile markers must be independently configurable.
- Prefer local processing. If recognition confidence is low, do not guess.

## Platform
Windows desktop first. Browser and mobile support are future targets and may require different capture/overlay implementations.

## Planned pipeline
Capture selected Holojan window/region → detect text and tile regions → OCR/classify → confidence filter → glossary lookup → render translated labels and tile markers in a separate overlay.

## Milestones
| Milestone | Goal | Status |
|---|---|---|
| M0 | Repository foundation, glossary and conventions | In progress |
| M1 | Transparent overlay and screen capture | Not implemented |
| M2 | Japanese UI OCR and glossary translation | Not implemented |
| M3 | Mahjong tile recognition and corner markers | Not implemented |
| M4 | Dynamic table layout tracking | Not implemented |
| M5 | Performance, scaling and reliability | Not implemented |
| M6 | Packaged release and end-to-end verification | Not implemented |

## Layout
- `data/glossary/` — Mahjong terminology and tile marker definitions.
- `docs/` — architecture and milestone acceptance criteria.
- `src/holojan_overlay/` — application code.
- `tests/` — automated tests.

## Development setup
Python 3.11+ (PowerShell):
```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -e ".[dev]"
pytest
```
M0 is not a playable application. M1 will add the first runnable overlay window and capture loop.

---

HoloJan Translator is an independent fan-made companion project. It is not an official COVER Corporation or HoloLive product and is not affiliated with the game developers.
