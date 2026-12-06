# INNGENIUS ELECTORAL IA — Canvas del Proyecto

> Versión: 1.0 — Generado el 2026-11-06 desde el Archivo Maestro de Documentación (export Notion v1.1) y el estado actual del repositorio.

---

## 1. Propósito

Plataforma de gestión administrativa y análisis electoral para **Chiapas — Elecciones 2027**, con la **sección electoral** como unidad territorial fundamental.

El sistema debe gestionar estructura de campaña, responsables, representantes generales y ante casillas, cobertura de vacantes y preparación de datos para procedimientos oficiales de acreditación ante el INE. Principio rector de ingeniería:

> El objetivo no es tener un sistema que funcione cuando todo sale bien. Es tener un sistema diseñado para seguir operando, proteger la información y recuperarse cuando algo sale mal.

---

## 2. Gobierno vigente

| Frente | Código | Prioridad | Estado |
|--------|--------|-----------|--------|
| Auditoría Arquitectónica | P01 | **P0 crítica** | **Activo — único frente principal** |
| Ingeniería Python | P02 | — | Concluido — conservar como evidencia |
| Geografía e Inteligencia Electoral (GIS) | P03 | P1 | Diseñado — pendiente de activación |
| Inteligencia Electoral | P04 | P1 | Pendiente de activación |
| Jurídico-Electoral y Cumplimiento Normativo | ST09 | Transversal | Diseñado — pendiente de activación |

**Regla de gobierno:** no activar unidades, cambiar prioridades ni modificar el repositorio sin autorización explícita.

---

## 3. Arquitectura del repositorio

```
INNGENIUS-ELECTORAL-IA/
│
├── inngenius_code_checker/     ← Paquete Python activo (P02 — concluido)
│   ├── models.py               Dataclasses: Issue, CheckResult, Report, Severity
│   ├── rules.py                5 reglas AST + motor de puntuación
│   ├── checker.py              CodeChecker: check_file / check_directory / check_source_string
│   └── cli.py                  CLI operativo: subcomandos file / dir
│
├── tests/                      Suite pytest — 21 casos, 100% verde
│   ├── test_models.py
│   ├── test_rules.py
│   └── test_checker.py
│
├── demo_samples/
│   ├── bad_example.py          os.system → SECURITY_001 (ERROR)
│   └── reproducible_example.py random.seed → ejemplo correcto
│
├── docs/
│   ├── CANVAS.md               ← este archivo
│   └── TECHNICAL.md            Placeholder — pendiente de contenido
│
├── Notion/                     Export del Archivo Maestro (fuente documental)
├── .github/workflows/ci.yml    CI/CD — matrix Python 3.10/3.11/3.12
├── pyproject.toml              v0.1.0 — entry point: inngenius-check
├── requirements.txt            pytest
└── README.md                   Pendiente de contenido
```

---

## 4. Motor de reglas (inngenius_code_checker)

| Regla | Qué detecta | Severidad | Penalización |
|-------|-------------|-----------|-------------|
| `SYNTAX_001` | Sintaxis Python inválida | ERROR | −15 |
| `SECURITY_001` | `os.system` | ERROR | −15 |
| `SECURITY_001` | `eval` | CRITICAL | −30 |
| `REPRO_001` | `random.randint`/`random.random` sin `random.seed()` | ERROR | −15 |
| `PATH_001` | Rutas absolutas `/home/...` | WARNING | −5 |
| `STYLE_001` | Funciones públicas sin docstring | INFO | −2 |

**Puntuación:** parte de 100, acumula penalizaciones. Pasa si score ≥ 70 **y** sin ERROR/CRITICAL.

**CLI disponible:**
```bash
inngenius-check file <ruta.py> [--threshold N] [--json]
inngenius-check dir  <directorio> [--threshold N] [--pattern GLOB] [--no-recursive] [--json]
```

---

## 5. Entorno técnico de referencia

| Componente | Versión |
|------------|---------|
| Dispositivo | Xiaomi POCO X6 Pro 5G |
| Sistema operativo | Android 16 / HyperOS 3.0.10.0.WNLMIXM |
| Entorno de desarrollo | Termux + Ubuntu Proot-Distro |
| Agente de código | OpenCode 1.19.5 |
| Python objetivo | ≥ 3.10 |
| Python actual (máquina) | 3.14.8 |
| Gestión de paquetes | pip + venv (`.venv/`) |

