from holojan_overlay import main_window
from holojan_overlay.capture import MonitorInfo
from holojan_overlay.main_window import MainWindow


class FakeSignal:
    def connect(self, callback):
        self.callback = callback


class FakeWorker:
    def __init__(self, monitor_index, interval_ms):
        self.monitor_index = monitor_index
        self.interval_ms = interval_ms
        self.frame_ready = FakeSignal()
        self.capture_error = FakeSignal()
        self.finished = FakeSignal()
        self.running = False

    def isRunning(self):
        return self.running

    def start(self):
        self.running = True

    def requestInterruption(self):
        self.running = False

    def wait(self, _timeout):
        return True


def install_test_monitor(monkeypatch, qapp):
    geometry = qapp.primaryScreen().geometry()
    monitor = MonitorInfo(1, "Test monitor", geometry.width(), geometry.height(), geometry.x(), geometry.y())
    monkeypatch.setattr(main_window, "list_monitors", lambda: [monitor])


def test_overlay_buttons_show_and_hide_real_overlay(qapp, monkeypatch):
    install_test_monitor(monkeypatch, qapp)
    window = MainWindow()
    window.show_overlay_button.click()
    assert window.overlay is not None
    assert window.overlay.isVisible()
    assert window.hide_overlay_button.isEnabled()
    window.hide_overlay_button.click()
    assert not window.overlay.isVisible()
    assert window.show_overlay_button.isEnabled()
    window.close()


def test_overlay_settings_are_wired_to_controls(qapp, monkeypatch):
    install_test_monitor(monkeypatch, qapp)
    window = MainWindow()
    window.show_overlay()
    window.opacity_slider.setValue(65)
    assert window.opacity_value_label.text() == "65%"
    assert abs(window.overlay.windowOpacity() - 0.65) < 0.02
    window.indicator_checkbox.setChecked(False)
    assert not window.overlay.indicator_visible
    window.click_through_checkbox.setChecked(False)
    assert not window.overlay.click_through_enabled
    window.close()


def test_capture_start_stop_buttons_control_worker(qapp, monkeypatch):
    monkeypatch.setattr(main_window, "ScreenCaptureWorker", FakeWorker)
    window = MainWindow()
    if window.monitor_combo.count() == 0:
        window.monitor_combo.addItem("Test monitor", 1)
    window.interval_spin.setValue(400)

    window.start_capture_button.click()
    assert isinstance(window.capture_worker, FakeWorker)
    assert window.capture_worker.running
    assert window.capture_worker.monitor_index == 1
    assert window.capture_worker.interval_ms == 400
    assert not window.start_capture_button.isEnabled()
    assert window.stop_capture_button.isEnabled()

    window.stop_capture_button.click()
    assert window.capture_worker is None
    assert window.start_capture_button.isEnabled()
    assert not window.stop_capture_button.isEnabled()
    window.close()


def test_refresh_monitors_button_updates_monitor_list(qapp, monkeypatch):
    from holojan_overlay.capture import MonitorInfo

    monkeypatch.setattr(
        main_window, "list_monitors",
        lambda: [MonitorInfo(1, "Test monitor (1920×1080)", 1920, 1080)],
    )
    window = MainWindow()
    window.refresh_monitors_button.click()
    assert window.monitor_combo.count() == 1
    assert window.monitor_combo.currentData() == 1
    window.close()


def test_translation_buttons_start_and_stop_ocr_worker(qapp, monkeypatch):
    install_test_monitor(monkeypatch, qapp)
    class FakeOCRWorker:
        def __init__(self, monitor_index, interval_ms, min_confidence):
            self.monitor_index = monitor_index
            self.interval_ms = interval_ms
            self.min_confidence = min_confidence
            self.labels_ready = FakeSignal()
            self.status = FakeSignal()
            self.error = FakeSignal()
            self.finished = FakeSignal()
            self.running = False

        def isRunning(self):
            return self.running

        def start(self):
            self.running = True

        def stop(self):
            self.running = False

        def wait(self, _timeout):
            return True

    monkeypatch.setattr(main_window, "JapaneseOCRWorker", FakeOCRWorker)
    window = MainWindow()
    if window.monitor_combo.count() == 0:
        window.monitor_combo.addItem("Test monitor", 1)

    window.start_translation_button.click()
    assert isinstance(window.ocr_worker, FakeOCRWorker)
    assert window.ocr_worker.running
    assert window.ocr_worker.monitor_index == 1
    assert window.ocr_worker.interval_ms == 900
    window.translation_interval_spin.setValue(1500)
    window.stop_translation_button.click()
    window.start_translation_button.click()
    assert window.ocr_worker.interval_ms == 1500
    assert not window.start_translation_button.isEnabled()
    assert window.stop_translation_button.isEnabled()

    window.stop_translation_button.click()
    assert window.ocr_worker is None
    assert window.start_translation_button.isEnabled()
    assert not window.stop_translation_button.isEnabled()
    window.close()
