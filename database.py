import sqlite3
import random
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "cars.db")

CARS_DATA = [
    ("Toyota",     "Corolla",     1.6,  102,  85_000),
    ("Toyota",     "Yaris",       1.4,   72,  55_000),
    ("Volkswagen", "Golf",        1.9,  150,  98_000),
    ("Volkswagen", "Passat",      2.2,  190, 115_000),
    ("BMW",        "320i",        2.5,  184, 145_000),
    ("BMW",        "X5",          3.2,  306, 280_000),
    ("Ford",       "Focus",       1.7,  125,  72_000),
    ("Ford",       "Mustang",     5.8,  450, 320_000),
    ("Audi",       "A4",          2.3,  190, 130_000),
    ("Audi",       "Q5",          2.8,  252, 220_000),
    ("Mercedes",   "C220",        2.1,  194, 155_000),
    ("Honda",      "Civic",       1.5,  126,  88_000),
    ("Mazda",      "3",           1.6,  120,  82_000),
    ("Skoda",      "Octavia",     1.8,  150,  89_000),
    ("Hyundai",    "i30",         1.5,  110,  74_000),
]

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS cars (
            id              INTEGER PRIMARY KEY AUTOINCREMENT,
            marka           TEXT    NOT NULL,
            model           TEXT    NOT NULL,
            przebieg_km     INTEGER NOT NULL,
            spalanie_l100km REAL    NOT NULL,
            moc_km          INTEGER NOT NULL,
            cena_rynkowa    INTEGER NOT NULL
        )
    """)

    cursor.execute("SELECT COUNT(*) FROM cars")
    if cursor.fetchone()[0] == 0:
        for marka, model, spalanie, moc, cena_base in CARS_DATA:
            przebieg   = random.randint(10_000, 350_000)
            spalanie_r = round(spalanie + random.uniform(-0.3, 0.5), 1)
            cena       = int(cena_base * random.uniform(0.85, 1.15))
            cursor.execute(
                "INSERT INTO cars (marka, model, przebieg_km, spalanie_l100km, moc_km, cena_rynkowa) "
                "VALUES (?, ?, ?, ?, ?, ?)",
                (marka, model, przebieg, spalanie_r, moc, cena),
            )

    conn.commit()
    conn.close()
    print(f"[DB] Baza danych gotowa: {DB_PATH}")

def _row_to_dict(row):
    return dict(row)

def get_all_cars(sort_by="marka", order="asc"):
    allowed_cols = {"marka", "model", "przebieg_km", "spalanie_l100km", "moc_km", "cena_rynkowa", "id"}
    if sort_by not in allowed_cols:
        sort_by = "marka"
    order_sql = "ASC" if order.lower() == "asc" else "DESC"

    conn = get_connection()
    rows = conn.execute(
        f"SELECT * FROM cars ORDER BY {sort_by} {order_sql}"
    ).fetchall()
    conn.close()
    return [_row_to_dict(r) for r in rows]

def get_car_by_id(car_id):
    conn = get_connection()
    row = conn.execute("SELECT * FROM cars WHERE id = ?", (car_id,)).fetchone()
    conn.close()
    return _row_to_dict(row) if row else None

def search_cars(query):
    conn = get_connection()
    pattern = f"%{query}%"
    rows = conn.execute(
        "SELECT * FROM cars WHERE marka LIKE ? OR model LIKE ? ORDER BY marka",
        (pattern, pattern),
    ).fetchall()
    conn.close()
    return [_row_to_dict(r) for r in rows]

def get_stats():
    conn = get_connection()
    row = conn.execute("""
        SELECT
            COUNT(*)                        AS liczba_samochodow,
            ROUND(AVG(przebieg_km))         AS sredni_przebieg,
            ROUND(AVG(spalanie_l100km), 1)  AS srednie_spalanie,
            ROUND(AVG(moc_km))              AS srednia_moc,
            ROUND(AVG(cena_rynkowa))        AS srednia_cena,
            MIN(cena_rynkowa)               AS min_cena,
            MAX(cena_rynkowa)               AS max_cena
        FROM cars
    """).fetchone()
    conn.close()
    return _row_to_dict(row)
