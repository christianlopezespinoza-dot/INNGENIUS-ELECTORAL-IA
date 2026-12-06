"""Cliente para la API de Indicadores INEGI (BISE/BIE).

Uso básico:
    import os
    os.environ["INEGI_TOKEN"] = "cc9542f8-..."

    from src.integrations.inegi import InegiClient
    client = InegiClient()

    # Población total nacional
    ind = client.get_indicador("1002000001")
    print(ind.ultimo_valor, ind.ultimo_periodo)

    # Indicadores de Tuxtla Gutiérrez
    ind = client.get_indicador("1002000001", geo="07101")

    # Lote de indicadores electorales para Chiapas
    resultado = client.get_indicadores_electorales(geo="07")
"""
from __future__ import annotations

import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Dict, List, Optional

# Importación relativa o absoluta según el contexto de ejecución
try:
    from .indicators import Indicador
    from .validators import validar_parametros, validar_respuesta
except ImportError:
    from indicators import Indicador          # type: ignore
    from validators import validar_parametros, validar_respuesta  # type: ignore

try:
    from config.inegi import cfg, INDICADORES, GEO_NACIONAL
except ImportError:
    # Fallback si se ejecuta fuera del paquete raíz
    _ROOT = Path(__file__).resolve().parents[4]
    sys.path.insert(0, str(_ROOT))
    from config.inegi import cfg, INDICADORES, GEO_NACIONAL  # type: ignore


class InegiAPIError(Exception):
    """Error de la API INEGI con código HTTP y mensaje."""
    def __init__(self, codigo: int, mensaje: str) -> None:
        self.codigo = codigo
        super().__init__(f"HTTP {codigo}: {mensaje}")


