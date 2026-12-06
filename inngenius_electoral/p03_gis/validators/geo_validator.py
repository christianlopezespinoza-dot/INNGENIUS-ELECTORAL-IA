"""Validador de integridad geoespacial para datos electorales.

Valida:
- Geometrías válidas (no nulas, no vacías, no auto-intersectadas)
- Coordenadas dentro del territorio de Chiapas
- Consistencia de secciones (entidad_id, municipio_id, clave_seccion)
- Ausencia de duplicados
- Cobertura de lista nominal
"""

from dataclasses import dataclass, field
from enum import Enum
from typing import List, Optional
from shapely import wkt
from shapely.geometry import shape
from shapely.validation import make_valid


# Bounding box aproximado de Chiapas (WGS84)
CHIAPAS_BBOX = {
    "lon_min": -93.5,
    "lon_max": -88.5,
    "lat_min": 14.5,
    "lat_max": 18.0,
}
CHIAPAS_ENTIDAD_ID = 7


class IssueSeverity(str, Enum):
    """Severidad de un hallazgo de validación."""
    ERROR = "ERROR"
    WARNING = "WARNING"
    INFO = "INFO"


@dataclass
class ValidationIssue:
    """Un hallazgo individual de validación.

    Attributes
    ----------
    clave_seccion:
        Sección donde se encontró el problema.
    code:
        Código identificador del tipo de problema.
    message:
        Descripción del problema.
    severity:
        Severidad: ERROR, WARNING o INFO.
    """

    clave_seccion: Optional[int]
    code: str
    message: str
    severity: IssueSeverity

    def to_dict(self) -> dict:
        """Serializa a diccionario."""
        return {
            "clave_seccion": self.clave_seccion,
            "code": self.code,
            "message": self.message,
            "severity": self.severity.value,
        }


@dataclass
class ValidationResult:
    """Resultado completo de una validación.

    Attributes
    ----------
    total_secciones:
        Total de secciones analizadas.
    validas:
        Secciones sin ningún ERROR.
    con_errores:
        Secciones con al menos un ERROR.
    con_warnings:
        Secciones con WARNING pero sin ERROR.
    issues:
        Lista completa de hallazgos.
    """

    total_secciones: int = 0
    validas: int = 0
    con_errores: int = 0
    con_warnings: int = 0
    issues: List[ValidationIssue] = field(default_factory=list)

    @property
    def paso(self) -> bool:
        """True si no hay ningún ERROR."""
        return self.con_errores == 0

    def errores(self) -> List[ValidationIssue]:
        """Filtra solo los issues de tipo ERROR."""
        return [i for i in self.issues if i.severity == IssueSeverity.ERROR]

    def warnings(self) -> List[ValidationIssue]:
        """Filtra solo los issues de tipo WARNING."""
        return [i for i in self.issues if i.severity == IssueSeverity.WARNING]

    def resumen(self) -> str:
        """Devuelve un resumen legible del resultado."""
        estado = "✅ VÁLIDO" if self.paso else "❌ CON ERRORES"
        return (
            f"{estado} | {self.total_secciones} secciones | "
            f"{self.validas} válidas | {self.con_errores} con errores | "
            f"{self.con_warnings} con warnings | {len(self.issues)} issues totales"
        )


