# Inventario técnico y clasificación documental — Code Checker V2

# Propósito

Registrar el inventario y la clasificación técnica de la copia de INNGENIUS Code Checker V2 en Dropbox. Este documento distingue evidencia observada, declaraciones contenidas en los documentos recibidos y verificaciones todavía pendientes.

# Ubicación y alcance

- Carpeta original en Dropbox: `/INNGENIUS_CODE_CHECKER_V2/`
- Copia de resguardo inspeccionada: `/INNGENIUS/01_PROYECTOS/INNGENIUS_CODE_CHECKER_V2/00_ORIGINALES_RECIBIDOS/INNGENIUS_CODE_CHECKER_V2/`
- Fecha de inspección: 2026-11-04.
- Alcance: inventario recursivo, metadatos de archivos y lectura de siete documentos/configuraciones representativos.
- No se movió, renombró, sobrescribió ni eliminó ningún archivo.

# Resultado del inventario

La copia inspeccionada contiene 24 archivos y 6 carpetas. El inventario del origen también fue consultado y muestra la misma estructura, nombres y tamaños para los elementos listados.

Carpetas:

- `.github/`
- `.github/workflows/`
- `docs/`
- `inngenius_code_checker/`
- `tests/`
- `demo_samples/`

Clasificación de los 24 archivos:

| Categoría | Cantidad | Componentes |
| --- | --- | --- |
| Código fuente declarado | 5 | `__init__.py.docx`, `models.py.docx`, `rules.py.docx`, `checker.py.docx`, `cli.py.docx` |
| Pruebas | 9 | 8 archivos `test_*.py.docx` y `tests/__init__.py.docx` |
| Ejemplos | 2 | `bad_example.py.docx`, `reproducible_example.py.docx` |
| Documentación técnica | 3 | `CHANGELOG.md.docx`, `TECHNICAL.md.docx`, `AUDIT_NOTES.md.docx` |
| Integración continua | 1 | `.github/workflows/ci.yml.docx` |
| Configuración | 2 | `pyproject.toml.docx`, `requirements.txt.docx` |
| Documentación raíz | 2 | `README.md.docx`, `ENTREGA_V2.md.docx` |
| **Total** | **24** |  |

# Hallazgos de lectura documental

Se inspeccionaron: `README.md.docx`, `ENTREGA_V2.md.docx`, `docs/TECHNICAL.md.docx`, `docs/AUDIT_NOTES.md.docx`, `docs/CHANGELOG.md.docx`, `pyproject.toml.docx` y `requirements.txt.docx`.

1. **Formato recibido:** todos los archivos listados conservan extensión final `.docx`, incluidos los que por nombre parecen ser Python, Markdown, TOML, TXT o YAML. La lectura de contenido permite conocer texto extraído, pero no acredita que sean archivos fuente ejecutables en formato nativo. No retirar extensiones ni convertirlos sin un procedimiento de recuperación controlado.
2. **Diferencia de conteo:** `ENTREGA_V2.md.docx` declara 23 archivos. El inventario recursivo observado contiene 24; la diferencia se explica en el desglose visible por nueve entradas en `tests/` (ocho archivos de pruebas y `__init__.py.docx`), mientras la documentación describe ocho entradas. Reconciliar contra el contenido original antes de cerrar el expediente.
3. **Pruebas:** la documentación declara 48 tests (21 originales y 27 añadidos), pero también declara expresamente que `pytest -v` y los smoke tests de CLI no se ejecutaron en el entorno de generación. Por tanto, 48 es un total declarado, no un resultado de ejecución verificado para esta copia.
4. **Alcance funcional declarado:** analizador estático Python con reglas PATH_001, SECURITY_001, REPRO_001 y STYLE_001; CLI, métricas LOC, serialización y manejo de errores IO. Son especificaciones descritas por la documentación, no validaciones funcionales independientes.
5. **Limitaciones declaradas:** alias de alias no rastreados, `from random import *` no rastreado, detección parcial de ciertos usos de NumPy, supuestos sobre `seed()` y conteo limitado de comentarios.

# Estado de verificación

| Control | Resultado | Alcance |
| --- | --- | --- |
| Existencia de la ruta de copia | Verificado | Listado de Dropbox |
| Inventario recursivo de la copia | Verificado | 24 archivos, 6 carpetas |
| Inventario del origen | Consultado | Estructura, nombres y tamaños observados |
| Lectura de documentos representativos | Verificado | 7 documentos/configuraciones |
| Igualdad criptográfica origen-copia | Pendiente | No se calcularon hashes SHA-256 |
| Integridad binaria/estructura DOCX | Pendiente | No se descargaron y validaron los bytes de todos los archivos |
| Recuperación de código fuente nativo | Pendiente | Requiere procedimiento separado |
| Ejecución de pytest y CLI | Pendiente | No ejecutada en esta inspección |

# Clasificación operativa recomendada

- **00_ORIGINALES_RECIBIDOS:** conservar la copia actual sin cambios.
- **01_INVENTARIO_Y_EVIDENCIAS:** alojar este inventario y futuras evidencias de integridad.
- **02_COPIA_DE_TRABAJO:** crear solo cuando se apruebe una recuperación controlada de los documentos a formatos nativos.
- **03_VALIDACION:** reservar para resultados reales de pruebas, logs y revisión funcional.

La estructura anterior es una propuesta de organización futura; no se han creado esas carpetas adicionales.

# Próximos pasos

1. Definir y ejecutar un método de verificación de integridad origen-copia, preferentemente SHA-256 sobre los bytes descargados, sin alterar los originales.
2. Examinar cómo se generaron los DOCX y si contienen código fuente en texto plano, documentos Word con formato o ambos.
3. Preparar una copia de trabajo separada y recuperar extensiones/formato solo con evidencia y registro de correspondencia.
4. Ejecutar instalación, pruebas y CLI en un entorno aislado; conservar salidas reales.
5. Actualizar el expediente con resultados y hashes. No declarar V2 ejecutable, integrada o aprobada hasta completar las verificaciones.

# Restricciones

- Preservar los originales de Dropbox.
- No cambiar extensiones en la carpeta de resguardo.
- No ejecutar código recibido antes de inspección y aislamiento.
- No incorporar este expediente al repositorio electoral ni al Audit Engine.
- No almacenar credenciales, tokens ni secretos.