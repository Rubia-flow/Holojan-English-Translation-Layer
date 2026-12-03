from types import SimpleNamespace

from PySide6.QtTest import QSignalSpy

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
    monkeypatch.setattr(capture.mss, "mss", FakeMSS)
    monitors = capture.list_monitors()
    assert len(monitors) == 1
    assert monitors[0].index == 1
    assert monitors[0].width == 2
    assert monitors[0].height == 1


def test_capture_worker_emits_a_detached_qimage(qapp, monkeypatch):
    monkeypatch.setattr(capture.mss, "mss", FakeMSS)
    worker = capture.ScreenCaptureWorker(monitor_index=1, interval_ms=50)
    spy = QSignalSpy(worker.frame_ready)
    worker.start()
    if spy.count() == 0:
        assert spy.wait(2000)
    worker.requestInterruption()
    assert worker.wait(2000)
    assert spy.count() >= 1
    image = spy.at(0)[0]
    assert image.width() == 2
    assert image.height() == 1
