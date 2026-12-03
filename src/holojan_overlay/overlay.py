"""Transparent, always-on-top overlay window."""
from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtGui import QColor, QFont, QFontMetrics, QPainter
from PySide6.QtWidgets import QWidget


class OverlayWindow(QWidget):
    """A non-interactive transparent surface positioned over one monitor."""

    def __init__(self, geometry, parent=None):
        flags = (
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
            | Qt.WindowType.Tool
        )
        super().__init__(parent, flags)
        self.setObjectName("holojanOverlay")
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        self.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating, True)
        self._click_through = False
        self._indicator_visible = True
        self._translation_labels = []
        self._capture_scale = 1.0
        self.setGeometry(geometry)
        self.setWindowOpacity(0.92)

    @property
    def click_through_enabled(self) -> bool:
        return self._click_through

    @property
    def indicator_visible(self) -> bool:
        return self._indicator_visible

    def set_click_through(self, enabled: bool) -> None:
        enabled = bool(enabled)
        if enabled == self._click_through:
            return
        was_visible = self.isVisible()
        self._click_through = enabled
        flags = self.windowFlags()
        if enabled:
            flags |= Qt.WindowType.WindowTransparentForInput
        else:
            flags &= ~Qt.WindowType.WindowTransparentForInput
        self.setWindowFlags(flags)
        if was_visible:
            self.show()

    def set_indicator_visible(self, visible: bool) -> None:
        self._indicator_visible = bool(visible)
        self.update()

    def set_capture_scale(self, scale: float) -> None:
        self._capture_scale = max(0.5, float(scale))
        self.update()

    def set_translation_labels(self, labels) -> None:
        self._translation_labels = list(labels or [])
        self.update()

    def paintEvent(self, event) -> None:  # noqa: N802 - Qt override
        if self._indicator_visible:
            painter = QPainter(self)
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(QColor(18, 24, 38, 205))
            painter.drawRoundedRect(18, 18, 300, 48, 10, 10)
            painter.setPen(QColor(255, 255, 255))
            font = QFont("Segoe UI", 11)
            font.setBold(True)
            painter.setFont(font)
            painter.drawText(32, 48, "HOLOJAN OVERLAY ACTIVE")
            painter.end()
        if self._translation_labels:
            painter = QPainter(self)
            painter.setRenderHint(QPainter.RenderHint.Antialiasing)
            for label in self._translation_labels:
                scale = self._capture_scale
                x = max(0, round(label.x / scale))
                y = max(0, round(label.y / scale) - 30)
                font = QFont("Segoe UI", 12)
                font.setBold(True)
                metrics = QFontMetrics(font)
                width = max(54, round(label.width / scale), metrics.horizontalAdvance(label.display) + 14)
                width = min(width, max(54, self.width() - x))
                if y + 27 > self.height():
                    y = max(0, round((label.y + label.height + 3) / scale))
                painter.setPen(QColor(255, 255, 255))
                painter.setBrush(QColor(20, 28, 44, 235))
                painter.drawRoundedRect(x, y, width, 27, 5, 5)
                painter.setPen(QColor(255, 238, 150))
                painter.setFont(font)
                painter.drawText(x + 7, y + 19, label.display)
            painter.end()
