"""Tests de la integración INEGI — src/integrations/inegi/.

Estrategia:
  - Tests de validadores y modelos: sin red, siempre corren.
  - Tests de cliente live: solo corren si INEGI_TOKEN está configurado.
    Se marcan con @pytest.mark.skipif para no bloquear CI sin token.
"""
from __future__ import annotations

import json
import os
import sys
import time
from pathlib import Path
from unittest.mock import MagicMock, patch

import pytest

# Asegurar que el repo raíz está en el path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from src.integrations.inegi.indicators import Indicador, Observacion
from src.integrations.inegi.validators import (
    validar_geo,
    validar_indicador_id,
    validar_parametros,
    validar_respuesta,
    validar_token,
)

TIENE_TOKEN = bool(os.getenv("INEGI_TOKEN"))
SKIP_SIN_TOKEN = pytest.mark.skipif(
    not TIENE_TOKEN, reason="INEGI_TOKEN no configurado"
)

# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

RESPUESTA_VALIDA = {
    "Series": [
        {
            "INDICADOR": "1002000001",
            "INDICADOR_NOMBRE": "Población total",
            "UNIT": "Personas",
            "OBSERVATIONS": [
                {"TIME_PERIOD": "2025", "OBS_VALUE": "130911314.0"},
                {"TIME_PERIOD": "2020", "OBS_VALUE": "126014024.0"},
            ],
        }
    ]
}

CLAVE_POBLACION   = "1002000001"
CLAVE_INVALIDA    = "123"
GEO_NACIONAL      = "00"
GEO_CHIAPAS       = "07"
GEO_TUXTLA        = "07101"
GEO_INVALIDA      = "ABC"
TOKEN_VALIDO      = "cc9542f8-c09b-fb79-2967-a7c5b907460b"
TOKEN_INVALIDO    = "no-es-un-token"


# ---------------------------------------------------------------------------
# validar_token
# ---------------------------------------------------------------------------

def test_token_valido():
    assert validar_token(TOKEN_VALIDO) == []


def test_token_invalido():
    errores = validar_token(TOKEN_INVALIDO)
    assert any("TOKEN_FORMATO" in e for e in errores)


def test_token_vacio():
    errores = validar_token("")
    assert any("TOKEN_VACIO" in e for e in errores)


# ---------------------------------------------------------------------------
# validar_indicador_id
# ---------------------------------------------------------------------------

def test_indicador_valido():
    assert validar_indicador_id(CLAVE_POBLACION) == []


def test_indicador_corto():
    errores = validar_indicador_id(CLAVE_INVALIDA)
    assert any("INDICADOR_FORMATO" in e for e in errores)


def test_indicador_vacio():
    errores = validar_indicador_id("")
    assert any("INDICADOR_VACIO" in e for e in errores)


def test_indicador_con_letras():
    errores = validar_indicador_id("100200000X")
    assert any("INDICADOR_FORMATO" in e for e in errores)


# ---------------------------------------------------------------------------
# validar_geo
# ---------------------------------------------------------------------------

def test_geo_nacional():
    assert validar_geo(GEO_NACIONAL) == []


def test_geo_chiapas():
    assert validar_geo(GEO_CHIAPAS) == []


def test_geo_tuxtla():
    assert validar_geo(GEO_TUXTLA) == []


def test_geo_invalida():
    errores = validar_geo(GEO_INVALIDA)
    assert any("GEO_FORMATO" in e for e in errores)


def test_geo_vacia():
    errores = validar_geo("")
    assert any("GEO_VACIA" in e for e in errores)


# ---------------------------------------------------------------------------
# validar_respuesta
# ---------------------------------------------------------------------------

def test_respuesta_valida():
    assert validar_respuesta(RESPUESTA_VALIDA) == []


def test_respuesta_sin_series():
    errores = validar_respuesta({})
    assert any("SIN_SERIES" in e for e in errores)


def test_respuesta_series_vacia():
    errores = validar_respuesta({"Series": []})
    assert any("SERIES_VACIA" in e for e in errores)


