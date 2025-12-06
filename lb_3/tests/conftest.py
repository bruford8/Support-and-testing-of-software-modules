import sqlite3
import os
import shutil
import pytest
import sys
import os

ROOT_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
sys.path.insert(0, ROOT_DIR)

@pytest.fixture(scope="function")
def tmp_project(tmp_path, monkeypatch):
    """
    Создаёт временную рабочую директорию с поддиректорией database
    и файлом service_center.db по тому же относительному пути,
    который использует проект (database/service_center.db).
    Затем делает tmp_path рабочим каталогом тестов (chdir).
    Возвращает путь к базе данных.
    """
    proj_dir = tmp_path
    db_dir = proj_dir / "database"
    db_dir.mkdir()
    db_path = db_dir / "service_center.db"

    conn = sqlite3.connect(str(db_path))
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE Works (
        id_work INTEGER PRIMARY KEY AUTOINCREMENT,
        work TEXT NOT NULL
    )
    """)

    cur.execute("""
    CREATE TABLE Employees (
        id_employee INTEGER PRIMARY KEY AUTOINCREMENT,
        surname TEXT NOT NULL
    )
    """)

    cur.execute("""
    CREATE TABLE Statuses (
        id_status INTEGER PRIMARY KEY AUTOINCREMENT,
        status TEXT NOT NULL
    )
    """)

    cur.execute("""
    CREATE TABLE Orders (
        id_order INTEGER PRIMARY KEY AUTOINCREMENT,
        type_of_work INTEGER,
        description TEXT,
        acceptance_date TEXT,
        customer TEXT,
        executor INTEGER,
        status INTEGER
    )
    """)

    cur.execute("""
    CREATE VIEW orders_with_filter AS
    SELECT
        o.id_order,
        w.work as type_of_work,
        o.description,
        o.acceptance_date,
        o.customer,
        e.surname as executor,
        s.status
    FROM Orders o
    LEFT JOIN Works w ON o.type_of_work = w.id_work
    LEFT JOIN Employees e ON o.executor = e.id_employee
    LEFT JOIN Statuses s ON o.status = s.id_status
    """)

    cur.executemany("INSERT INTO Works (work) VALUES (?)", [("Диагностика",), ("Ремонт",)])
    cur.executemany("INSERT INTO Employees (surname) VALUES (?)", [("Иванов",), ("Петров",)])
    cur.executemany("INSERT INTO Statuses (status) VALUES (?)", [("В работе",), ("Готово",)])

    cur.execute("""
    INSERT INTO Orders (type_of_work, description, acceptance_date, customer, executor, status)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (1, "Замена экрана", "2025-12-01", "Клиент А", 1, 1))

    conn.commit()
    conn.close()

    monkeypatch.chdir(str(proj_dir))

    yield str(db_path)

    try:
        if os.path.exists(str(db_path)):
            os.remove(str(db_path))
    except Exception:
        pass
