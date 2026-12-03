from holojan_overlay.main_window import MainWindow


def test_overlay_buttons_show_and_hide_real_overlay(qapp):
    window = MainWindow()
    window.show_overlay_button.click()
    assert window.overlay is not None
    assert window.overlay.isVisible()
    assert window.hide_overlay_button.isEnabled()
    window.hide_overlay_button.click()
    assert not window.overlay.isVisible()
    assert window.show_overlay_button.isEnabled()
    window.close()


def test_overlay_settings_are_wired_to_controls(qapp):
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


def test_capture_buttons_have_safe_initial_state(qapp):
    window = MainWindow()
    assert window.start_capture_button.isEnabled()
    assert not window.stop_capture_button.isEnabled()
    window.close()
