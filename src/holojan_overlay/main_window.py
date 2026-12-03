"""Main control panel for the M1 overlay and screen-capture milestone."""
from __future__ import annotations

from PySide6.QtCore import Qt, QSettings
from PySide6.QtGui import QPixmap
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QPushButton,
    QSlider,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)

from .capture import ScreenCaptureWorker, list_monitors, match_screen_for_monitor
from .overlay import OverlayWindow
from .ocr import JapaneseOCRWorker


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Holojan English Translation Layer")
        self.setMinimumSize(760, 650)
        self.settings = QSettings("Rubia-flow", "HolojanEnglishTranslationLayer")
        self.capture_worker: ScreenCaptureWorker | None = None
        self.overlay: OverlayWindow | None = None
        self.ocr_worker: JapaneseOCRWorker | None = None
        self._translation_error_message: str | None = None
        self._monitors = []

        central = QWidget(self)
        self.setCentralWidget(central)
        root = QVBoxLayout(central)

        intro = QLabel(
            "M1 · Transparent overlay and screen capture · M2 · Japanese glossary translation\n"
            "The original game remains visible. Translation is limited to exact, recognized glossary terms."
        )
        intro.setWordWrap(True)
        root.addWidget(intro)

        capture_group = QGroupBox("Screen capture")
        capture_layout = QVBoxLayout(capture_group)
        monitor_row = QHBoxLayout()
        monitor_row.addWidget(QLabel("Target monitor"))
        self.monitor_combo = QComboBox()
        self.monitor_combo.setObjectName("monitorCombo")
        monitor_row.addWidget(self.monitor_combo, 1)
        self.refresh_monitors_button = QPushButton("Refresh monitors")
        self.refresh_monitors_button.setObjectName("refreshMonitorsButton")
        monitor_row.addWidget(self.refresh_monitors_button)
        capture_layout.addLayout(monitor_row)

        interval_row = QHBoxLayout()
        interval_row.addWidget(QLabel("Capture interval (ms)"))
        self.interval_spin = QSpinBox()
        self.interval_spin.setObjectName("captureIntervalSpin")
        self.interval_spin.setRange(50, 2000)
        self.interval_spin.setSingleStep(50)
        self.interval_spin.setValue(250)
        interval_row.addWidget(self.interval_spin)
        interval_row.addStretch(1)
        capture_layout.addLayout(interval_row)

        capture_buttons = QHBoxLayout()
        self.start_capture_button = QPushButton("Start capture")
        self.start_capture_button.setObjectName("startCaptureButton")
        self.stop_capture_button = QPushButton("Stop capture")
        self.stop_capture_button.setObjectName("stopCaptureButton")
        self.stop_capture_button.setEnabled(False)
        capture_buttons.addWidget(self.start_capture_button)
        capture_buttons.addWidget(self.stop_capture_button)
        capture_layout.addLayout(capture_buttons)
        root.addWidget(capture_group)

        overlay_group = QGroupBox("Overlay controls")
        overlay_layout = QVBoxLayout(overlay_group)
        overlay_buttons = QHBoxLayout()
        self.show_overlay_button = QPushButton("Show overlay")
        self.show_overlay_button.setObjectName("showOverlayButton")
        self.hide_overlay_button = QPushButton("Hide overlay")
        self.hide_overlay_button.setObjectName("hideOverlayButton")
        self.hide_overlay_button.setEnabled(False)
        overlay_buttons.addWidget(self.show_overlay_button)
        overlay_buttons.addWidget(self.hide_overlay_button)
        overlay_layout.addLayout(overlay_buttons)

        self.click_through_checkbox = QCheckBox("Click-through (mouse clicks pass to the game)")
        self.click_through_checkbox.setObjectName("clickThroughCheckbox")
        self.click_through_checkbox.setChecked(True)
        overlay_layout.addWidget(self.click_through_checkbox)

        self.indicator_checkbox = QCheckBox("Show overlay test label")
        self.indicator_checkbox.setObjectName("indicatorCheckbox")
        self.indicator_checkbox.setChecked(True)
        overlay_layout.addWidget(self.indicator_checkbox)

        opacity_row = QHBoxLayout()
        opacity_row.addWidget(QLabel("Overlay opacity"))
        self.opacity_slider = QSlider(Qt.Orientation.Horizontal)
        self.opacity_slider.setObjectName("opacitySlider")
        self.opacity_slider.setRange(20, 100)
        self.opacity_slider.setValue(92)
        self.opacity_value_label = QLabel("92%")
        opacity_row.addWidget(self.opacity_slider, 1)
        opacity_row.addWidget(self.opacity_value_label)
        overlay_layout.addLayout(opacity_row)
        root.addWidget(overlay_group)

        translation_group = QGroupBox("Japanese UI translation · M2")
        translation_layout = QVBoxLayout(translation_group)
        translation_interval_row = QHBoxLayout()
        translation_interval_row.addWidget(QLabel("OCR scan interval (ms)"))
        self.translation_interval_spin = QSpinBox()
        self.translation_interval_spin.setObjectName("translationIntervalSpin")
        self.translation_interval_spin.setRange(500, 5000)
        self.translation_interval_spin.setSingleStep(250)
        self.translation_interval_spin.setValue(900)
        translation_interval_row.addWidget(self.translation_interval_spin)
        translation_interval_row.addStretch(1)
        translation_layout.addLayout(translation_interval_row)
        translation_buttons = QHBoxLayout()
        self.start_translation_button = QPushButton("Start Japanese translation")
        self.start_translation_button.setObjectName("startTranslationButton")
        self.stop_translation_button = QPushButton("Stop translation")
        self.stop_translation_button.setObjectName("stopTranslationButton")
        self.stop_translation_button.setEnabled(False)
        translation_buttons.addWidget(self.start_translation_button)
        translation_buttons.addWidget(self.stop_translation_button)
        translation_layout.addLayout(translation_buttons)
        translation_note = QLabel(
            "Local Japanese OCR · exact Mahjong glossary matches only · "
            "unknown or low-confidence text stays unchanged."
        )
        translation_note.setWordWrap(True)
        translation_layout.addWidget(translation_note)
        root.addWidget(translation_group)

        preview_group = QGroupBox("Live capture preview")
        preview_layout = QVBoxLayout(preview_group)
        self.preview_label = QLabel("Capture is stopped. Select a monitor and press Start capture.")
        self.preview_label.setObjectName("capturePreview")
        self.preview_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.preview_label.setMinimumSize(640, 300)
        self.preview_label.setStyleSheet(
            "QLabel { background: #171b24; color: #d7deea; border: 1px solid #465064; }"
        )
        self.preview_label.setScaledContents(False)
        preview_layout.addWidget(self.preview_label)
        root.addWidget(preview_group, 1)

        self.status_label = QLabel("Ready · M1 overlay and capture")
        self.status_label.setObjectName("statusLabel")
        self.status_label.setWordWrap(True)
        root.addWidget(self.status_label)

        self.refresh_monitors_button.clicked.connect(self.refresh_monitors)
        self.start_capture_button.clicked.connect(self.start_capture)
        self.stop_capture_button.clicked.connect(self.stop_capture)
        self.show_overlay_button.clicked.connect(self.show_overlay)
        self.hide_overlay_button.clicked.connect(self.hide_overlay)
        self.click_through_checkbox.toggled.connect(self._apply_click_through)
        self.indicator_checkbox.toggled.connect(self._apply_indicator)
        self.opacity_slider.valueChanged.connect(self._apply_opacity)
        self.monitor_combo.currentIndexChanged.connect(self._move_overlay_to_selected_monitor)
        self.start_translation_button.clicked.connect(self.start_translation)
        self.stop_translation_button.clicked.connect(self.stop_translation)

        self.refresh_monitors()
        self._restore_settings()

    def refresh_monitors(self) -> None:
        previous = self.monitor_combo.currentData()
        self.monitor_combo.clear()
        try:
            self._monitors = list_monitors()
        except Exception as exc:
            self._monitors = []
            self.status_label.setText(f"Could not enumerate monitors: {exc}")
            return

        for monitor in self._monitors:
            self.monitor_combo.addItem(monitor.name, monitor.index)

        if previous is not None:
            index = self.monitor_combo.findData(previous)
            if index >= 0:
                self.monitor_combo.setCurrentIndex(index)
        if not self._monitors:
            self.status_label.setText("No monitors were detected. Refresh after connecting a display.")
        else:
            self.status_label.setText(f"Ready · {len(self._monitors)} monitor(s) detected")

    def start_capture(self) -> None:
        if self.capture_worker is not None and self.capture_worker.isRunning():
            return
        monitor_index = self.monitor_combo.currentData()
        if monitor_index is None:
            self.status_label.setText("Select an available monitor before starting capture.")
            return

        self.capture_worker = ScreenCaptureWorker(
            int(monitor_index), self.interval_spin.value()
        )
        self.capture_worker.frame_ready.connect(self._show_frame)
        self.capture_worker.capture_error.connect(self._capture_failed)
        self.capture_worker.finished.connect(self._capture_finished)
        self.capture_worker.start()
        self.start_capture_button.setEnabled(False)
        self.stop_capture_button.setEnabled(True)
        self.status_label.setText("Capturing selected monitor…")

    def stop_capture(self) -> None:
        worker = self.capture_worker
        if worker is not None and worker.isRunning():
            worker.requestInterruption()
            if not worker.wait(3000):
                self.status_label.setText("Capture is still stopping. Please wait.")
                return
        self._capture_finished()

    def _capture_finished(self) -> None:
        worker = self.capture_worker
        if worker is not None and worker.isRunning():
            return
        self.capture_worker = None
        self.start_capture_button.setEnabled(True)
        self.stop_capture_button.setEnabled(False)
        if self.preview_label.pixmap() is None:
            self.preview_label.setText("Capture stopped.")
        self.status_label.setText("Capture stopped.")

    def _capture_failed(self, message: str) -> None:
        self.stop_capture()
        self.status_label.setText(f"Capture error: {message}")

    def _show_frame(self, image) -> None:
        pixmap = QPixmap.fromImage(image)
        self.preview_label.setPixmap(
            pixmap.scaled(
                self.preview_label.size(),
                Qt.AspectRatioMode.KeepAspectRatio,
                Qt.TransformationMode.SmoothTransformation,
            )
        )

    def show_overlay(self) -> None:
        app_screens = self._application_screens()
        if not app_screens:
            self.status_label.setText("No display is available for the overlay.")
            return
        monitor_index = self.monitor_combo.currentData()
        monitor = next((item for item in self._monitors if item.index == monitor_index), None)
        target_screen = match_screen_for_monitor(monitor, app_screens) if monitor else None
        if target_screen is None:
            self.status_label.setText("Could not match the selected capture monitor to a display.")
            return
        if self.overlay is None:
            self.overlay = OverlayWindow(target_screen.geometry())
        else:
            self.overlay.setGeometry(target_screen.geometry())
        self.overlay.set_capture_scale(target_screen.devicePixelRatio())
        self.overlay.setWindowOpacity(self.opacity_slider.value() / 100)
        self.overlay.set_click_through(self.click_through_checkbox.isChecked())
        self.overlay.set_indicator_visible(self.indicator_checkbox.isChecked())
        self.overlay.show()
        self.show_overlay_button.setEnabled(False)
        self.hide_overlay_button.setEnabled(True)
        self.status_label.setText("Overlay visible on the selected monitor.")

    def start_translation(self) -> None:
        if self.ocr_worker is not None and self.ocr_worker.isRunning():
            return
        monitor_index = self.monitor_combo.currentData()
        if monitor_index is None:
            self.status_label.setText("Select an available monitor before starting translation.")
            return
        if self.overlay is None or not self.overlay.isVisible():
            self.show_overlay()
        if self.overlay is None or not self.overlay.isVisible():
            return
        self._translation_error_message = None
        self.ocr_worker = JapaneseOCRWorker(
            int(monitor_index), interval_ms=self.translation_interval_spin.value(), min_confidence=0.75
        )
        self.ocr_worker.labels_ready.connect(self.overlay.set_translation_labels)
        self.ocr_worker.status.connect(self.status_label.setText)
        self.ocr_worker.error.connect(self._translation_failed)
        self.ocr_worker.finished.connect(self._translation_finished)
        self.ocr_worker.start()
        self.start_translation_button.setEnabled(False)
        self.stop_translation_button.setEnabled(True)
        self.status_label.setText("Starting local Japanese OCR…")

    def stop_translation(self) -> None:
        worker = self.ocr_worker
        if worker is not None and worker.isRunning():
            worker.stop()
            if not worker.wait(5000):
                self.status_label.setText("OCR is still stopping. Please wait.")
                return
        self._translation_finished()

    def _translation_finished(self) -> None:
        worker = self.ocr_worker
        if worker is not None and worker.isRunning():
            return
        self.ocr_worker = None
        self.start_translation_button.setEnabled(True)
        self.stop_translation_button.setEnabled(False)
        if self.overlay is not None:
            self.overlay.set_translation_labels([])
        if self._translation_error_message:
            self.status_label.setText(f"Japanese OCR error: {self._translation_error_message}")
            self._translation_error_message = None
        else:
            self.status_label.setText("Japanese translation stopped.")

    def _translation_failed(self, message: str) -> None:
        # Let the QThread finish naturally; its finished signal performs UI cleanup.
        # Keeping the error until then prevents the finished handler masking the cause.
        self._translation_error_message = message
        if self.ocr_worker is not None:
            self.ocr_worker.stop()

    def _application_screens(self):
        from PySide6.QtGui import QGuiApplication
        return QGuiApplication.screens()

    def _move_overlay_to_selected_monitor(self, _index: int) -> None:
        if self.overlay is None or not self.overlay.isVisible():
            return
        screens = self._application_screens()
        if not screens:
            return
        monitor_index = self.monitor_combo.currentData()
        monitor = next((item for item in self._monitors if item.index == monitor_index), None)
        target_screen = match_screen_for_monitor(monitor, screens) if monitor else None
        if target_screen is not None:
            self.overlay.setGeometry(target_screen.geometry())
            self.overlay.set_capture_scale(target_screen.devicePixelRatio())

    def hide_overlay(self) -> None:
        if self.overlay is not None:
            self.overlay.hide()
        self.show_overlay_button.setEnabled(True)
        self.hide_overlay_button.setEnabled(False)
        self.status_label.setText("Overlay hidden.")

    def _apply_click_through(self, enabled: bool) -> None:
        if self.overlay is not None:
            self.overlay.set_click_through(enabled)
        self.status_label.setText(
            "Click-through enabled: mouse input passes to the game."
            if enabled else "Click-through disabled: overlay can receive mouse input."
        )

    def _apply_indicator(self, enabled: bool) -> None:
        if self.overlay is not None:
            self.overlay.set_indicator_visible(enabled)

    def _apply_opacity(self, value: int) -> None:
        self.opacity_value_label.setText(f"{value}%")
        if self.overlay is not None:
            self.overlay.setWindowOpacity(value / 100)

    def _restore_settings(self) -> None:
        monitor = self.settings.value("monitor_index", None, type=int)
        if monitor is not None:
            index = self.monitor_combo.findData(monitor)
            if index >= 0:
                self.monitor_combo.setCurrentIndex(index)
        interval = self.settings.value("capture_interval", 250, type=int)
        self.interval_spin.setValue(max(50, min(2000, interval)))
        opacity = self.settings.value("overlay_opacity", 92, type=int)
        self.opacity_slider.setValue(max(20, min(100, opacity)))
        translation_interval = self.settings.value("translation_interval", 900, type=int)
        self.translation_interval_spin.setValue(max(500, min(5000, translation_interval)))
        click_through = self.settings.value("click_through", True, type=bool)
        self.click_through_checkbox.setChecked(click_through)

    def closeEvent(self, event) -> None:  # noqa: N802 - Qt override
        self.stop_translation()
        if self.ocr_worker is not None and self.ocr_worker.isRunning():
            event.ignore()
            return
        self.stop_capture()
        if self.capture_worker is not None and self.capture_worker.isRunning():
            self.status_label.setText("Capture is still stopping; close the application again in a moment.")
            event.ignore()
            return
        if self.overlay is not None:
            self.overlay.close()
            self.overlay = None
        self.settings.setValue("monitor_index", self.monitor_combo.currentData())
        self.settings.setValue("capture_interval", self.interval_spin.value())
        self.settings.setValue("overlay_opacity", self.opacity_slider.value())
        self.settings.setValue("click_through", self.click_through_checkbox.isChecked())
        self.settings.setValue("translation_interval", self.translation_interval_spin.value())
        event.accept()
