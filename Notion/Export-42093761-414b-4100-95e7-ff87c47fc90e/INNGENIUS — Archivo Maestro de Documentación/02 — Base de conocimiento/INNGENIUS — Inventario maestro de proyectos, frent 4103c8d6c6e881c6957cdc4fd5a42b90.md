# INNGENIUS — Inventario maestro de proyectos, frentes y acciones

Confidencialidad: Interno
Dominio: Transversal
Estado: En revisión
Fuente principal: Notion — Portafolio, Acciones y Archivo Maestro
ID documental: DOC-13
Proyecto: INNGENIUS
Resumen: Conciliación al 6-nov-2026 del portafolio formal, frentes paralelos, gobierno P01, auditoría de seis agentes originales y 16 acciones registradas.
Tipo: Informe
Versión: 1.0

**Corte:** 6 de noviembre de 2026
**Naturaleza:** fotografía de control y conciliación documental. No cambia prioridades, dependencias ni autorizaciones vigentes.

## 1. Gobierno ejecutivo

- **INNGENIUS ELECTORAL IA:** proyecto principal, prioridad P0.
- **P01 — Aseguramiento Arquitectónico y Calidad del Software / Auditoría Arquitectónica:** único frente principal activo dentro de Electoral IA.
- **P02 — Ingeniería Python:** concluido; conservar evidencia.
- **P03 — Geografía e Inteligencia Electoral (GIS):** diseñado, no activado. Chiapas; sección electoral como unidad territorial fundamental. SIGE8 queda como guía de referencia en espera.
- **P04 — Inteligencia Electoral:** pendiente de activación.
- **ST09 — Jurídico-Electoral:** skill/unidad diseñada, pendiente de activación. Se ha planteado un chat de experto jurídico separado; P04 puede cubrir monitoreo legal-adjacent, sin sustituir asesoría jurídica.
- No integrar INEGI ni modificar archivos del repositorio electoral hasta terminar P01 y obtener autorización.
- Los seis perfiles originales de agentes se preservan sin renombrar, reemplazar ni alterar misión/especialidad.

## 2. Auditoría de los seis agentes originales — P01

**Estado:** En curso, prioridad P0 (confirmado por el responsable el 6-nov-2026).
**Acción:** [P01 — Auditoría de los seis agentes especializados originales de INNGENIUS ELECTORAL IA](../05%20%E2%80%94%20Acciones%20y%20pendientes/P01%20%E2%80%94%20Auditor%C3%ADa%20de%20los%20seis%20agentes%20especializados%204103c8d6c6e881e490e7f5b387ffef25.md).

La auditoría debe cotejar cada perfil original y su versión; misión y especialidad; entradas/salidas; límites y solapamientos; Skills/herramientas; permisos; riesgos; dependencias; trazabilidad; pruebas y hallazgos. Los nombres y resultados individuales no deben reconstruirse de memoria: deben extraerse de los perfiles originales y evidencias primarias. El catálogo de 50 Skills fue diseñado, pero no se ha acreditado que los 50 archivos estén creados y probados en GitHub.

## 3. Portafolio formal en Notion

### INNGENIUS ELECTORAL IA — IEIA — P0 — Activo

Plataforma administrativa y de análisis electoral para Chiapas, con sección electoral como unidad territorial fundamental. Alcance de producto registrado: gestión de campaña, estructura electoral, responsables, representantes generales y ante casillas, cobertura, pendientes y preparación de datos para acreditación oficial.

Subfrentes:

- P01 auditoría arquitectónica y auditoría de los seis agentes originales.
- P02 Ingeniería Python, concluido.
- P03 GIS, diseñado/en espera.
- P04 Inteligencia Electoral, pendiente.
- ST09 Jurídico-Electoral, diseñado/en espera.
- Code Checker V2: expediente técnico, recuperación aislada y auditoría; no declarar V2 integrada ni terminada.
- Benchmark VOTOMAP: referencia de investigación para el módulo de estructura de campaña; no implementación.
- Centro de Comunicación interno: concepto de tareas, eventos, incidencias e historial; proveedores externos, etapa posterior.
- INEGI: token y prueba de API fueron configurados en prueba separada, pero integración bloqueada hasta completar P01.

