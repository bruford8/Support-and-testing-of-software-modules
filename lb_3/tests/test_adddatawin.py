from app.addDataWin import AddDataWin
from database.scripts.db import Data
import sqlite3
from PyQt6.QtCore import Qt

def test_adddatawin_add_and_edit(tmp_project, qtbot):
    w = AddDataWin()
    qtbot.addWidget(w)

    if w.work_input.count() > 0:
        w.work_input.setCurrentIndex(0)
    w.description_input.setPlainText("Тест добавления через UI")
    w.date_input.setText("2025-12-05")
    w.customer_input.setText("Клиент Тест")
    if w.executor_input.count() > 0:
        w.executor_input.setCurrentIndex(0)
    if w.status_input.count() > 0:
        w.status_input.setCurrentIndex(0)

    qtbot.mouseClick(w.add_button, Qt.MouseButton.LeftButton)

    conn = sqlite3.connect(tmp_project)
    cur = conn.cursor()
    cur.execute("SELECT description FROM Orders WHERE description = ?", ("Тест добавления через UI",))
    row = cur.fetchone()
    conn.close()
    assert row is not None

    conn = sqlite3.connect(tmp_project)
    cur = conn.cursor()
    cur.execute("SELECT id_order, type_of_work, description, executor, acceptance_date, customer, status FROM Orders WHERE description = ?", ("Тест добавления через UI",))
    db_row = cur.fetchone()
    conn.close()

    assert db_row is not None
    id_order = db_row[0]
    type_of_work = db_row[1] if db_row[1] is not None else ""
    description = db_row[2]
    executor = db_row[3]
    acceptance_date = db_row[4]
    customer = db_row[5]
    status = db_row[6]

    data_for_window = [str(id_order), str(type_of_work), description, acceptance_date, customer, str(executor), str(status)]

    w2 = AddDataWin(data_for_window)
    qtbot.addWidget(w2)

    w2.description_input.setPlainText("Отредактировано через UI")
    qtbot.mouseClick(w2.add_button, Qt.MouseButton.LeftButton)

    conn = sqlite3.connect(tmp_project)
    cur = conn.cursor()
    cur.execute("SELECT description FROM Orders WHERE id_order = ?", (id_order,))
    updated = cur.fetchone()
    conn.close()
    assert updated is not None and "Отредактировано" in updated[0]

    w.close()
    w2.close()
