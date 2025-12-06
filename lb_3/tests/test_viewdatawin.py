from app.viewDataWin import ViewDataWin
from database.scripts.db import Data
from PyQt6 import QtWidgets

def test_view_window_shows_data(tmp_project, qtbot):
    w = ViewDataWin()
    qtbot.addWidget(w)

    w.load_data()
    assert w.table.rowCount() >= 1
    assert w.table.columnCount() == 7

    w.filter.setText("Клиент")
    w.load_data()
    assert isinstance(w.table.rowCount(), int)

    w.close()