### INNGENIUS MODEL LAB — IML — P1 — Activo

Laboratorio separado del repositorio electoral y Audit Engine. Evalúa modelos, desafíos, modos autónomo/investigativo, reproducibilidad, robustez, costes y futuro Intelligent Model Router.
Inventario observado: DeepSeek V4.1 Flash Free (Low/Default/High/Max), GLM-5.3-Flash Free y OpenCode 1.19.5 en Ubuntu Proot-Distro.
Challenge 01 (factura): cerrado; ambos modelos 3/3, empate técnico.
Challenge 02 (órdenes): GLM 13/13 funcional y 5/5 resistencia; DeepSeek Default 13/13 y 4/5; DeepSeek High 13/13 y 5/5, con acceso a ejecuciones previas (clasificar investigativa, no comparación autónoma limpia). Pendiente DeepSeek Max y luego Low; normalizar intérprete Python entre Termux y Proot; recuperar prompts/logs/diffs/artefactos primarios.

### INNGENIUS EXECUTIVE — IEX — P2 — Propuesto

Asistente ejecutivo reutilizable, especificación conceptual v0.1 creada el 6-nov-2026. No activado ni implementado. La auditoría de agentes y P01 son dependencias para cualquier integración electoral. Acción pendiente: revisar y aprobar la especificación.

## 4. Frentes paralelos y operativos (no todos son proyectos formales)

### INNGENIUS MOBILE LAB

Laboratorio móvil sobre POCO X6 Pro 5G; Android 16; HyperOS 3.0.10.0.WNLMIXM; Termux F-Droid 0.118.3; Python 3.14.8; Acode; Colab; OpenCode en Ubuntu Proot-Distro; Termux:API, Widget y Boot.
Avances comprobados por el usuario: enlace de almacenamiento compartido; widget dinámico ejecuta diagnóstico; script de arranque probado tras reinicio y log con dos ejecuciones. Se reportó batería sin restricciones para apps Termux.
Expediente Notion actualizado el 7-nov-2026 con el estado operativo y los experimentos 01–03; documentación de OpenOSINT publicada en Codeberg (commit 8809903). Continúan pendientes las validaciones adicionales de Termux:API y mantener la separación del repositorio electoral.

### Experimento Kali Linux USB

ISO Kali Linux 2026.3 Installer Purple (~4.7 GB), hash SHA-256 registrado por el usuario; USB 8 GB detectada. EtchDroid no pudo abrir el archivo de origen; prueba Termux/libusb termina en LIBUSB_ERROR_BUSY. No hay USB booteable confirmada. Acción bloqueada hasta resolver acceso y verificar escritura/arranque.

### Boletín Electoral INE / IEPC Chiapas

Solicitud al IEPC enviada; seguimiento de suscripción y recepción pendiente. Preferencia registrada: revisar/recibir por la mañana. No declarar suscripción confirmada sin respuesta o recepción verificable.

### INNGENIUS MODEL RESEARCH / biblioteca técnica

Investigaciones y expedientes sobre IA agéntica, Dynatrace, Confluent, OpenCode, Software Factory (Eric Risco), Nylas, DeepSeek/MoE y otros materiales. Dynatrace y Confluent se incorporaron como referencias para evaluación P01; no son autorización de implementación. Queda pendiente cotejo completo del PDF Confluent y recuperación de la fuente/material Nylas. La biblioteca de investigación y catálogo transversal ya existen en Notion.

### INNGENIUS CRYPTO

Idea futura de aplicación móvil de apoyo a decisiones BTC/ETH con datos históricos, escenarios, alertas y fuentes potenciales Binance/CoinGecko, GitHub y Supabase. No implementada; no es trading automático.

