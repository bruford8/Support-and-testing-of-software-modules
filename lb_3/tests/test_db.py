import pytest
import sqlite3
from database.scripts.db import Data

def test_add_order_and_get_all(tmp_project):
    d = Data("database/service_center.db")

    msg = d.add_order(
        type_of_work=2,
        description="Проверка питания",
        acceptance_date="2025-12-02",
        customer="Клиент Б",
        executor=2,
        status=2
    )
    assert "Запись добавлена" in msg

    conn = sqlite3.connect(tmp_project)
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM Orders")
    cnt = cur.fetchone()[0]
    conn.close()
    assert cnt >= 2

def test_update_order(tmp_project):
    d = Data("database/service_center.db")

    conn = sqlite3.connect(tmp_project)
    cur = conn.cursor()
    cur.execute("SELECT id_order FROM Orders LIMIT 1")
    row = cur.fetchone()
    conn.close()
    assert row is not None
    order_id = row[0]

    msg = d.update_order(
        type_of_work=1,
        description="Замена экрана - обновлено",
        acceptance_date="2025-12-03",
        customer="Клиент А",
        executor=1,
        status=2,
        id_order=order_id
    )
    assert "Запись обновлена" in msg

    conn = sqlite3.connect(tmp_project)
    cur = conn.cursor()
    cur.execute("SELECT description, status FROM Orders WHERE id_order = ?", (order_id,))
    desc, status = cur.fetchone()
    conn.close()
    assert "обновлено" in desc
    assert status == 2

def test_delete_order(tmp_project):
    d = Data("database/service_center.db")

    conn = sqlite3.connect(tmp_project)
    cur = conn.cursor()
    cur.execute("""
    INSERT INTO Orders (type_of_work, description, acceptance_date, customer, executor, status)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (1, "Удаляемая запись", "2025-12-04", "Клиент В", 1, 1))
    conn.commit()
    cur.execute("SELECT last_insert_rowid()")
    rowid = cur.fetchone()[0]
    conn.close()

    msg = d.delete_order(id_order=rowid)
    assert "Запись удалена" in msg

    conn = sqlite3.connect(tmp_project)
    cur = conn.cursor()
    cur.execute("SELECT COUNT(*) FROM Orders WHERE id_order = ?", (rowid,))
    count = cur.fetchone()[0]
    conn.close()
    assert count == 0

def test_get_all_orders_view(tmp_project):
    d = Data("database/service_center.db")

    d.get_all_orders(None, "")
    assert isinstance(d.data, list)
    assert len(d.data) >= 1

    d.get_all_orders("customer", "Клиент")
    assert isinstance(d.data, list)
    assert all("Клиент" in str(row[4]) for row in d.data)
