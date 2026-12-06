"""Tests de cargar_velas_csv — CAE con velas reales.

El CSV de ejemplo es un archivo real de 3 velas con high/low/close
consistentes; los casos de error comprueban que cada fallo dice
en qué fila está, en vez de devolver datos a medias.
"""
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from crypto_area_engine import backtest_dominancia, cargar_velas_csv

CSV_OK = """timestamp,open,high,low,close,volume
2026-12-01,100,101,99,100.5,1200
2026-12-02,100.5,102,100,101.5,1500
2026-12-03,101.5,103,101,102.5,1100
"""


def _escribir(tmp_path, nombre, texto):
    ruta = tmp_path / nombre
    ruta.write_text(texto, encoding="utf-8")
    return ruta


def test_carga_csv_ok_y_corre_backtest(tmp_path):
    ruta = _escribir(tmp_path, "velas.csv", CSV_OK)
    v = cargar_velas_csv(ruta)
    assert v["n_velas"] == 3
    assert v["timestamp"] == ["2026-12-01", "2026-12-02", "2026-12-03"]
    assert np.allclose(v["close"], [100.5, 101.5, 102.5])
    assert np.allclose(v["volume"], [1200, 1500, 1100])
    r = backtest_dominancia(v["close"])
    assert len(r["senales"]) == 3


def test_carga_csv_espanol_y_punto_y_coma(tmp_path):
    texto = "fecha;apertura;maximo;minimo;cierre;volumen\n01/12;100;101;99;100,5;1200\n02/12;100,5;102;100;101,5;1500\n"
    v = cargar_velas_csv(_escribir(tmp_path, "velas.csv", texto))
    assert v["n_velas"] == 2
    assert np.allclose(v["close"], [100.5, 101.5])


def test_carga_csv_sin_timestamp_ni_open(tmp_path):
    texto = "high,low,close,volume\n101,99,100.5,1200\n102,100,101.5,1500\n"
    v = cargar_velas_csv(_escribir(tmp_path, "velas.csv", texto))
    assert v["timestamp"] == ["", ""]
    assert np.allclose(v["close"], [100.5, 101.5])


def test_carga_csv_rechaza_columna_faltante(tmp_path):
    texto = "timestamp,close,volume\n2026-12-01,100.5,1200\n2026-12-02,101.5,1500\n"
    with pytest.raises(ValueError, match="faltan las columnas"):
        cargar_velas_csv(_escribir(tmp_path, "velas.csv", texto))


def test_carga_csv_rechaza_numero_y_fila_inconsistente(tmp_path):
    texto = "high,low,close,volume\n101,99,abc,1200\n102,100,101.5,1500\n"
    with pytest.raises(ValueError, match="Fila 2"):
        cargar_velas_csv(_escribir(tmp_path, "velas.csv", texto))
    texto2 = "high,low,close,volume\n99,101,100.5,1200\n102,100,101.5,1500\n"
    with pytest.raises(ValueError, match="Fila 2"):
        cargar_velas_csv(_escribir(tmp_path, "velas.csv", texto2))


def test_carga_csv_rechaza_archivo_inexistente_y_una_sola_vela(tmp_path):
    with pytest.raises(ValueError, match="No existe"):
        cargar_velas_csv(tmp_path / "no_existe.csv")
    texto = "high,low,close,volume\n101,99,100.5,1200\n"
    with pytest.raises(ValueError, match="al menos 2 velas"):
        cargar_velas_csv(_escribir(tmp_path, "velas.csv", texto))