def test_respuesta_sin_obs_value():
    data = {
        "Series": [{
            "INDICADOR": "1002000001",
            "OBSERVATIONS": [{"TIME_PERIOD": "2020"}],
        }]
    }
    errores = validar_respuesta(data)
    assert any("OBS_VALUE" in e for e in errores)


def test_respuesta_no_dict():
    errores = validar_respuesta([])
    assert any("RESPUESTA_TIPO" in e for e in errores)


# ---------------------------------------------------------------------------
# validar_parametros
# ---------------------------------------------------------------------------

def test_parametros_validos():
    ok, errores = validar_parametros(CLAVE_POBLACION, GEO_TUXTLA, TOKEN_VALIDO)
    assert ok
    assert errores == []


def test_parametros_invalidos():
    ok, errores = validar_parametros(CLAVE_INVALIDA, GEO_INVALIDA, TOKEN_INVALIDO)
    assert not ok
    assert len(errores) >= 3


# ---------------------------------------------------------------------------
# Observacion
# ---------------------------------------------------------------------------

def test_observacion_to_dict():
    obs = Observacion(periodo="2025", valor=130911314.0, unidad="Personas")
    d = obs.to_dict()
    assert d["periodo"] == "2025"
    assert d["valor"] == 130911314.0
    assert d["unidad"] == "Personas"


def test_observacion_valor_none():
    obs = Observacion(periodo="2025", valor=None)
    assert obs.valor is None


# ---------------------------------------------------------------------------
# Indicador
# ---------------------------------------------------------------------------

def test_indicador_desde_api():
    ind = Indicador.desde_api(
        RESPUESTA_VALIDA["Series"][0],
        clave=CLAVE_POBLACION,
        geo=GEO_NACIONAL,
        nombre="poblacion_total",
    )
    assert ind.clave == CLAVE_POBLACION
    assert ind.nombre == "poblacion_total"
    assert ind.ultimo_periodo == "2025"
    assert ind.ultimo_valor == pytest.approx(130911314.0)
    assert len(ind.observaciones) == 2


def test_indicador_valor_en_periodo():
    ind = Indicador.desde_api(
        RESPUESTA_VALIDA["Series"][0], CLAVE_POBLACION, GEO_NACIONAL
    )
    assert ind.valor_en("2020") == pytest.approx(126014024.0)
    assert ind.valor_en("1999") is None


def test_indicador_to_dict():
    ind = Indicador.desde_api(
        RESPUESTA_VALIDA["Series"][0], CLAVE_POBLACION, GEO_NACIONAL
    )
    d = ind.to_dict()
    assert d["clave"] == CLAVE_POBLACION
    assert d["num_observaciones"] == 2
    assert "observaciones" in d


def test_indicador_sin_observaciones():
    raw = {"INDICADOR": CLAVE_POBLACION, "OBSERVATIONS": []}
    ind = Indicador.desde_api(raw, CLAVE_POBLACION, GEO_NACIONAL)
    assert ind.ultimo_valor is None
    assert ind.ultimo_periodo is None


def test_indicador_valor_no_numerico():
    raw = {
        "INDICADOR": CLAVE_POBLACION,
        "OBSERVATIONS": [{"TIME_PERIOD": "2020", "OBS_VALUE": "N/A"}],
    }
    ind = Indicador.desde_api(raw, CLAVE_POBLACION, GEO_NACIONAL)
    assert ind.ultimo_valor is None


# ---------------------------------------------------------------------------
# InegiClient — con mock (sin red)
# ---------------------------------------------------------------------------

def test_cliente_token_invalido():
    with pytest.raises(ValueError, match="TOKEN_FORMATO"):
        from src.integrations.inegi.inegi_client import InegiClient
        InegiClient(token="no-valido")


