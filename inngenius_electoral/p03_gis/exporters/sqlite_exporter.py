"""Exportador de secciones electorales a SQLite.

Esquema
-------
secciones_electorales:
    clave_seccion     INTEGER PRIMARY KEY
    entidad_id        INTEGER NOT NULL
    municipio_id      INTEGER NOT NULL
    distrito_local_id INTEGER
    distrito_federal_id INTEGER
    nombre_municipio  TEXT
    lista_nominal     INTEGER DEFAULT 0
    vigencia          TEXT
    fecha_inicio      TEXT
    fecha_fin         TEXT
    fuente            TEXT
    geometry_wkt      TEXT
    srs               TEXT
    area_km2          REAL
    centroid_lat      REAL
    centroid_lon      REAL
    inserted_at       TEXT  (ISO-8601 UTC)

fuentes_datos:
    id        INTEGER PRIMARY KEY AUTOINCREMENT
    nombre    TEXT UNIQUE
    fecha_carga TEXT
    num_registros INTEGER
    hash_archivo  TEXT
"""

import sqlite3
import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import List, Union


CREATE_SECCIONES = """
CREATE TABLE IF NOT EXISTS secciones_electorales (
    clave_seccion       INTEGER PRIMARY KEY,
    entidad_id          INTEGER NOT NULL,
    municipio_id        INTEGER NOT NULL,
    distrito_local_id   INTEGER,
    distrito_federal_id INTEGER,
    nombre_municipio    TEXT,
    lista_nominal       INTEGER DEFAULT 0,
    vigencia            TEXT,
    fecha_inicio        TEXT,
    fecha_fin           TEXT,
    fuente              TEXT,
    geometry_wkt        TEXT,
    srs                 TEXT,
    area_km2            REAL,
    centroid_lat        REAL,
    centroid_lon        REAL,
    inserted_at         TEXT
);
"""

CREATE_FUENTES = """
CREATE TABLE IF NOT EXISTS fuentes_datos (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre          TEXT UNIQUE,
    fecha_carga     TEXT,
    num_registros   INTEGER,
    hash_archivo    TEXT
);
"""

INSERT_SECCION = """
INSERT OR REPLACE INTO secciones_electorales (
    clave_seccion, entidad_id, municipio_id, distrito_local_id,
    distrito_federal_id, nombre_municipio, lista_nominal, vigencia,
    fecha_inicio, fecha_fin, fuente, geometry_wkt, srs,
    area_km2, centroid_lat, centroid_lon, inserted_at
) VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?);
"""

INSERT_FUENTE = """
INSERT OR REPLACE INTO fuentes_datos (nombre, fecha_carga, num_registros, hash_archivo)
VALUES (?,?,?,?);
"""


class SqliteExporter:
    """Exporta y persiste secciones electorales en una base SQLite.

    Parameters
    ----------
    db_path:
        Ruta al archivo SQLite. Se crea si no existe.
    """

    def __init__(self, db_path: str):
        """Inicializa el exportador y crea las tablas si no existen."""
        self.db_path = Path(db_path)
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self._init_db()

    def _init_db(self) -> None:
        """Crea las tablas si no existen."""
        with self._connect() as conn:
            conn.execute(CREATE_SECCIONES)
            conn.execute(CREATE_FUENTES)

    def _connect(self) -> sqlite3.Connection:
        """Abre una conexión con WAL para mayor concurrencia."""
        conn = sqlite3.connect(self.db_path)
        conn.execute("PRAGMA journal_mode=WAL")
        conn.execute("PRAGMA foreign_keys=ON")
        return conn

    def export(self, secciones: list, fuente_nombre: str, hash_archivo: str = "") -> int:
        """Inserta o actualiza secciones en la base de datos.

        Parameters
        ----------
        secciones:
            Lista de Seccion o SeccionGeo a persistir.
        fuente_nombre:
            Nombre identificador de la fuente (para trazabilidad).
        hash_archivo:
            SHA-256 del archivo de origen (opcional).

        Returns
        -------
        int:
            Número de registros insertados/actualizados.
        """
        now = datetime.now(timezone.utc).isoformat()
        rows = []

        for sec in secciones:
            # Compatibilidad con Seccion (sin geo) y SeccionGeo (con geo)
            geometry_wkt = getattr(sec, "geometry_wkt", "")
            srs = getattr(sec, "srs", "")
            area_km2 = getattr(sec, "area_km2", 0.0)
            centroid_lat = getattr(sec, "centroid_lat", 0.0)
            centroid_lon = getattr(sec, "centroid_lon", 0.0)

            fecha_inicio = sec.fecha_inicio.isoformat() if sec.fecha_inicio else None
            fecha_fin = sec.fecha_fin.isoformat() if sec.fecha_fin else None

            rows.append((
                sec.clave_seccion, sec.entidad_id, sec.municipio_id,
                sec.distrito_local_id, sec.distrito_federal_id,
                sec.nombre_municipio, sec.lista_nominal, sec.vigencia.value,
                fecha_inicio, fecha_fin, sec.fuente,
                geometry_wkt, srs, area_km2, centroid_lat, centroid_lon,
                now,
            ))

        with self._connect() as conn:
            conn.executemany(INSERT_SECCION, rows)
            conn.execute(INSERT_FUENTE, (fuente_nombre, now, len(rows), hash_archivo))

        return len(rows)

    def count(self) -> int:
        """Devuelve el número total de secciones almacenadas."""
        with self._connect() as conn:
            cur = conn.execute("SELECT COUNT(*) FROM secciones_electorales")
            return cur.fetchone()[0]

    def get_by_municipio(self, municipio_id: int) -> list:
        """Devuelve todas las secciones de un municipio como lista de dicts."""
        with self._connect() as conn:
            conn.row_factory = sqlite3.Row
            cur = conn.execute(
                "SELECT * FROM secciones_electorales WHERE municipio_id = ?",
                (municipio_id,)
            )
            return [dict(row) for row in cur.fetchall()]
