# Roadmap and acceptance criteria

## M0 — Foundation
- [x] Repository initialized
- [x] Mahjong terminology glossary seeded
- [x] Tile marker conventions defined
- [x] Basic glossary tests added

## M1 — Overlay and capture
- [x] Transparent always-on-top overlay surface
- [x] Monitor enumeration and selection
- [x] Start/stop background screen capture
- [x] Live capture preview in the control panel
- [x] Show/hide overlay controls
- [x] Click-through toggle
- [x] Overlay indicator toggle
- [x] Overlay opacity control
- [x] Configurable capture interval
- [x] Persist monitor and overlay settings
- [x] Match MSS monitors to Qt screens using geometry rather than enumeration order
- [x] Scale OCR label coordinates for the selected screen's device-pixel ratio
- [ ] Verify real capture and click-through behavior on the user's Windows desktop
- [ ] Test multiple physical displays and Windows scaling

## M2 — Japanese UI translation
- [x] Run Japanese OCR locally on the selected monitor in a background worker
- [x] Exact glossary lookup for established Mahjong terms
- [x] Position English labels using OCR text bounding boxes
- [x] Confidence threshold; unknown text is not guessed or overlaid
- [x] Expand the initial glossary with common Mahjong scoring and UI terms (Holojan-specific additions still require screenshots)
- [x] Suppress repeated unchanged detections
- [ ] Restrict OCR to configurable UI regions
- [ ] Verify recognition accuracy and label placement against real Holojan screenshots
- [ ] Pass the new real-text Japanese model initialization/inference check in Windows CI
- [ ] Pass the packaged executable OCR inference check in Windows CI

## M3 — Mahjong tile markers
- [ ] Detect tile bounding boxes
- [ ] Classify manzu, souzu, pinzu, winds and dragons
- [ ] Draw top-right markers without replacing tile art
- [ ] Test against representative screenshots
- [ ] Suppress uncertain classifications

## M4 — Dynamic table support
- [ ] Track table UI as game changes
- [ ] Handle hand tiles, discards, calls and central UI
- [ ] Avoid translation/marker overlap
- [ ] Handle resizing and resolution changes

## M5 — Reliability
- [ ] Measure CPU/GPU use and recognition latency
- [ ] Cache stable regions
- [ ] Recover from minimized or closed game windows
- [ ] Add diagnostic logging and settings export

## M6 — Release
- [ ] End-to-end verification against real Holojan gameplay
- [ ] Build and verify the single-file Windows ZIP artifact in CI
- [ ] Publish release notes and known limitations
