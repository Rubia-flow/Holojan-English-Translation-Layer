# Roadmap and acceptance criteria

## M0 — Foundation
- [x] Repository initialized
- [x] Mahjong terminology glossary seeded
- [x] Tile marker conventions defined
- [x] Basic glossary tests added

## M1 — Overlay and capture
- [ ] Transparent always-on-top overlay
- [ ] Select target Holojan window or screen region
- [ ] Toggle overlay visibility
- [ ] Optional click-through mode
- [ ] Test multiple resolutions and Windows display scaling

## M2 — Japanese UI translation
- [ ] OCR selected regions
- [ ] Exact glossary lookup before fallback translation
- [ ] Position English labels relative to source text
- [ ] Confidence threshold and duplicate suppression
- [ ] Unknown text remains unchanged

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
- [ ] Package Windows application
- [ ] Publish release notes and known limitations
