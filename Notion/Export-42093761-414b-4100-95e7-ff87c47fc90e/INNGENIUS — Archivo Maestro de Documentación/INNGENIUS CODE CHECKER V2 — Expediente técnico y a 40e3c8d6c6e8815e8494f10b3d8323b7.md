# INNGENIUS CODE CHECKER V2 — Expediente técnico y auditoría

# Propósito del expediente

Conservar el historial técnico disponible del Code Checker V2 y de la recuperación/auditoría realizada en el entorno INNGENIUS. Este documento registra evidencia y pendientes; no autoriza cambios al repositorio electoral ni al Audit Engine.

# Contexto de repositorio y entorno

- Repositorio privado: INNGENIUS-ELECTORAL-IA.
- Clonado y ejecutado desde Termux en Android.
- Entorno observado en una sesión: Python 3.14.8 y pytest 9.2.0.
- Autenticación Git mediante PAT. **No almacenar el token ni credenciales en Notion.**
- `git pull origin main` devolvió `Already up to date`.
- Una ejecución reportada el 2026-11-02 obtuvo 21 pruebas aprobadas, 0 fallidas, en 0.07 s.
- Se observó advertencia `PytestRemovedIn10Warning` relacionada con AnyIO.

# Code Checker V2 — recuperación aislada

Se trabajó en una recuperación V2 aislada bajo `CCV2_RECOVERY_TEST`, sin sustituir ni sobrescribir V1.

## Evidencia disponible

- `models_reconstructed.py` compiló correctamente.
- 7/7 pruebas de ese módulo pasaron.
- Compatibilidad con `checker.py` e integración completa quedaron pendientes.

## Especificación V2 registrada

Componentes previstos:

- `models.py`
- `rules.py`
- `checker.py`
- `cli.py`

Reglas identificadas:

- PATH_001
- SECURITY_001
- REPRO_001
- STYLE_001

Criterios y contratos registrados:

- LOC separadas.
- Score de 0 a 100.
- Códigos IO_001 a IO_005.
- CLI con códigos de salida 0/1/2.
- Sin dependencias externas.
- Se detectó una deuda de compatibilidad entre Python 3.10+ y CI Python 3.8.

# Auditoría V2 — 2026-11-02

Notas de auditoría:

- Preservar V1.
- Requisitos H-001 a H-008.
- Se identificaron 23 archivos en Drive.
- Objetivo de cobertura/pruebas: 48 tests.
- Se registraron limitaciones conocidas que requieren cierre.

## Hallazgos de configuración

Se encontraron tres archivos `pyproject.toml` divergentes:

- El archivo raíz declara `test`.
- Las copias anidadas identifican el paquete `inngenius-code-checker` versión 2.0.0.
- La versión canónica del proyecto quedó sin resolver.

## Pendientes de auditoría funcional independiente

- Ejecutar `reproducible_example.py`.
- Ejecutar `bad_example.py`.
- Verificar detección de `os.system()`.
- Verificar severidad.
- Verificar puntuación.
- Verificar líneas de código.
- Investigar el defecto observado donde `lines_of_code` devuelve 0 aun cuando existe código.

# Riesgos y restricciones

1. No declarar V2 integrada ni terminada: reconstrucción parcial validada, compatibilidad e integración pendientes.
2. No sustituir V1 ni modificar el repositorio electoral durante recuperación aislada.
3. Resolver la configuración canónica de `pyproject.toml` mediante decisión explícita y evidencia.
4. Resolver y probar la matriz de compatibilidad entre Python declarado, CI y entorno Termux.
5. No interpretar 21/21 pruebas del repositorio como prueba de que toda la funcionalidad del checker está auditada.
6. No registrar tokens PAT, contraseñas ni secretos.

# Estado resumido

| Elemento | Estado |
| --- | --- |
| Recuperación aislada de V2 | En curso / parcial |
| models_[reconstructed.py](http://reconstructed.py) | Compila y 7/7 pruebas |
| Compatibilidad con [checker.py](http://checker.py) | Pendiente |
| Integración completa | Pendiente |
| Tres pyproject.toml divergentes | Hallazgo abierto |
| Versión canónica | Sin resolver |
| Auditoría funcional independiente | Pendiente |
| Pruebas reportadas del repositorio | 21/21 en entorno Termux |
| Objetivo de pruebas V2 | 48 tests |

# Nota de integridad

Los resultados aquí consignados proceden de resúmenes y salidas compartidas en conversaciones previas. Los archivos originales, logs completos, los 23 archivos de Drive y los 48 casos de prueba no se han adjuntado ni verificado íntegramente en esta sesión. Deben incorporarse como evidencia primaria cuando estén disponibles.

[Inventario técnico y clasificación documental — Code Checker V2](INNGENIUS%20CODE%20CHECKER%20V2%20%E2%80%94%20Expediente%20t%C3%A9cnico%20y%20a/Inventario%20t%C3%A9cnico%20y%20clasificaci%C3%B3n%20documental%20%E2%80%94%20Co%2040e3c8d6c6e8818ea920d5a2228c0f01.md)

[Glosario técnico ampliado — Code Checker V2 e IA agéntica](INNGENIUS%20CODE%20CHECKER%20V2%20%E2%80%94%20Expediente%20t%C3%A9cnico%20y%20a/Glosario%20t%C3%A9cnico%20ampliado%20%E2%80%94%20Code%20Checker%20V2%20e%20IA%20a%2040f3c8d6c6e88170b236f80017c641bf.md)

[Informe estratégico — IA agéntica empresarial y aplicación a INNGENIUS](INNGENIUS%20CODE%20CHECKER%20V2%20%E2%80%94%20Expediente%20t%C3%A9cnico%20y%20a/Informe%20estrat%C3%A9gico%20%E2%80%94%20IA%20ag%C3%A9ntica%20empresarial%20y%20ap%2040f3c8d6c6e88182b5b7f5eb236c58de.md)