from PySide6.QtCore import QRect

from holojan_overlay import capture


class FakeShot:
    width = 2
    height = 1
    rgb = bytes([255, 0, 0, 0, 255, 0])


class FakeMSS:
    def __init__(self):
        self.monitors = [
            {"left": 0, "top": 0, "width": 2, "height": 1},
            {"left": 0, "top": 0, "width": 2, "height": 1},
        ]

    def __enter__(self):
        return self

    def __exit__(self, *_args):
        return False

    def grab(self, _monitor):
        return FakeShot()


def test_monitor_listing_excludes_virtual_desktop(monkeypatch):
    monkeypatch.setattr(capture.mss, "MSS", FakeMSS)
    monitors = capture.list_monitors()
    assert len(monitors) == 1
    assert monitors[0].index == 1
    assert monitors[0].width == 2
    assert monitors[0].height == 1
    assert monitors[0].left == 0
    assert monitors[0].top == 0


def test_single_frame_capture_returns_detached_qimage(monkeypatch):
    monkeypatch.setattr(capture.mss, "MSS", FakeMSS)
    with capture.mss.MSS() as source:
        image = capture.capture_monitor_frame(source, 1)
    assert image.width() == 2
    assert image.height() == 1
    assert image.pixelColor(0, 0).red() == 255
    assert image.pixelColor(1, 0).green() == 255


def test_capture_rejects_missing_monitor():
    source = FakeMSS()
    try:
        capture.capture_monitor_frame(source, 2)
    except ValueError as exc:
        assert "no longer available" in str(exc)
    else:
        raise AssertionError("Expected unavailable monitor to be rejected")


class FakeScreen:
    def __init__(self, geometry, dpr=1.0):
        self._geometry = geometry
        self._dpr = dpr

    def geometry(self):
        return self._geometry

    def devicePixelRatio(self):
        return self._dpr


def test_monitor_matching_uses_geometry_not_qt_screen_order():
    right = FakeScreen(QRect(1920, 0, 1920, 1080))
    left = FakeScreen(QRect(0, 0, 1920, 1080))
    monitor = capture.MonitorInfo(1, "left", 1920, 1080, 0, 0)
    assert capture.match_screen_for_monitor(monitor, [right, left]) is left


def test_monitor_matching_accounts_for_qt_device_pixel_ratio():
    scaled_screen = FakeScreen(QRect(0, 0, 1280, 720), dpr=1.5)
    other_screen = FakeScreen(QRect(1280, 0, 1280, 720), dpr=1.0)
    monitor = capture.MonitorInfo(1, "scaled", 1920, 1080, 0, 0)
    assert capture.match_screen_for_monitor(monitor, [other_screen, scaled_screen]) is scaled_screen
