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
