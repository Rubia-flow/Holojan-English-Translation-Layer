# Architecture

## Non-destructive overlay
The game remains responsible for its own rendering and input. The utility observes screen pixels and draws a separate transparent overlay. It should not inject code into the game, modify game memory, alter game files, or automate gameplay.

## Processing pipeline
Capture → Japanese OCR → confidence filter → exact Mahjong glossary lookup → overlay layout → render. Tile classification remains a separate later stage.

Keep each stage behind a small interface so it can be tested independently.

## Text translation
- Preserve original Japanese UI and artwork.
- Use the local RapidOCR Japanese recognition model and exact glossary matches for established Mahjong terminology.
- Keep standard Mahjong terms separate from Holojan-specific names and UI text.
- Leave unknown or low-confidence text untranslated rather than guessing.
- Allow per-region offsets and scaling for different resolutions.

## Tile recognition
Tile identity is visual classification, not just OCR. Return tile type, rank/honor, bounding box and confidence. Add markers only above a tested confidence threshold. Never obscure original tile artwork.

## Performance
Capture only the selected game window or region where possible. OCR should not run on every frame; use configurable sampling, caching and change detection. Keep recognition work from blocking overlay rendering.
