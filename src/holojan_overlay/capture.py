"""Background monitor capture using MSS; frames are delivered as detached QImages."""
from __future__ import annotations

from dataclasses import dataclass

import mss
from PySide6.QtCore import QThread, Signal
from PySide6.QtGui import QImage


@dataclass(frozen=True)
class MonitorInfo:
    index: int
    name: str
    width: int
    height: int


def list_monitors() -> list[MonitorInfo]:
    """Return physical monitors (MSS index 0 is the combined virtual desktop)."""
    with mss.MSS() as capture:
        monitors = capture.monitors[1:]
        return [
            MonitorInfo(
                index=index,
                name=f"Monitor {index} ({monitor['width']}×{monitor['height']})",
                width=monitor["width"],
                height=monitor["height"],
            )
            for index, monitor in enumerate(monitors, start=1)
        ]


def capture_monitor_frame(capture, monitor_index: int) -> QImage:
    """Capture one monitor and return an image detached from MSS's frame buffer."""
    if monitor_index <= 0 or monitor_index >= len(capture.monitors):
        raise ValueError(f"Monitor {monitor_index} is no longer available")
    monitor = capture.monitors[monitor_index]
    shot = capture.grab(monitor)
    return QImage(
        shot.rgb,
        shot.width,
        shot.height,
        shot.width * 3,
        QImage.Format.Format_RGB888,
    ).copy()


class ScreenCaptureWorker(QThread):
    """Capture one monitor repeatedly without blocking the Qt UI thread."""

    frame_ready = Signal(QImage)
    capture_error = Signal(str)

    def __init__(self, monitor_index: int, interval_ms: int = 250, parent=None):
        super().__init__(parent)
        self.monitor_index = monitor_index
        self.interval_ms = max(50, interval_ms)

    def run(self) -> None:
        try:
            with mss.MSS() as capture:
                while not self.isInterruptionRequested():
                    image = capture_monitor_frame(capture, self.monitor_index)
                    self.frame_ready.emit(image)
                    self.msleep(self.interval_ms)
        except Exception as exc:  # surfaced to the control panel
            self.capture_error.emit(str(exc))
