from PySide6.QtCore import Qt

from holojan_overlay.overlay import OverlayWindow


def test_overlay_is_transparent_and_topmost(qapp):
    overlay = OverlayWindow(qapp.primaryScreen().geometry())
    assert overlay.testAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)
    assert overlay.windowFlags() & Qt.WindowType.WindowStaysOnTopHint
    overlay.close()


def test_overlay_controls_update_state(qapp):
    overlay = OverlayWindow(qapp.primaryScreen().geometry())
    overlay.set_click_through(True)
    assert overlay.click_through_enabled
    assert overlay.windowFlags() & Qt.WindowType.WindowTransparentForInput
    overlay.set_click_through(False)
    assert not overlay.click_through_enabled
    overlay.set_indicator_visible(False)
    assert not overlay.indicator_visible
    overlay.close()