### Conectividad móvil / TV

Pruebas de POCO X6 Pro con TV ATVIO 24", Emitir y Web Video Caster. Frente operativo separado; no parte del desarrollo electoral. Estado de solución final no consolidado en el portafolio.

### Identidad corporativa y documentación

Identidad INNGENIUS Tech Premium, audiencia ejecutiva/técnica; territorios TITAN/NEXUS/SOVEREIGN en exploración, conservando identidad y paleta maestra. Notion como repositorio documental; tldraw para diagramas, Figma para interfaces y MagicPath para prototipos cuando aporten comprensión. PCOM y Estándar 10/10 v0.1 en revisión, no aprobados para instalación.

## 5. Acciones registradas en 05 — Acciones y pendientes

La base contiene 16 acciones al corte, según consulta directa. Estados y prioridades conservan valores registrados.

1. [Challenge 02 — Ejecutar DeepSeek V4.1 Flash Free Max desde baseline limpio](../05%20%E2%80%94%20Acciones%20y%20pendientes/Challenge%2002%20%E2%80%94%20Ejecutar%20DeepSeek%20V4%201%20Flash%20Free%20M%2040e3c8d6c6e8810184aecea79f13c6e0.md) — Pendiente, P1.
2. [Challenge 02 — Normalizar y verificar el intérprete de Python](../05%20%E2%80%94%20Acciones%20y%20pendientes/Challenge%2002%20%E2%80%94%20Normalizar%20y%20verificar%20el%20int%C3%A9rpret%2040e3c8d6c6e881a9b5f3db0913a6192f.md) — Pendiente, P1.
3. [Notion — Ejecutar exportación inicial y simulacro de recuperación](../05%20%E2%80%94%20Acciones%20y%20pendientes/Notion%20%E2%80%94%20Ejecutar%20exportaci%C3%B3n%20inicial%20y%20simulacro%20%2040e3c8d6c6e8817f9559fface6a052af.md) — Pendiente.
4. [Code Checker V2 — Recuperar y verificar los 23 archivos originales de Drive](../05%20%E2%80%94%20Acciones%20y%20pendientes/Code%20Checker%20V2%20%E2%80%94%20Recuperar%20y%20verificar%20los%2023%20arc%2040e3c8d6c6e881b08b3df09fb7571a44.md) — Bloqueada.
5. [Model Lab — Incorporar prompts exactos, logs, diffs y artefactos primarios](../05%20%E2%80%94%20Acciones%20y%20pendientes/Model%20Lab%20%E2%80%94%20Incorporar%20prompts%20exactos,%20logs,%20diff%2040e3c8d6c6e8810d988ddbe328256c7c.md) — Bloqueada.
6. [Notion — Completar enlaces cruzados de evidencias, decisiones, ejecuciones y riesgos](../05%20%E2%80%94%20Acciones%20y%20pendientes/Notion%20%E2%80%94%20Completar%20enlaces%20cruzados%20de%20evidencias,%2040e3c8d6c6e8814fa209fe7de7de8d53.md) — Pendiente.
7. [MODEL LAB — Operar el programa de auditoría comparativa de modelos de IA](../05%20%E2%80%94%20Acciones%20y%20pendientes/MODEL%20LAB%20%E2%80%94%20Operar%20el%20programa%20de%20auditor%C3%ADa%20compar%2040e3c8d6c6e8814c902df97c0e8b21ff.md) — Pendiente, P1.
8. [ACT-8 — Revisar/secuenciar/aprobar PCOM + Estándar 10/10](https://app.notion.com/p/40e3c8d6c6e881d9af41d1bc53fc696c) — Pendiente.
9. [INNGENIUS EXECUTIVE — Revisar y aprobar especificación conceptual v0.1](../05%20%E2%80%94%20Acciones%20y%20pendientes/INNGENIUS%20EXECUTIVE%20%E2%80%94%20Revisar%20y%20aprobar%20especifica%204103c8d6c6e88163a9fbf324874368b3.md) — Pendiente, P2.
10. [P01 — Auditoría de los seis agentes especializados originales de INNGENIUS ELECTORAL IA](../05%20%E2%80%94%20Acciones%20y%20pendientes/P01%20%E2%80%94%20Auditor%C3%ADa%20de%20los%20seis%20agentes%20especializados%204103c8d6c6e881e490e7f5b387ffef25.md) — En curso, P0.
11. [USB Kali Linux 2026.3 — Resolver acceso USB y completar escritura/verificación](../05%20%E2%80%94%20Acciones%20y%20pendientes/USB%20Kali%20Linux%202026%203%20%E2%80%94%20Resolver%20acceso%20USB%20y%20comp%204103c8d6c6e88176bdfbc2e15989b644.md) — Bloqueada, P2.
12. [IEPC Chiapas — Verificar respuesta y confirmar suscripción al boletín institucional](../05%20%E2%80%94%20Acciones%20y%20pendientes/IEPC%20Chiapas%20%E2%80%94%20Verificar%20respuesta%20y%20confirmar%20sus%204103c8d6c6e88147b610d1effef4218f.md) — Pendiente, P2.
13. [INNGENIUS MOBILE LAB — Actualizar expediente con estado real del POCO X6 Pro y Termux](../05%20%E2%80%94%20Acciones%20y%20pendientes/INNGENIUS%20MOBILE%20LAB%20%E2%80%94%20Actualizar%20expediente%20con%20e%204103c8d6c6e8818d9e44dfb8642ecb54.md) — Pendiente, P2.
14. [Investigación IA — Completar cotejo documental Confluent y recuperar fuente Nylas](../05%20%E2%80%94%20Acciones%20y%20pendientes/Investigaci%C3%B3n%20IA%20%E2%80%94%20Completar%20cotejo%20documental%20Con%204103c8d6c6e881de8624e3fe9e669c3e.md) — Pendiente, P2.
15. [Catálogo de 50 Skills — Verificar perfiles diseñados y estado real de implementación](../05%20%E2%80%94%20Acciones%20y%20pendientes/Cat%C3%A1logo%20de%2050%20Skills%20%E2%80%94%20Verificar%20perfiles%20dise%C3%B1ad%204103c8d6c6e8810eb88cecac9f444c3d.md) — Pendiente, P2.
16. [POCO X6 Pro 5G — Verificar disponibilidad de HyperOS 4](../05%20%E2%80%94%20Acciones%20y%20pendientes/POCO%20X6%20Pro%205G%20%E2%80%94%20Verificar%20disponibilidad%20de%20Hyper%204103c8d6c6e8815c816fe8713807b1b7.md) — Pendiente, P2.

Las acciones anteriores sin prioridad conservan su campo sin asignación. No se han creado tareas separadas para cada experimento de conectividad o para la idea Crypto; permanecen como frentes exploratorios.

## 6. Documentación de gobierno y control

- [P01 — Auditoría Arquitectónica: mandato, prioridad y control](P01%20%E2%80%94%20Auditor%C3%ADa%20Arquitect%C3%B3nica%20mandato,%20prioridad%20%2040e3c8d6c6e881ae98e3ee70820313da.md).
- [PCOM — Protocolo de Continuidad Operativa Multiagente y Estándar INNGENIUS 10/10](PCOM%20%E2%80%94%20Protocolo%20de%20Continuidad%20Operativa%20Multiage%2040f3c8d6c6e881749f05dce9cbe75608.md) — En revisión.
- [INNGENIUS — Ecosistema de agentes, modelos y herramientas](../INNGENIUS%20%E2%80%94%20Ecosistema%20de%20agentes,%20modelos%20y%20herra%2040e3c8d6c6e881d3b3c8d1316658c918.md).
- [INVENTARIO DOCUMENTAL — Biblioteca original INNGENIUS ELECTORAL IA](../INNGENIUS%20ELECTORAL%20IA%20%E2%80%94%20Centro%20de%20proyecto/INVENTARIO%20DOCUMENTAL%20%E2%80%94%20Biblioteca%20original%20INNGEN%2040e3c8d6c6e88168a2a2c61e85b7806d.md) — cuatro documentos registrados; presencia no equivale a validación de contenido.
- [INNGENIUS CODE CHECKER V2 — Expediente técnico y auditoría](../INNGENIUS%20CODE%20CHECKER%20V2%20%E2%80%94%20Expediente%20t%C3%A9cnico%20y%20a%2040e3c8d6c6e8815e8494f10b3d8323b7.md).
- [INNGENIUS MODEL LAB — Centro de laboratorio](../INNGENIUS%20MODEL%20LAB%20%E2%80%94%20Centro%20de%20laboratorio%2040e3c8d6c6e881c99da9db562672f543.md).
- [INNGENIUS MOBILE LAB — Arquitectura, comandos y plan de implementación](../INNGENIUS%20MOBILE%20LAB%20%E2%80%94%20Arquitectura,%20comandos%20y%20pl%204103c8d6c6e881dab813f160d0907807.md).
- [INNGENIUS — Biblioteca de investigación: PDFs, guías y videos de IA](../INNGENIUS%20%E2%80%94%20Biblioteca%20de%20investigaci%C3%B3n%20PDFs,%20gu%C3%ADa%2040f3c8d6c6e8816599e2ec5664519478.md).
- [Catálogo maestro y síntesis transversal de investigación](../INNGENIUS%20%E2%80%94%20Biblioteca%20de%20investigaci%C3%B3n%20PDFs,%20gu%C3%ADa/Cat%C3%A1logo%20maestro%20y%20s%C3%ADntesis%20transversal%20de%20investi%2040f3c8d6c6e881dca1f9d7358d7fc98d.md).
- [PROCEDIMIENTO — Respaldo, exportación y recuperación del Archivo Maestro Notion](PROCEDIMIENTO%20%E2%80%94%20Respaldo,%20exportaci%C3%B3n%20y%20recuperaci%2040e3c8d6c6e881ddb8dadd2a94af8bd1.md) — exportación y simulacro aún no ejecutados.
- [INNGENIUS EXECUTIVE — Executive Intelligence Assistant](INNGENIUS%20EXECUTIVE%20%E2%80%94%20Executive%20Intelligence%20Assis%204103c8d6c6e881719cf0cdbd8d4c9e86.md).

## 7. Límites de este inventario

Este inventario consolida registros de Notion y contexto conversacional disponible al 6-nov-2026. No demuestra que todos los archivos originales, perfiles de agentes, correos o evidencias externas estén disponibles o verificados. Los nombres exactos de los seis agentes deben cotejarse contra la Biblioteca Maestra original antes de publicar una matriz individual. Los estados de los experimentos reflejan la última evidencia conocida; se deben actualizar al aparecer nueva evidencia.

## Reconciliación de estados — INNGENIUS MOBILE LAB — 7-nov-2026

La ficha ACT-13 está en estado `Concluida` y contiene evidencia de cierre (expediente actualizado y Codeberg `8809903`). Una línea anterior de este inventario todavía muestra `Pendiente`; se conserva esta nota como corrección explícita porque la actualización puntual de esa línea fue rechazada por Notion. Para el estado vigente, prevalecen la propiedad y evidencia de ACT-13.

Estado de las acciones Mobile Lab consultadas: ACT-11 USB Kali `Bloqueada` (sin medio booteable verificado); ACT-13 `Concluida`; ACT-16 HyperOS 4 `Pendiente`, con POCO X6 Pro incluido por Xiaomi Global en la ola prevista para diciembre de 2026; falta verificar la OTA en el dispositivo.