---

## 6. Requisitos funcionales capturados

Estos requisitos describen objetivos de producto. Su inclusión no autoriza implementación ni modifica el frente P01.

- Gestión de campaña y estructura electoral.
- Registro y asignación de responsables por sección.
- Registro de representantes generales y ante casillas (propietarios y suplentes).
- Consulta de cobertura, vacantes y pendientes.
- Preparación y exportación de datos para acreditación oficial ante el INE.
- Gestión de propietarios y suplentes por casilla.

---

## 7. Riesgos e incidencias registrados

| ID | Título | Tipo | Estado | Impacto |
|----|--------|------|--------|---------|
| RSK-1 | `pyproject.toml` divergentes — versión canónica sin resolver | Riesgo | **Mitigado** (v0.1.0 definida en este repo) | Builds inconsistentes entre entornos |
| RSK-2 | `lines_of_code` devuelve `0` en todos los archivos | Defecto | **Identificado** — pendiente de corrección | Métrica LOC incorrecta en reportes |
| RSK-3 | Intérprete Python 3.14 desde Termux mezclado con Ubuntu Proot | Incidencia | Identificado | Resultados de pytest potencialmente no atribuibles al entorno correcto |
| RSK-4 | Datos electorales personales o sensibles en modelos externos | Riesgo de privacidad | Control definido | Exposición de datos confidenciales de campaña |

---

## 8. Decisiones de diseño registradas

| ID | Decisión | Justificación |
|----|----------|---------------|
| DEC-1 | MODEL LAB separado del repositorio electoral | Evitar contaminación de datos y permisos cruzados |
| DEC-2 | AST sobre regex para análisis de código | Mayor precisión; resistente a ofuscación superficial |
| DEC-3 | Score numérico en lugar de pass/fail binario | Permite priorizar deuda técnica de forma gradual |
| DEC-4 | `check_source_string` como método de primera clase | Facilita pruebas y uso en pipelines sin I/O |
| DEC-5 | Severidades acumulables con piso en 0 | Sin posibilidad de "pasar acumulando errores críticos" |
| DEC-6 | SQLite + JSONL + SHA-256 + Git para MODEL LAB | Infraestructura mínima, local y trazable |
| DEC-7 | Sección electoral como unidad territorial fundamental | Alineado con estructura oficial del INE / IEPC |

---

## 9. Pendientes activos (acciones registradas)

| Acción | Frente | Prioridad | Estado |
|--------|--------|-----------|--------|
| Auditoría de los seis agentes especializados originales | P01 | P0 | En curso |
| Revisar, secuenciar y aprobar PCOM + Estándar INNGENIUS 10/10 | P01 | P0 | Pendiente |
| Corregir `lines_of_code` → RSK-2 | P01 (Code Checker) | P1 | Pendiente |
| Completar `docs/TECHNICAL.md` y `README.md` | Documentación | P1 | Pendiente |
| Verificar respuesta del IEPC Chiapas y confirmar suscripción a datos | P03/ST09 | P1 | Pendiente |
| Normalizar intérprete Python (Termux vs Proot) → RSK-3 | Entorno | P1 | Pendiente |
| Incorporar 23 archivos originales de Drive a la documentación | Documentación | P2 | Bloqueado — sin acceso |
| Activar P03 — Geografía e Inteligencia Electoral (GIS) | P03 | P1 | Pendiente autorización |
| Activar P04 — Inteligencia Electoral | P04 | P1 | Pendiente autorización |
| Activar ST09 — Jurídico-Electoral y Cumplimiento Normativo | ST09 | Transversal | Pendiente autorización |

---

## 10. INNGENIUS MODEL LAB — Resultados (referencia)

Laboratorio separado. Evalúa modelos disponibles en OpenCode para construir un **INNGENIUS Intelligent Model Router**.

### Challenge 01 — Cálculo de factura
- Alcance: corregir cálculo de subtotal (precio × cantidad).
- Restricción: solo modificar `invoice.py`.
- Resultado: **empate técnico** — GLM y DeepSeek Default produjeron la corrección equivalente; ambos terminaron 3/3.