class GeoValidator:
    """Valida la integridad geoespacial de un conjunto de secciones electorales.

    Reglas aplicadas
    ----------------
    GEO-001  Geometría nula o vacía
    GEO-002  Geometría inválida (auto-intersección, etc.)
    GEO-003  Coordenadas fuera del bounding box de Chiapas
    GEO-004  Área cero o negativa
    SEC-001  entidad_id distinta de 7 (Chiapas)
    SEC-002  clave_seccion duplicada
    SEC-003  lista_nominal igual a 0 en sección vigente
    SEC-004  municipio_id igual a 0
    """

    def __init__(self, entidad_esperada: int = CHIAPAS_ENTIDAD_ID):
        """Inicializa el validador.

        Parameters
        ----------
        entidad_esperada:
            Clave INEGI de la entidad a validar (default 7 = Chiapas).
        """
        self.entidad_esperada = entidad_esperada

    def validate(self, secciones: list) -> ValidationResult:
        """Valida una lista de SeccionGeo y devuelve el resultado.

        Parameters
        ----------
        secciones:
            Lista de objetos SeccionGeo a validar.
        """
        result = ValidationResult(total_secciones=len(secciones))
        claves_vistas: set = set()
        errores_por_seccion: set = set()
        warnings_por_seccion: set = set()

        for sec in secciones:
            issues_sec = []

            # SEC-001 — entidad_id
            if sec.entidad_id != self.entidad_esperada:
                issues_sec.append(ValidationIssue(
                    clave_seccion=sec.clave_seccion,
                    code="SEC-001",
                    message=f"entidad_id={sec.entidad_id} no corresponde a Chiapas ({self.entidad_esperada})",
                    severity=IssueSeverity.ERROR,
                ))

            # SEC-002 — duplicados
            if sec.clave_seccion in claves_vistas:
                issues_sec.append(ValidationIssue(
                    clave_seccion=sec.clave_seccion,
                    code="SEC-002",
                    message=f"clave_seccion={sec.clave_seccion} duplicada",
                    severity=IssueSeverity.ERROR,
                ))
            claves_vistas.add(sec.clave_seccion)

            # SEC-003 — lista nominal vacía en sección vigente
            if sec.esta_vigente and sec.lista_nominal == 0:
                issues_sec.append(ValidationIssue(
                    clave_seccion=sec.clave_seccion,
                    code="SEC-003",
                    message="Lista nominal = 0 en sección VIGENTE",
                    severity=IssueSeverity.WARNING,
                ))

            # SEC-004 — municipio_id nulo
            if sec.municipio_id == 0:
                issues_sec.append(ValidationIssue(
                    clave_seccion=sec.clave_seccion,
                    code="SEC-004",
                    message="municipio_id = 0 (sin asignar)",
                    severity=IssueSeverity.ERROR,
                ))

            # Validaciones geométricas (solo si tiene geometría)
            if sec.tiene_geometria():
                issues_sec.extend(self._validate_geometry(sec))

            # Clasifica la sección
            tiene_error = any(i.severity == IssueSeverity.ERROR for i in issues_sec)
            tiene_warning = any(i.severity == IssueSeverity.WARNING for i in issues_sec)

            if tiene_error:
                errores_por_seccion.add(sec.clave_seccion)
            elif tiene_warning:
                warnings_por_seccion.add(sec.clave_seccion)

            result.issues.extend(issues_sec)

        result.con_errores = len(errores_por_seccion)
        result.con_warnings = len(warnings_por_seccion - errores_por_seccion)
        result.validas = result.total_secciones - result.con_errores - result.con_warnings
        return result

    def _validate_geometry(self, sec) -> List[ValidationIssue]:
        """Valida la geometría de una SeccionGeo."""
        issues = []

        try:
            geom = wkt.loads(sec.geometry_wkt)
        except Exception as e:
            issues.append(ValidationIssue(
                clave_seccion=sec.clave_seccion,
                code="GEO-001",
                message=f"Geometría no parseable: {e}",
                severity=IssueSeverity.ERROR,
            ))
            return issues

        # GEO-001 — geometría vacía
        if geom is None or geom.is_empty:
            issues.append(ValidationIssue(
                clave_seccion=sec.clave_seccion,
                code="GEO-001",
                message="Geometría nula o vacía",
                severity=IssueSeverity.ERROR,
            ))
            return issues

        # GEO-002 — geometría inválida
        if not geom.is_valid:
            issues.append(ValidationIssue(
                clave_seccion=sec.clave_seccion,
                code="GEO-002",
                message=f"Geometría inválida (shapely): {geom.is_valid}",
                severity=IssueSeverity.WARNING,
            ))

        # GEO-003 — fuera del bbox de Chiapas
        bounds = geom.bounds  # (minx, miny, maxx, maxy)
        if (bounds[0] < CHIAPAS_BBOX["lon_min"] or bounds[2] > CHIAPAS_BBOX["lon_max"]
                or bounds[1] < CHIAPAS_BBOX["lat_min"] or bounds[3] > CHIAPAS_BBOX["lat_max"]):
            issues.append(ValidationIssue(
                clave_seccion=sec.clave_seccion,
                code="GEO-003",
                message=f"Geometría fuera del bbox de Chiapas: {bounds}",
                severity=IssueSeverity.WARNING,
            ))

        # GEO-004 — área cero
        if geom.area == 0:
            issues.append(ValidationIssue(
                clave_seccion=sec.clave_seccion,
                code="GEO-004",
                message="Área de la geometría es 0",
                severity=IssueSeverity.ERROR,
            ))

        return issues
