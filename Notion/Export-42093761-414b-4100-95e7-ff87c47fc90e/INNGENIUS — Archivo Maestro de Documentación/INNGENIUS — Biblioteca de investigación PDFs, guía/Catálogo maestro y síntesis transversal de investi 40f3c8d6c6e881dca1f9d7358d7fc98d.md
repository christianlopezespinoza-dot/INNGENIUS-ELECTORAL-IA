# Catálogo maestro y síntesis transversal de investigación

## Alcance

Catálogo de fuentes identificadas en la investigación disponible. Este registro no afirma ser el inventario histórico absoluto: puede haber archivos o videos de conversaciones anteriores que todavía no se hayan recuperado.

## Catálogo de materiales

| Material | Tipo / extensión | Estado documental | Hallazgos y aplicación |
| --- | --- | --- | --- |
| The Pulse of Agentic AI in 2026 — Dynatrace | PDF, 32 páginas | Analizado; informe individual ya existente | Observabilidad, gobernanza, trazabilidad, human-in-the-loop, guardrails, evaluación y resiliencia. Referencia estratégica para P01. |
| Redefining data engineering in the age of AI — MIT Technology Review Insights, patrocinado por Snowflake; Denis McCauley | PDF, 21 páginas; investigación junio 2025 | Análisis completo reportado | Ingeniería de datos, gobernanza, linaje, calidad, datos multimodales, CI/CD, Openflow, Snowpark, Dynamic Tables y Cortex AI. Referencia arquitectónica; no justifica adoptar Snowflake. |
| Guía de diseño event-driven para agentes y sistemas multiagente — Confluent | PDF, 33 páginas | Análisis conceptual consolidado (5-nov-2026); cotejo página por página pendiente | EDA, coordinación multiagente y patrones Orchestrator-Worker, Hierarchical, Blackboard y Market-Based. Aporta criterios para P01; no justifica adoptar Kafka/Flink ni implementar EDA sin requisitos y pruebas. |
| Guía rápida de DeepSeek | Material visual/textual | Referencia candidata; metadatos editoriales incompletos | Colección de prompts para investigación y automatización. Debilidades: criterios de aceptación, jerarquía de fuentes, formatos estructurados y control de alucinaciones. |
| OpenCode — análisis de harness y capacidades | Video, enlace [https://youtu.be/O_OkQL7Z908](https://youtu.be/O_OkQL7Z908) | Análisis conceptual previo; transcripción pendiente | Skills, subagentes, MCP, Hooks, Plugins y permisos. Principio aceptado: ninguna Skill debe trabajar aislada si puede beneficiarse de colaboración/delegación. |
| Programar con agentes ya no basta: monta tu Software Factory — Eric Risco | Video, 17:21; 23-oct-2026; [https://youtu.be/p6nnqerea7w](https://youtu.be/p6nnqerea7w) | Análisis preliminar basado en metadatos, capítulos y resumen secundario | AI Factory, memoria compartida, Spec Writer, Builder, revisores paralelos, aprobador y aprobación humana según riesgo. RSC Harness permanece en evaluación. |
| The State of Agentic AI 2026 — Nylas | Informe / PDF identificado | Pendiente; original no recuperado | No se considera analizado ni se incorporan conclusiones hasta recuperar el documento original. |

## Enlaces a expedientes individuales

[PDF — Redefining data engineering in the age of AI (Snowflake / MIT Technology Review Insights)](PDF%20%E2%80%94%20Redefining%20data%20engineering%20in%20the%20age%20of%20AI%2040f3c8d6c6e881a89613e4517217cfde.md)

[PDF — Guía de diseño event-driven para agentes y sistemas multiagente (Confluent)](PDF%20%E2%80%94%20Gu%C3%ADa%20de%20dise%C3%B1o%20event-driven%20para%20agentes%20y%20s%2040f3c8d6c6e881368702e9dd81e17dd2.md)

[Guía rápida de DeepSeek — evaluación de material de prompts](Gu%C3%ADa%20r%C3%A1pida%20de%20DeepSeek%20%E2%80%94%20evaluaci%C3%B3n%20de%20material%20d%2040f3c8d6c6e881519906d408c8206495.md)

[Video — OpenCode: harness, Skills, subagentes, MCP, Hooks y Plugins](Video%20%E2%80%94%20OpenCode%20harness,%20Skills,%20subagentes,%20MCP,%2040f3c8d6c6e881489950ef070cd54aa7.md)

[Video — Programar con agentes ya no basta: monta tu Software Factory (Eric Risco)](Video%20%E2%80%94%20Programar%20con%20agentes%20ya%20no%20basta%20monta%20tu%2040f3c8d6c6e881859f6cc3919adf985d.md)

[Informe estratégico — IA agéntica empresarial y aplicación a INNGENIUS](../INNGENIUS%20CODE%20CHECKER%20V2%20%E2%80%94%20Expediente%20t%C3%A9cnico%20y%20a/Informe%20estrat%C3%A9gico%20%E2%80%94%20IA%20ag%C3%A9ntica%20empresarial%20y%20ap%2040f3c8d6c6e88182b5b7f5eb236c58de.md)

[Glosario técnico ampliado — Code Checker V2 e IA agéntica](../INNGENIUS%20CODE%20CHECKER%20V2%20%E2%80%94%20Expediente%20t%C3%A9cnico%20y%20a/Glosario%20t%C3%A9cnico%20ampliado%20%E2%80%94%20Code%20Checker%20V2%20e%20IA%20a%2040f3c8d6c6e88170b236f80017c641bf.md)

## Síntesis transversal: qué enseñan los materiales en conjunto

### A. Gobernanza y confianza

La autonomía de agentes exige identidad, permisos mínimos, segregación de funciones, autorización determinista, límites, supervisión humana y capacidad de detener acciones. La observabilidad ayuda a reconstruir lo ocurrido, pero no reemplaza controles preventivos.

### B. Datos confiables

La ingeniería de datos y los sistemas agénticos dependen de fuentes identificables, linaje, calidad, metadatos, fechas de corte, contratos y transformaciones reproducibles. Los datos oficiales, capturados, calculados, estimados e inferidos deben distinguirse.

### C. Orquestación e interoperabilidad

Los harnesses, Skills, subagentes, MCP, Hooks, Plugins y patrones event-driven son piezas potenciales de una arquitectura modular. La selección debe basarse en contratos, compatibilidad, seguridad, costos, portabilidad y evidencia de funcionamiento.

### D. Calidad independiente

El agente constructor no debe certificar por sí solo su resultado. Se necesitan pruebas deterministas, revisiones independientes, evaluación de seguridad, regresiones y aceptación humana proporcional al impacto.

### E. Memoria y continuidad

La memoria del proyecto debe residir en documentación estructurada, decisiones, procedimientos, fuentes y evidencias versionadas; no depender de conversaciones aisladas ni de la memoria implícita de un proveedor.

## Transferencia a INNGENIUS ELECTORAL IA

El aporte inmediato es de conocimiento y criterios para P01 — Aseguramiento Arquitectónico y Calidad del Software (Auditoría Arquitectónica). La investigación no activa nuevos frentes, no cambia el Tablero Maestro y no autoriza modificaciones al repositorio.

P02 permanece concluido como evidencia. P03 y P04 permanecen pendientes. El PDF Snowflake no autoriza instalar Snowflake ni activar Snowflake-managed MCP; esta opción sigue “en la banca” hasta que exista una necesidad técnica.

## Acciones documentales pendientes

- [ ]  Incorporar los archivos originales y URLs estables de Snowflake y Confluent.
- [ ]  Cotejar el PDF Confluent página por página; no elevar su estado hasta verificar contenido y afirmaciones.
- [ ]  Completar procedencia, autoría y fecha de la Guía rápida de DeepSeek.
- [ ]  Recuperar transcripción íntegra y revisar el repositorio RSC Harness antes de emitir una evaluación técnica de adopción.
- [ ]  Completar transcripción/capítulos del video OpenCode y cotejar con documentación de la versión estudiada.
- [ ]  Recuperar el PDF original de Nylas The State of Agentic AI 2026.
- [ ]  Identificar otros PDFs/videos de conversaciones anteriores que no estén presentes en el inventario recuperado.

## Criterio de calidad documental

Cada material futuro debe conservar: título, autor/editor, fecha, enlace, versión, formato, páginas/duración, método de extracción, integridad de transcripción, fuentes primarias, síntesis, afirmaciones verificadas, límites, aplicabilidad, estado y decisiones explícitas. Un resumen secundario nunca se etiquetará como transcripción ni como revisión íntegra.