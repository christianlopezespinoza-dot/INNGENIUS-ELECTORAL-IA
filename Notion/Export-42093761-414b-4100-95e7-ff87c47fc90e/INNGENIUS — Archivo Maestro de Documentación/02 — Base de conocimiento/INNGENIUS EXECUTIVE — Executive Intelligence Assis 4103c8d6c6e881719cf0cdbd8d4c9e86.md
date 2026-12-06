# INNGENIUS EXECUTIVE — Executive Intelligence Assistant

Confidencialidad: Interno
Dominio: Transversal
Estado: En revisión
ID documental: DOC-12
Proyecto: INNGENIUS
Resumen: Propuesta de asistente ejecutivo inteligente reutilizable: razonamiento, memoria, orquestación multiagente, herramientas y gobernanza con aprobación humana. No activada; respeta P01 como único frente principal activo.
Tipo: Especificación
Versión: 0.1

**Estado:** Propuesta conceptual documentada; no activada ni aprobada para implementación.
**Dominio:** Corporativo / transversal, con primer caso de uso previsto en INNGENIUS ELECTORAL IA.
**Referencia de investigación:** Muse / Muse Spark de Meta. INNGENIUS EXECUTIVE será una solución propia; no una copia ni una dependencia del producto de Meta.

## 1. Propósito

Diseñar un asistente ejecutivo inteligente integrado en las plataformas INNGENIUS. Debe interpretar solicitudes, recuperar contexto autorizado, coordinar agentes especializados, consultar fuentes y herramientas, preparar resultados y ejecutar acciones únicamente dentro de permisos explícitos.

## 2. Visión de producto

**Nombre provisional:** INNGENIUS EXECUTIVE
**Descriptor:** Executive Intelligence Assistant
**Lema funcional:** Inteligencia, coordinación y ejecución bajo control humano.

Se propone una arquitectura reutilizable para distintos productos de INNGENIUS. El primer módulo de dominio sería Electoral IA. La decisión de convertirlo en producto corporativo transversal queda como dirección de diseño propuesta, pendiente de aprobación formal.

## 3. Capacidades objetivo

1. **Executive Brain:** interpreta solicitudes, identifica objetivos, restricciones y criterios de éxito; prepara planes y recomendaciones.
2. **Project Memory:** recupera decisiones, documentación, tareas, evidencias y contexto versionado; distingue memoria verificada de inferencias.
3. **Agent Orchestrator:** delega trabajo a agentes especializados existentes, sin renombrarlos ni sustituirlos; conserva contratos y trazabilidad.
4. **Research Intelligence:** consulta fuentes autorizadas, contrasta afirmaciones, registra procedencia, vigencia e incertidumbre.
5. **Task Execution:** utiliza herramientas y conectores permitidos, con permisos mínimos y registro de acciones.
6. **Security Sentinel:** aplica políticas, validaciones, límites, aprobación humana y mecanismos de detención.

## 4. Arquitectura lógica propuesta

- Interfaz ejecutiva: chat, panel de actividad, resultados y aprobaciones.
- Núcleo de razonamiento: proveedor/modelo intercambiable, selección por tarea y riesgo.
- Memoria y conocimiento: documentación, decisiones, estado de proyectos, fuentes y evidencias.
- Orquestación: coordinador y agentes de dominio mediante contratos explícitos.
- Herramientas y conectores: APIs y operaciones autorizadas.
- Gobernanza: identidad, roles, permisos, auditoría, aprobación y recuperación.

### Flujo operativo de referencia

1. Recibir la solicitud.
2. Identificar usuario, intención, datos y permisos.
3. Recuperar contexto relevante y fuentes.
4. Elaborar plan y asignar subtareas.
5. Ejecutar consultas y trabajos permitidos.
6. Validar resultados y revisar consistencia.
7. Solicitar aprobación antes de acciones sensibles o externas.
8. Entregar resultado con evidencias y registro de ejecución.

