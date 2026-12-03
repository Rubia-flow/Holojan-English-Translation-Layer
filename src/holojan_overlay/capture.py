"""Background monitor capture using MSS; frames are delivered as detached QImages."""
from __future__ import annotations

from dataclasses import dataclass

import mss
from PySide6.QtCore import QThread, Signal
from PySide6.QtGui import QImage
from PySide6.QtCore import QRect


@dataclass(frozen=True)
class MonitorInfo:
    index: int
    name: str
    width: int
    height: int
    left: int = 0
    top: int = 0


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
                left=monitor["left"],
                top=monitor["top"],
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


def match_screen_for_monitor(monitor: MonitorInfo, screens):
    """Match an MSS physical monitor to a Qt screen by geometry, not enumeration order.

    MSS reports capture-pixel coordinates while Qt may expose logical coordinates.
    Compare both the raw geometry and geometry scaled by each screen's DPR, then
    choose the screen with the strongest rectangle overlap.
    """
    if not screens:
        return None
    best_screen = None
    best_score = (-1.0, float("-inf"))
    for screen in screens:
        geometry = screen.geometry()
        dpr = max(1.0, float(screen.devicePixelRatio()))
        for scale in (1.0, dpr):
            candidate = QRect(
                round(monitor.left / scale), round(monitor.top / scale),
                max(1, round(monitor.width / scale)),
                max(1, round(monitor.height / scale)),
            )
            intersection = geometry.intersected(candidate)
            overlap = (intersection.width() * intersection.height()) / max(
                1, min(geometry.width() * geometry.height(), candidate.width() * candidate.height())
            )
            dx = (geometry.center().x() - candidate.center().x())
            dy = (geometry.center().y() - candidate.center().y())
            distance = -(dx * dx + dy * dy)
            score = (overlap, distance)
            if score > best_score:
                best_score = score
                best_screen = screen
    return best_screen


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
