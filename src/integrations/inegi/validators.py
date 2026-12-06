"""Validadores para la integración INEGI.

Verifican la estructura de las respuestas y los parámetros de entrada
antes de procesarlos. No lanzan excepciones — devuelven listas de
errores para que el cliente decida cómo manejarlos.
"""
from __future__ import annotations

import re
from typing import List, Tuple

# Formato UUID del token INEGI
_TOKEN_RE = re.compile(
    r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$"
)

# Claves geográficas válidas: 00, 07, 07101, etc.
_GEO_RE = re.compile(r"^\d{2}(\d{3})?$")

# Claves BIE: 10 dígitos numéricos
_INDICADOR_RE = re.compile(r"^\d{10}$")


def validar_token(token: str) -> List[str]:
    """Valida el formato del token INEGI.

    Returns
    -------
    List[str]:
        Lista de errores. Vacía si el token es válido.
    """
    errores: List[str] = []
    if not token:
        errores.append("TOKEN_VACIO: el token INEGI no está configurado")
    elif not _TOKEN_RE.match(token.lower()):
        errores.append(
            f"TOKEN_FORMATO: el token '{token[:8]}...' no tiene formato UUID válido"
        )
    return errores


def validar_indicador_id(clave: str) -> List[str]:
    """Valida que la clave BIE tenga 10 dígitos numéricos.

    Returns
    -------
    List[str]:
        Lista de errores. Vacía si la clave es válida.
    """
    errores: List[str] = []
    if not clave:
        errores.append("INDICADOR_VACIO: la clave del indicador está vacía")
    elif not _INDICADOR_RE.match(clave):
        errores.append(
            f"INDICADOR_FORMATO: '{clave}' — se esperan 10 dígitos numéricos"
        )
    return errores


def validar_geo(geo: str) -> List[str]:
    """Valida la clave geográfica INEGI.

    Formatos aceptados:
      '00'      → nacional
      '07'      → entidad (Chiapas)
      '07101'   → municipio (Tuxtla Gutiérrez)

    Returns
    -------
    List[str]:
        Lista de errores. Vacía si la clave es válida.
    """
    errores: List[str] = []
    if not geo:
        errores.append("GEO_VACIA: la clave geográfica está vacía")
    elif not _GEO_RE.match(geo):
        errores.append(
            f"GEO_FORMATO: '{geo}' — se esperan 2 dígitos (entidad) "
            "o 5 dígitos (municipio)"
        )
    return errores


def validar_respuesta(data: dict) -> List[str]:
    """Valida la estructura de la respuesta JSON de la API BISE.

    Verifica:
    - Que sea un dict con clave 'Series'
    - Que 'Series' sea una lista no vacía
    - Que cada serie tenga 'INDICADOR' y 'OBSERVATIONS'
    - Que cada observación tenga 'TIME_PERIOD' y 'OBS_VALUE'

    Returns
    -------
    List[str]:
        Lista de errores encontrados. Vacía si la respuesta es válida.
    """
    errores: List[str] = []

    if not isinstance(data, dict):
        errores.append("RESPUESTA_TIPO: se esperaba un dict")
        return errores

    series = data.get("Series")
    if series is None:
        errores.append("RESPUESTA_SIN_SERIES: la respuesta no contiene 'Series'")
        return errores

    if not isinstance(series, list):
        errores.append("SERIES_TIPO: 'Series' debe ser una lista")
        return errores

    if len(series) == 0:
        errores.append("SERIES_VACIA: la lista 'Series' está vacía")
        return errores

    for i, serie in enumerate(series):
        if not isinstance(serie, dict):
            errores.append(f"SERIE[{i}]_TIPO: se esperaba un dict")
            continue

        if "INDICADOR" not in serie:
            errores.append(f"SERIE[{i}]_SIN_INDICADOR: falta clave 'INDICADOR'")

        obs_list = serie.get("OBSERVATIONS")
        if obs_list is None:
            errores.append(
                f"SERIE[{i}]_SIN_OBSERVATIONS: falta clave 'OBSERVATIONS'"
            )
            continue

        if not isinstance(obs_list, list):
            errores.append(f"SERIE[{i}]_OBSERVATIONS_TIPO: debe ser una lista")
            continue

        for j, obs in enumerate(obs_list):
            if not isinstance(obs, dict):
                errores.append(f"OBS[{i}][{j}]_TIPO: se esperaba un dict")
                continue
            if "TIME_PERIOD" not in obs:
                errores.append(
                    f"OBS[{i}][{j}]_SIN_TIME_PERIOD: falta 'TIME_PERIOD'"
                )
            if "OBS_VALUE" not in obs:
                errores.append(
                    f"OBS[{i}][{j}]_SIN_OBS_VALUE: falta 'OBS_VALUE'"
                )

    return errores


def validar_parametros(
    clave: str, geo: str, token: str
) -> Tuple[bool, List[str]]:
    """Valida todos los parámetros de una consulta en un solo llamado.

    Returns
    -------
    (valido, errores):
        valido  — True si no hay ningún error.
        errores — lista de mensajes de error.
    """
    errores = (
        validar_indicador_id(clave)
        + validar_geo(geo)
        + validar_token(token)
    )
    return len(errores) == 0, errores