### Challenge 02 — Cálculo robusto de órdenes
Baseline: 13 pruebas (2 pasaban, 10 fallaban, 1 error).

| Ejecución | Funcionales | Resistencia | Build | Modalidad |
|-----------|-------------|-------------|-------|-----------|
| GLM-5.3-Flash Free | 13/13 | 5/5 | 2:08 | Autónoma |
| DeepSeek V4.1 Flash Default | 13/13 | 4/5 | 2:45 | Autónoma |
| DeepSeek V4.1 Flash High | 13/13 | 5/5 | 3:19 | **Investigativa** (acceso cruzado registrado) |

Siguiente paso registrado: ejecutar Challenge 02 con perfil **Max** en entorno limpio y luego con **DSL**.

### Clasificación de modelos activos
| Perfil | Uso propuesto |
|--------|--------------|
| DSL (DeepSeek Low) | Tareas simples y repetitivas de bajo riesgo |
| DSD (DeepSeek Default) | Programación habitual y complejidad media |
| DSH (DeepSeek High) | Problemas complejos y depuración difícil |
| DSM (DeepSeek Max) | Máxima complejidad; uso reservado |
| GLM-5.3-Flash | Alternativa independiente por tareas |

---

## 11. Principios no negociables

1. **Continuidad operativa** — el sistema debe sobrevivir y recuperarse de fallos.
2. **Integridad de datos** — ningún dato electoral se modifica sin trazabilidad.
3. **Seguridad desde el diseño** — datos confidenciales de campaña nunca en modelos externos sin controles.
4. **Trazabilidad total** — cambios, fuentes, decisiones y resultados documentados y verificables.
5. **El Día D es un escenario crítico** — tolerancia a fallos y disponibilidad no son opcionales.
6. **Datos de prueba ≠ datos oficiales** — separación estricta en todo momento.
7. **Normativa vigente** — no afirmar cumplimiento legal sin revisión competente; fuentes oficiales y trazables.

---

## 12. Roadmap

```
FASE 0 — Fundamentos técnicos (COMPLETADA con este commit)
  ✅ inngenius_code_checker funcional con 5 reglas AST
  ✅ Suite pytest — 21 casos, 100% verde
  ✅ CLI operativo: inngenius-check file / dir
  ✅ pyproject.toml completo — versión 0.1.0
  ✅ CI/CD corregido — matrix 3.10/3.11/3.12

FASE 1 — Auditoría Arquitectónica (P01 — EN CURSO)
  ⬜ Auditoría de los seis agentes especializados
  ⬜ Revisar y aprobar PCOM v0.1
  ⬜ Corregir RSK-2 (lines_of_code = 0)
  ⬜ Normalizar entorno Python (RSK-3)
  ⬜ Completar README.md y TECHNICAL.md

FASE 2 — Datos electorales (P03 — pendiente activación)
  ⬜ Cartografía oficial de secciones electorales (Chiapas)
  ⬜ Modelos de datos: sección, casilla, responsable, representante
  ⬜ Importación y validación de padrones oficiales
  ⬜ Trazabilidad de vigencias territoriales

FASE 3 — Gestión administrativa (P04 — pendiente activación)
  ⬜ Registro de representantes generales y ante casillas
  ⬜ Propietarios y suplentes por casilla
  ⬜ Consulta de cobertura y vacantes
  ⬜ Exportación de datos para acreditación INE

FASE 4 — Inteligencia Electoral (P04 — pendiente activación)
  ⬜ Estadísticas de participación por sección
  ⬜ Detección de anomalías en actas
  ⬜ Visualización geoespacial (Tuxtla Gutiérrez)
  ⬜ Modelos predictivos por sección

FASE 5 — Plataforma y cumplimiento (ST09 — pendiente activación)
  ⬜ Revisión jurídico-electoral y normativa IEPC/INE
  ⬜ API o dashboard operativo
  ⬜ Reportes automatizados para Día D
```

---

*Fuente: Archivo Maestro INNGENIUS (export Notion v1.1, 2026-11-04/06) + estado del repositorio verificado localmente.*
*Este canvas no constituye autorización de implementación ni modifica las prioridades de gobierno. P01 permanece como único frente principal activo.*
