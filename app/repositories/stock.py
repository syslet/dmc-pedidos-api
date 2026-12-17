import json
import sqlite3
from contextlib import closing
from pathlib import Path
from typing import Protocol

from app.domain.modelos import AlmacenStock


class StockRepository(Protocol):
    def listar_almacenes(self) -> list[str]: ...

    def obtener(self, sku: str, almacen: str) -> AlmacenStock | None: ...

    def reservar(self, sku: str, almacen: str, cantidad: int) -> int: ...


class MemoryStockRepository:
    def __init__(
        self,
        almacenes_path: Path | None = None,
        stock_path: Path | None = None,
    ) -> None:
        base_path = Path(__file__).resolve().parents[2] / "data"
        self._almacenes_path = almacenes_path or base_path / "almacenes.json"
        self._stock_path = stock_path or base_path / "stock_seed.json"
        almacenes = json.loads(self._almacenes_path.read_text(encoding="utf-8"))
        stock = json.loads(self._stock_path.read_text(encoding="utf-8"))
        self._codigos = sorted(item["codigo"] for item in almacenes)
        self._stock = {
            (item["sku"], item["almacen"]): {
                "fisico": item["fisico"],
                "reservado": item["reservado"],
            }
            for item in stock
        }

    def listar_almacenes(self) -> list[str]:
        return list(self._codigos)

    def obtener(self, sku: str, almacen: str) -> AlmacenStock | None:
        if almacen not in self._codigos:
            return None

        registro = self._stock.get((sku, almacen))
        fisico = registro["fisico"] if registro is not None else 0
        reservado = registro["reservado"] if registro is not None else 0
        disponible = max(fisico - reservado, 0)
        return AlmacenStock(
            almacen=almacen,
            fisico=fisico,
            reservado=reservado,
            disponible=disponible,
        )

    def reservar(self, sku: str, almacen: str, cantidad: int) -> int:
        registro = self._stock.get((sku, almacen))
        if registro is None:
            self._stock[(sku, almacen)] = {"fisico": 0, "reservado": cantidad}
            return 0

        registro["reservado"] += cantidad
        disponible = max(registro["fisico"] - registro["reservado"], 0)
        return disponible


class StockRepositorySQLite:
    def __init__(
        self,
        db_path: Path | None = None,
        almacenes_path: Path | None = None,
        stock_path: Path | None = None,
    ) -> None:
        base_path = Path(__file__).resolve().parents[2]
        data_path = base_path / "data"
        self._db_path = db_path or base_path / "var" / "pedidos.db"
        self._almacenes_path = almacenes_path or data_path / "almacenes.json"
        self._stock_path = stock_path or data_path / "stock_seed.json"
        self._db_path.parent.mkdir(parents=True, exist_ok=True)
        self._inicializar()

    def _inicializar(self) -> None:
        with closing(sqlite3.connect(self._db_path)) as conexion, conexion:
            conexion.execute(
                """
                    CREATE TABLE IF NOT EXISTS almacenes (
                        codigo TEXT PRIMARY KEY
                    )
                    """
            )
            conexion.execute(
                """
                    CREATE TABLE IF NOT EXISTS stock (
                        sku TEXT NOT NULL,
                        almacen TEXT NOT NULL,
                        fisico INTEGER NOT NULL,
                        reservado INTEGER NOT NULL,
                        PRIMARY KEY (sku, almacen)
                    )
                    """
            )

            almacenes_vacios = conexion.execute(
                "SELECT NOT EXISTS (SELECT 1 FROM almacenes)"
            ).fetchone()[0]
            if almacenes_vacios:
                almacenes = json.loads(self._almacenes_path.read_text(encoding="utf-8"))
                conexion.executemany(
                    "INSERT INTO almacenes (codigo) VALUES (?)",
                    [(item["codigo"],) for item in almacenes],
                )

            stock_vacio = conexion.execute("SELECT NOT EXISTS (SELECT 1 FROM stock)").fetchone()[0]
            if stock_vacio:
                stock = json.loads(self._stock_path.read_text(encoding="utf-8"))
                conexion.executemany(
                    """
                        INSERT INTO stock (sku, almacen, fisico, reservado)
                        VALUES (?, ?, ?, ?)
                        """,
                    [
                        (
                            item["sku"],
                            item["almacen"],
                            item["fisico"],
                            item["reservado"],
                        )
                        for item in stock
                    ],
                )

    def listar_almacenes(self) -> list[str]:
        with closing(sqlite3.connect(self._db_path)) as conexion:
            filas = conexion.execute("SELECT codigo FROM almacenes ORDER BY codigo").fetchall()
        return [fila[0] for fila in filas]

    def obtener(self, sku: str, almacen: str) -> AlmacenStock | None:
        with closing(sqlite3.connect(self._db_path)) as conexion:
            existe_almacen = conexion.execute(
                "SELECT 1 FROM almacenes WHERE codigo = ?",
                (almacen,),
            ).fetchone()
            if existe_almacen is None:
                return None

            fila = conexion.execute(
                """
                SELECT fisico, reservado
                FROM stock
                WHERE sku = ? AND almacen = ?
                """,
                (sku, almacen),
            ).fetchone()

        fisico, reservado = fila if fila is not None else (0, 0)
        return AlmacenStock(
            almacen=almacen,
            fisico=fisico,
            reservado=reservado,
            disponible=max(fisico - reservado, 0),
        )

    def reservar(self, sku: str, almacen: str, cantidad: int) -> int:
        with closing(sqlite3.connect(self._db_path)) as conexion, conexion:
            fila = conexion.execute(
                """
                    SELECT fisico, reservado
                    FROM stock
                    WHERE sku = ? AND almacen = ?
                    """,
                (sku, almacen),
            ).fetchone()
            if fila is None:
                fisico = 0
                reservado = cantidad
                conexion.execute(
                    """
                        INSERT INTO stock (sku, almacen, fisico, reservado)
                        VALUES (?, ?, ?, ?)
                        """,
                    (sku, almacen, fisico, reservado),
                )
            else:
                fisico, reservado = fila
                reservado += cantidad
                conexion.execute(
                    """
                        UPDATE stock
                        SET reservado = ?
                        WHERE sku = ? AND almacen = ?
                        """,
                    (reservado, sku, almacen),
                )

        return max(fisico - reservado, 0)
