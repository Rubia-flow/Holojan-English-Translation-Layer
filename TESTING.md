# Windows testing checklist

This is a development testing build, not a final public release.

## First launch

1. Download the `HolojanEnglishTranslationLayer-windows` ZIP artifact from the latest successful run of the [Windows CI workflow](https://github.com/Rubia-flow/Holojan-English-Translation-Layer/actions/workflows/tests.yml).
2. Extract the ZIP to a normal writable folder. Do not run the application from inside the ZIP.
3. Start `HolojanEnglishTranslationLayer.exe`.
4. The Windows ZIP bundles the Japanese OCR model; the packaged CI check verifies it loads and recognizes text locally. No first-run model download should be needed. (A source-code installation may still download models on first use.)
5. If Windows displays a security prompt, verify that you downloaded the artifact from this repository before choosing whether to run it.

## Overlay and capture

- Refresh monitors and select the display containing Holojan.
- Start capture and confirm the live preview updates.
- Show the overlay and confirm it appears on the selected display.
- Toggle the test indicator, opacity and click-through.
- With click-through enabled, verify that mouse input reaches the game beneath the overlay.
- Stop capture and confirm the application remains responsive.

## Japanese translation

- Select the Holojan display and choose **Start Japanese translation**.
- Wait for the status to change from model loading to **Japanese OCR ready**.
- Check that recognized, supported glossary terms receive English labels.
- Confirm that unsupported or uncertain text remains Japanese rather than receiving a guessed translation.
- Stop translation and confirm labels disappear.

The initial glossary is intentionally limited. This build does not recognize Mahjong tile identities, translate arbitrary Japanese sentences, or track dynamic table layouts.

## Display compatibility checks

If multiple displays are available, try a display positioned left or above the primary monitor, and displays with different resolutions or Windows scaling percentages. Confirm the overlay stays on the selected display and labels align with captured text.

## Reporting a problem

Include:
- Windows version and display resolution/scaling.
- Whether this was the first OCR launch.
- The exact status or error shown by the app.
- Whether capture preview worked before translation was started.
- A screenshot of the app and game area, with private information hidden.

Do not include game files, extracted assets, account credentials or other private data.