class InegiClient:
    """Cliente de la API BISE/BIE del INEGI con caché local.

    Parameters
    ----------
    token:
        Token de la API. Si no se pasa, se lee de la variable de
        entorno INEGI_TOKEN.
    usar_cache:
        Si True, guarda y lee respuestas en data/external/inegi/.
        Útil para desarrollo offline y para evitar llamadas repetidas.
    ttl_cache_horas:
        Horas de validez del caché. Default: 24.
    """

    def __init__(
        self,
        token: Optional[str] = None,
        usar_cache: bool = True,
        ttl_cache_horas: int = 24,
    ) -> None:
        self._token = token or cfg.token
        self._usar_cache = usar_cache
        self._ttl_seg = ttl_cache_horas * 3600
        self._cache_dir = cfg.cache_dir

        errores = []
        import re
        if not re.fullmatch(
            r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}",
            self._token.lower(),
        ):
            errores.append(f"TOKEN_FORMATO: '{self._token[:8]}...' no es UUID válido")
        if errores:
            raise ValueError(f"InegiClient: {'; '.join(errores)}")

    # ------------------------------------------------------------------
    # API pública
    # ------------------------------------------------------------------

    def get_indicador(
        self,
        clave: str,
        geo: str = GEO_NACIONAL,
    ) -> Indicador:
        """Consulta un indicador BIE para una geografía.

        Parameters
        ----------
        clave:
            Clave BIE de 10 dígitos (ej. '1002000001').
        geo:
            Clave geográfica INEGI: '00' nacional, '07' Chiapas,
            '07101' Tuxtla Gutiérrez.

        Returns
        -------
        Indicador:
            Objeto con la serie de observaciones parseada.

        Raises
        ------
        ValueError:
            Si los parámetros son inválidos.
        InegiAPIError:
            Si la API devuelve un error HTTP.
        """
        valido, errores = validar_parametros(clave, geo, self._token)
        if not valido:
            raise ValueError(f"Parámetros inválidos: {'; '.join(errores)}")

        nombre = INDICADORES.get(clave, (clave, ""))[0]

        # Intentar desde caché
        if self._usar_cache:
            cached = self._leer_cache(clave, geo)
            if cached is not None:
                return Indicador.desde_api(cached, clave, geo, nombre)

        # Llamada a la API
        raw = self._llamar_api(clave, geo)

        # Guardar en caché
        if self._usar_cache:
            self._guardar_cache(clave, geo, raw)

        series = raw.get("Series", [])
        if not series:
            raise InegiAPIError(200, f"Sin datos para indicador {clave} geo {geo}")

        return Indicador.desde_api(series[0], clave, geo, nombre)

    def get_indicadores_electorales(
        self, geo: str = GEO_NACIONAL
    ) -> Dict[str, Indicador]:
        """Consulta el lote de indicadores electorales definido en config.

        Parameters
        ----------
        geo:
            Clave geográfica. Default: nacional.

        Returns
        -------
        Dict[str, Indicador]:
            Diccionario {nombre_corto: Indicador}.
            Las claves que fallen se omiten (no abortan el lote).
        """
        resultado: Dict[str, Indicador] = {}
        for clave, (nombre, _) in INDICADORES.items():
            try:
                ind = self.get_indicador(clave, geo)
                resultado[nombre] = ind
            except (InegiAPIError, ValueError, Exception) as exc:
                print(f"  [WARN] {nombre} ({clave}): {exc}", file=sys.stderr)
            # Pausa cortés entre llamadas
            time.sleep(0.3)
        return resultado

    def resumen_tuxtla(self) -> dict:
        """Indicadores electorales clave para Tuxtla Gutiérrez (07101).

        Consulta población total, población 18+, viviendas habitadas
        y los devuelve en un dict listo para usar en el GIS.
        No lanza excepción si un indicador falla — devuelve None para
        ese campo.
        """
        claves_tuxtla = {
            "1002000001": "poblacion_total",
            "1002000041": "poblacion_18_mas",
            "3105001001": "viviendas_habitadas",
        }
        resumen: dict = {
            "geo": "07101",
            "municipio": "Tuxtla Gutiérrez",
            "entidad": "Chiapas",
        }
        for clave, nombre in claves_tuxtla.items():
            try:
                ind = self.get_indicador(clave, geo="07101")
                resumen[nombre] = ind.ultimo_valor
                resumen[f"{nombre}_periodo"] = ind.ultimo_periodo
            except Exception as exc:
                resumen[nombre] = None
                resumen[f"{nombre}_periodo"] = None
                print(f"  [WARN] {nombre}: {exc}", file=sys.stderr)
        return resumen

    # ------------------------------------------------------------------
    # Internos
    # ------------------------------------------------------------------

    def _url(self, clave: str, geo: str) -> str:
        """Construye la URL de la API BISE."""
        return (
            f"{cfg.base_url}/{clave}/{cfg.idioma}/{geo}/"
            f"{cfg.idioma}/{cfg.banco}/{cfg.version}/{self._token}"
            f"?type=json"
        )

    def _llamar_api(self, clave: str, geo: str) -> dict:
        """Llama a la API y devuelve el JSON parseado."""
        url = self._url(clave, geo)
        req = urllib.request.Request(
            url, headers={"User-Agent": cfg.user_agent}
        )
        try:
            with urllib.request.urlopen(req, timeout=cfg.timeout) as resp:
                data = json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            raise InegiAPIError(e.code, e.reason) from e
        except urllib.error.URLError as e:
            raise InegiAPIError(0, str(e.reason)) from e

        errores = validar_respuesta(data)
        if errores:
            # Respuesta con estructura inesperada — se devuelve igual
            # para que el caller decida; solo se advierte
            print(
                f"  [WARN] validar_respuesta {clave}/{geo}: {errores}",
                file=sys.stderr,
            )
        return data

    # ------------------------------------------------------------------
    # Caché
    # ------------------------------------------------------------------

    def _ruta_cache(self, clave: str, geo: str) -> Path:
        return self._cache_dir / f"{clave}_{geo}.json"

    def _leer_cache(self, clave: str, geo: str) -> Optional[dict]:
        """Lee la respuesta cacheada si existe y no ha expirado."""
        ruta = self._ruta_cache(clave, geo)
        if not ruta.exists():
            return None
        edad = time.time() - ruta.stat().st_mtime
        if edad > self._ttl_seg:
            return None
        try:
            with ruta.open(encoding="utf-8") as f:
                data = json.load(f)
            series = data.get("Series", [])
            return series[0] if series else None
        except Exception:
            return None

    def _guardar_cache(self, clave: str, geo: str, data: dict) -> None:
        """Guarda la respuesta completa en caché."""
        ruta = self._ruta_cache(clave, geo)
        try:
            with ruta.open("w", encoding="utf-8") as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
        except Exception as exc:
            print(f"  [WARN] No se pudo guardar caché {ruta}: {exc}",
                  file=sys.stderr)
