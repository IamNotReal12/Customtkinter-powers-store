"""Persistencia en SQLite del saldo y las compras de la tienda."""
import sqlite3
from contextlib import closing

ESQUEMA = """
CREATE TABLE IF NOT EXISTS cartera (
    id    INTEGER PRIMARY KEY CHECK (id = 1),
    saldo INTEGER NOT NULL CHECK (saldo >= 0)
);
CREATE TABLE IF NOT EXISTS compras (
    id        INTEGER PRIMARY KEY AUTOINCREMENT,
    poder     TEXT    NOT NULL,
    precio    INTEGER NOT NULL CHECK (precio > 0),
    creado_en TEXT    NOT NULL DEFAULT CURRENT_TIMESTAMP
);
"""


class BaseDatos:
    def __init__(self, ruta, saldo_inicial=100):
        self.ruta = ruta
        with closing(sqlite3.connect(ruta)) as conn, conn:
            conn.executescript(ESQUEMA)
            conn.execute(
                "INSERT OR IGNORE INTO cartera (id, saldo) VALUES (1, ?)",
                (saldo_inicial,),
            )

    def saldo(self):
        with closing(sqlite3.connect(self.ruta)) as conn:
            return conn.execute("SELECT saldo FROM cartera WHERE id = 1").fetchone()[0]

    def comprar(self, poder, precio):
        """Descuenta y registra en una transacción. Devuelve False si no alcanza."""
        with closing(sqlite3.connect(self.ruta)) as conn, conn:
            cursor = conn.execute(
                "UPDATE cartera SET saldo = saldo - ? WHERE id = 1 AND saldo >= ?",
                (precio, precio),
            )
            if cursor.rowcount == 0:
                return False
            conn.execute(
                "INSERT INTO compras (poder, precio) VALUES (?, ?)", (poder, precio)
            )
            return True

    def historial(self):
        with closing(sqlite3.connect(self.ruta)) as conn:
            return conn.execute("SELECT poder, precio FROM compras ORDER BY id").fetchall()