## 5. Stack candidato — no aprobado

- Python para lógica y servicios.
- FastAPI para API.
- PostgreSQL/Supabase para datos, memoria estructurada y trazabilidad.
- Modelos mediante API intercambiable; OpenAI es una opción, no una dependencia exclusiva.
- GitHub para control de versiones.
- Notion como repositorio documental y de gobierno.
- Entorno móvil Termux/Colab para prototipos y pruebas cuando corresponda.

La selección final depende de P01, requisitos, seguridad, coste, portabilidad y pruebas. No se autoriza instalar ni integrar componentes con esta lista.

## 6. Seguridad y límites no negociables

- Mínimo privilegio y separación de funciones.
- Ninguna acción sensible sin autorización explícita.
- Confirmación humana para publicar, enviar, modificar datos oficiales, realizar compras o afectar sistemas externos.
- No exponer credenciales, secretos ni datos electorales personales/sensibles a modelos externos sin autorización y controles.
- Registro de solicitud, modelo, agente, herramienta, parámetros no sensibles, resultado, aprobador y evidencia.
- Validación independiente; el agente que construye no se certifica a sí mismo.
- Capacidad de detener, revocar permisos y recuperar estado.
- Diferenciar fuentes oficiales, datos de prueba, cálculos, estimaciones e inferencias.

## 7. Relación con INNGENIUS ELECTORAL IA

Caso inicial propuesto: asistente ejecutivo de la plataforma electoral para consulta documental, preparación de informes, coordinación de agentes y seguimiento de tareas.

La integración deberá respetar los seis agentes especializados originales y su definición vigente. No se autoriza renombrarlos, sustituirlos ni conectarlos antes de la revisión arquitectónica.

**Dependencia de gobierno:** P01 permanece como único frente principal activo y prioridad P0. INNGENIUS EXECUTIVE se registra como propuesta separada; no altera el alcance de P01, no activa P03/P04/ST09 y no autoriza cambios en el repositorio electoral.

## 8. Roadmap propuesto

- Etapa 0 — Diseño y especificación: alcance, actores, casos de uso, arquitectura, amenazas, permisos y criterios de aceptación.
- Etapa 1 — MVP de solo lectura: chat, recuperación documental y memoria contextual con fuentes.
- Etapa 2 — Orquestación: coordinación controlada de agentes y tareas sin efectos externos.
- Etapa 3 — Herramientas: conectores con permisos mínimos, auditoría y aprobaciones.
- Etapa 4 — Inteligencia ejecutiva: panel, informes, métricas y seguimiento.

Las etapas son una propuesta de planificación, no compromisos de ejecución ni autorización de desarrollo.

## 9. Criterios de aceptación futuros

- Cada respuesta recupera y cita el contexto relevante.
- Las afirmaciones distinguen hechos, inferencias y propuestas.
- Cada agente y herramienta opera con permisos delimitados.
- Las acciones sensibles requieren aprobación verificable.
- Las ejecuciones son auditables y reproducibles.
- Hay pruebas de fallos, reintentos, duplicados, revocación y recuperación.
- El núcleo es portable entre proveedores y no depende de Muse/Meta.
- No se altera el sistema electoral fuera de los cambios expresamente aprobados.

## 10. Decisiones pendientes

- Confirmar nombre e identidad definitivos.
- Aprobar formalmente el carácter transversal del núcleo.
- Definir perfiles de usuario, roles y límites de autonomía.
- Elegir estrategia de memoria y retención.
- Seleccionar modelos y conectores con evaluación reproducible.
- Definir el alcance exacto del MVP y sus criterios de salida.

## 11. Registro de cambios

- 6 de noviembre de 2026: concepto capturado como propuesta a partir de la idea de desarrollar un asistente ejecutivo propio inspirado en el enfoque de agentes de Muse. Se preserva la prioridad P01 y se prohíbe interpretar esta documentación como autorización de implementación.