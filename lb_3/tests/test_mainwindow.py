from app.mainWin import MainWin
from PyQt6 import QtWidgets

def test_main_window_widgets(qtbot):
    w = MainWin()
    qtbot.addWidget(w)

    assert hasattr(w, "view_data_btn")
    assert hasattr(w, "add_data_btn")

    qtbot.mouseClick(w.view_data_btn, QtWidgets.Qt.MouseButton.LeftButton)
    qtbot.mouseClick(w.add_data_btn, QtWidgets.Qt.MouseButton.LeftButton)

    w.close()
