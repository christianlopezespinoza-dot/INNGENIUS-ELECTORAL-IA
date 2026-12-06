"""Configuración de la integración INEGI para INNGENIUS Electoral IA.

El token se lee desde la variable de entorno INEGI_TOKEN.
Nunca hardcodear el token en código fuente.

Uso:
    export INEGI_TOKEN="cc9542f8-..."
    python3 -c "from config.inegi import cfg; print(cfg.token_ok)"
"""
from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path

# ---------------------------------------------------------------------------
# Indicadores BIE usados en el sistema
# ---------------------------------------------------------------------------
# Formato: {clave_bie: (nombre_corto, descripcion)}
INDICADORES = {
    "1002000001": ("poblacion_total",       "Población total"),
    "1002000041": ("poblacion_18_mas",      "Población de 18 años y más"),
    "1002000090": ("hablantes_indigena",    "Hablantes de lengua indígena"),
    "3105001001": ("viviendas_habitadas",   "Viviendas particulares habitadas"),
    "6207014002": ("grado_marginacion",     "Grado de marginación municipal"),
}

# Geografía por defecto para Chiapas y Tuxtla Gutiérrez
GEO_NACIONAL   = "00"        # Cobertura nacional
GEO_CHIAPAS    = "07"        # Entidad 07 Chiapas
GEO_TUXTLA     = "07101"     # Municipio 07101 Tuxtla Gutiérrez

# Parámetros de la API
API_BASE = (
    "https://www.inegi.org.mx/app/api/indicadores/"
    "desarrolladores/jsonxml/INDICATOR"
)
API_VERSION  = "2.0"
API_BANCO    = "BISE"
API_IDIOMA   = "es"
API_METADATOS = "true"
TIMEOUT_SEG  = 30
USER_AGENT   = "INNGENIUS-ELECTORAL-IA/1.0"

# Rutas de caché
CACHE_DIR = Path(__file__).resolve().parents[1] / "data" / "external" / "inegi"


@dataclass
class InegiConfig:
    """Configuración de la API INEGI leída desde el entorno."""

    token: str = field(default_factory=lambda: os.getenv("INEGI_TOKEN", ""))
    base_url: str = API_BASE
    version: str = API_VERSION
    banco: str = API_BANCO
    idioma: str = API_IDIOMA
    timeout: int = TIMEOUT_SEG
    user_agent: str = USER_AGENT
    cache_dir: Path = CACHE_DIR

    def __post_init__(self) -> None:
        self.cache_dir.mkdir(parents=True, exist_ok=True)

    @property
    def token_ok(self) -> bool:
        """True si el token tiene el formato UUID esperado."""
        import re
        return bool(re.fullmatch(
            r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}",
            self.token.lower(),
        ))

    def url(self, indicador: str, geo: str = GEO_NACIONAL) -> str:
        """Construye la URL de consulta para un indicador y geografía."""
        return (
            f"{self.base_url}/{indicador}/{self.idioma}/{geo}/"
            f"{self.idioma}/{self.banco}/{self.version}/{self.token}"
            f"?type=json"
        )


# Instancia global — se inicializa una sola vez
cfg = InegiConfig()
