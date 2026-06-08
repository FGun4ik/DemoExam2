import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'mirigr.db')


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    conn = get_db()
    cur = conn.cursor()

    # Таблица пользователей
    cur.execute("""
        CREATE TABLE IF NOT EXISTS user (
            id       INTEGER PRIMARY KEY AUTOINCREMENT,
            role     TEXT    NOT NULL CHECK(role IN ('Администратор','Менеджер','Клиент')),
            full_name TEXT   NOT NULL,
            login    TEXT    NOT NULL UNIQUE,
            password TEXT    NOT NULL
        )
    """)

    # Таблица пунктов выдачи
    cur.execute("""
        CREATE TABLE IF NOT EXISTS pickup_point (
            id      INTEGER PRIMARY KEY AUTOINCREMENT,
            address TEXT NOT NULL
        )
    """)

    # Таблица категорий
    cur.execute("""
        CREATE TABLE IF NOT EXISTS category (
            id   INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE
        )
    """)

    # Таблица поставщиков
    cur.execute("""
        CREATE TABLE IF NOT EXISTS supplier (
            id   INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE
        )
    """)

    # Таблица производителей
    cur.execute("""
        CREATE TABLE IF NOT EXISTS manufacturer (
            id   INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL UNIQUE
        )
    """)

    # Таблица товаров
    cur.execute("""
        CREATE TABLE IF NOT EXISTS product (
            id           INTEGER PRIMARY KEY AUTOINCREMENT,
            article      TEXT    NOT NULL UNIQUE,
            name         TEXT    NOT NULL,
            unit         TEXT    NOT NULL DEFAULT 'шт.',
            price        REAL    NOT NULL CHECK(price >= 0),
            supplier_id  INTEGER REFERENCES supplier(id),
            manufacturer_id INTEGER REFERENCES manufacturer(id),
            category_id  INTEGER REFERENCES category(id),
            discount     REAL    NOT NULL DEFAULT 0 CHECK(discount >= 0 AND discount <= 100),
            quantity     INTEGER NOT NULL DEFAULT 0 CHECK(quantity >= 0),
            description  TEXT,
            image        TEXT
        )
    """)

    # Таблица заказов
    cur.execute("""
        CREATE TABLE IF NOT EXISTS `order` (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            article_list    TEXT,
            order_date      TEXT,
            delivery_date   TEXT,
            pickup_point_id INTEGER REFERENCES pickup_point(id),
            client_name     TEXT,
            order_code      TEXT,
            status          TEXT DEFAULT 'Новый'
        )
    """)

    conn.commit()
    conn.close()
