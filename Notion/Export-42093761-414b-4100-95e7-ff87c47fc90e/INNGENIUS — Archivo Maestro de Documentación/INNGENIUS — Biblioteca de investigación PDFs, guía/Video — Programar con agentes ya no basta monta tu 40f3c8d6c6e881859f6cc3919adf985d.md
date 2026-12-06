# Video — Programar con agentes ya no basta: monta tu Software Factory (Eric Risco)

## Ficha audiovisual

- **Título:** Programar con agentes ya no basta: monta tu Software Factory.
- **Autor:** Eric Risco.
- **Publicación:** 23 de octubre de 2026.
- **Duración:** 17:21.
- **Enlace:** [https://youtu.be/p6nnqerea7w](https://youtu.be/p6nnqerea7w)
- **Repositorio relacionado:** [https://github.com/ericrisco/rsc-harness](https://github.com/ericrisco/rsc-harness)
- **Estado:** análisis preliminar; metadatos, descripción, capítulos y resumen secundario disponibles; transcripción íntegra verificable no recuperada.

## Tesis central

El salto de productividad no consiste en abrir más chats de programación, sino en diseñar un proceso repetible y auditable donde agentes con funciones diferenciadas reciben trabajo, producen especificaciones, construyen, revisan y escalan a aprobación humana cuando el riesgo lo exige.

## Flujo descrito

1. Entrada: issue, error de producción o tarea.
2. Spec Writer: consulta la memoria documental y genera especificación.
3. Builder: implementa a partir de la especificación y pruebas.
4. Revisores paralelos: evalúan seguridad, UX, UI y código.
5. Aprobador: consolida observaciones y devuelve el trabajo para corrección cuando procede.
6. Clasificador de impacto: determina si puede avanzar automáticamente o necesita aprobación humana.
7. Integración/entrega: sujeta a políticas y gates del proceso.

El video también menciona la aplicación de patrones de fábrica a creación de contenido y procesos repetibles distintos de la programación.

## Conceptos estratégicos

- Memoria documental compartida.
- Roles especializados y separación de responsabilidades.
- Revisión independiente del agente constructor.
- Procesamiento paralelo con aislamiento de tareas.
- Aprobación humana proporcional al impacto.
- Procesos repetibles y auditables.
- Harness como infraestructura de contexto, herramientas, reglas y continuidad.

## RSC Harness

El proyecto asociado es un repositorio público con licencia MIT según la información consultada. Se conserva como candidato de evaluación, no como dependencia aprobada.

Repositorio: [https://github.com/ericrisco/rsc-harness](https://github.com/ericrisco/rsc-harness)

La licencia abierta no sustituye auditoría de seguridad, compatibilidad, permisos, hooks, dependencias ni comportamiento de automatizaciones.

## Transferencia a INNGENIUS

El mayor aporte es metodológico: pasar de un conjunto de asistentes a un sistema de producción gobernado. Para INNGENIUS ELECTORAL IA, la aplicación inmediata es apoyar criterios de P01:

- Especificación antes de implementación.
- Roles y permisos explícitos.
- Revisión independiente.
- Pruebas y evidencia verificable.
- Aprobación humana para cambios sensibles.
- Trazabilidad de decisiones y artefactos.
- Aislamiento y reversibilidad de cambios.

## Dictamen

**Alta relevancia estratégica; adopción tecnológica pendiente.** RSC Harness permanece en evaluación. No instalar ni incorporar a la arquitectura vigente por el solo hecho de aparecer en el video.

## Límites de evidencia

La ficha se basa en metadatos, descripción, capítulos y un resumen secundario del video. Los tiempos y detalles no verificados contra la transcripción se consideran orientativos. No se presenta como transcripción literal ni como auditoría técnica del repositorio.