def test_cliente_get_indicador_mock(tmp_path):
    """get_indicador con mock de _llamar_api — sin red."""
    from src.integrations.inegi.inegi_client import InegiClient
    client = InegiClient(token=TOKEN_VALIDO, usar_cache=False)
    with patch.object(client, "_llamar_api", return_value=RESPUESTA_VALIDA):
        ind = client.get_indicador(CLAVE_POBLACION, GEO_NACIONAL)
    assert ind.ultimo_valor == pytest.approx(130911314.0)
    assert ind.ultimo_periodo == "2025"


def test_cliente_cache(tmp_path):
    """El cliente guarda y lee desde caché."""
    from src.integrations.inegi.inegi_client import InegiClient
    client = InegiClient(token=TOKEN_VALIDO, usar_cache=True)
    client._cache_dir = tmp_path

    llamadas = {"n": 0}
    original = client._llamar_api

    def mock_api(clave, geo):
        llamadas["n"] += 1
        return RESPUESTA_VALIDA

    with patch.object(client, "_llamar_api", side_effect=mock_api):
        ind1 = client.get_indicador(CLAVE_POBLACION, GEO_NACIONAL)
        ind2 = client.get_indicador(CLAVE_POBLACION, GEO_NACIONAL)

    # Segunda llamada debe venir del caché → solo 1 llamada a la API
    assert llamadas["n"] == 1
    assert ind1.ultimo_valor == ind2.ultimo_valor


def test_cliente_cache_expirado(tmp_path):
    """El caché expirado provoca nueva llamada a la API."""
    from src.integrations.inegi.inegi_client import InegiClient
    client = InegiClient(token=TOKEN_VALIDO, usar_cache=True, ttl_cache_horas=0)
    client._cache_dir = tmp_path
    client._ttl_seg = 0  # expira inmediatamente

    llamadas = {"n": 0}

    def mock_api(clave, geo):
        llamadas["n"] += 1
        return RESPUESTA_VALIDA

    with patch.object(client, "_llamar_api", side_effect=mock_api):
        client.get_indicador(CLAVE_POBLACION, GEO_NACIONAL)
        time.sleep(0.01)
        client.get_indicador(CLAVE_POBLACION, GEO_NACIONAL)

    assert llamadas["n"] == 2


# ---------------------------------------------------------------------------
# Tests live — solo con INEGI_TOKEN configurado
# ---------------------------------------------------------------------------

@SKIP_SIN_TOKEN
def test_live_poblacion_nacional():
    """Consulta real: población total nacional."""
    from src.integrations.inegi.inegi_client import InegiClient
    client = InegiClient()
    ind = client.get_indicador(CLAVE_POBLACION, GEO_NACIONAL)
    assert ind.ultimo_valor is not None
    assert ind.ultimo_valor > 100_000_000  # México tiene más de 100M


@SKIP_SIN_TOKEN
def test_live_chiapas():
    """Consulta real: población total Chiapas (07)."""
    from src.integrations.inegi.inegi_client import InegiClient
    client = InegiClient()
    ind = client.get_indicador(CLAVE_POBLACION, GEO_CHIAPAS)
    assert ind.ultimo_valor is not None
    assert ind.ultimo_valor > 4_000_000  # Chiapas tiene más de 4M


@SKIP_SIN_TOKEN
def test_live_tuxtla():
    """Consulta real: población total Tuxtla Gutiérrez (07101)."""
    from src.integrations.inegi.inegi_client import InegiClient
    client = InegiClient()
    ind = client.get_indicador(CLAVE_POBLACION, GEO_TUXTLA)
    # Puede devolver None si la API no tiene dato a nivel municipio
    # para esta clave — se acepta; lo importante es que no lanza excepción
    assert isinstance(ind, Indicador)


@SKIP_SIN_TOKEN
def test_live_resumen_tuxtla():
    """Consulta real: resumen_tuxtla() devuelve dict con claves esperadas."""
    from src.integrations.inegi.inegi_client import InegiClient
    client = InegiClient()
    resumen = client.resumen_tuxtla()
    assert resumen["geo"] == "07101"
    assert "poblacion_total" in resumen
    assert "viviendas_habitadas" in resumen
