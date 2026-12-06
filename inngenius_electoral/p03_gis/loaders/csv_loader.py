"""Cargador de secciones electorales desde CSV oficial del INE.

Formato esperado (columnas mínimas):
    ENTIDAD, MUNICIPIO, SECCION, DISTRITO_LOCAL, DISTRITO_FEDERAL,
    MUNICIPIO_NOMBRE, LISTA_NOMINAL

El CSV puede tener columnas adicionales que se ignoran.
"""

import csv
from pathlib import Path
from datetime import date
from typing import List, Optional

from ..models.seccion import Seccion, EstadoVigencia


COLUMNAS_REQUERIDAS = {
    "ENTIDAD", "MUNICIPIO", "SECCION",
    "DISTRITO_LOCAL", "DISTRITO_FEDERAL",
}


class CsvSeccionLoader:
    """Carga secciones electorales desde un archivo CSV oficial del INE.

    Parameters
    ----------
    fuente:
        Identificador de la fuente (ej. 'INE_SECCIONES_2024').
    encoding:
        Codificación del archivo (default: utf-8-sig para archivos con BOM).
    delimiter:
        Separador de columnas (default: coma).
    """

    def __init__(
        self,
        fuente: str = "CSV_INE",
        encoding: str = "utf-8-sig",
        delimiter: str = ",",
    ):
        """Inicializa el cargador."""
        self.fuente = fuente
        self.encoding = encoding
        self.delimiter = delimiter

    def load(self, path: str) -> List[Seccion]:
        """Carga secciones desde el archivo CSV.

        Parameters
        ----------
        path:
            Ruta al archivo CSV.

        Returns
        -------
        List[Seccion]:
            Lista de secciones cargadas y validadas estructuralmente.

        Raises
        ------
        FileNotFoundError:
            Si el archivo no existe.
        ValueError:
            Si faltan columnas requeridas.
        """
        p = Path(path)
        if not p.exists():
            raise FileNotFoundError(f"Archivo no encontrado: {path}")

        secciones = []
        with open(p, encoding=self.encoding, newline="") as f:
            reader = csv.DictReader(f, delimiter=self.delimiter)
            headers = set(reader.fieldnames or [])
            faltantes = COLUMNAS_REQUERIDAS - headers
            if faltantes:
                raise ValueError(f"Columnas requeridas ausentes: {faltantes}")

            for i, row in enumerate(reader, start=2):
                try:
                    sec = self._parse_row(row)
                    if sec:
                        secciones.append(sec)
                except (ValueError, KeyError) as e:
                    # Registra el error de fila sin abortar la carga completa
                    print(f"[WARN] Fila {i} ignorada: {e}")

        return secciones

    def _parse_row(self, row: dict) -> Optional[Seccion]:
        """Convierte una fila del CSV en una Seccion."""
        entidad = int(row["ENTIDAD"])
        municipio = int(row["MUNICIPIO"])
        seccion = int(row["SECCION"])
        dist_local = int(row.get("DISTRITO_LOCAL", 0))
        dist_federal = int(row.get("DISTRITO_FEDERAL", 0))
        municipio_nombre = row.get("MUNICIPIO_NOMBRE", row.get("NOM_MUN", ""))
        lista_nominal = int(row.get("LISTA_NOMINAL", row.get("LN", 0)))

        vigencia_raw = row.get("VIGENCIA", "VIGENTE").strip().upper()
        try:
            vigencia = EstadoVigencia(vigencia_raw)
        except ValueError:
            vigencia = EstadoVigencia.VIGENTE

        return Seccion(
            clave_seccion=seccion,
            entidad_id=entidad,
            municipio_id=municipio,
            distrito_local_id=dist_local,
            distrito_federal_id=dist_federal,
            nombre_municipio=municipio_nombre,
            lista_nominal=lista_nominal,
            vigencia=vigencia,
            fuente=self.fuente,
        )
