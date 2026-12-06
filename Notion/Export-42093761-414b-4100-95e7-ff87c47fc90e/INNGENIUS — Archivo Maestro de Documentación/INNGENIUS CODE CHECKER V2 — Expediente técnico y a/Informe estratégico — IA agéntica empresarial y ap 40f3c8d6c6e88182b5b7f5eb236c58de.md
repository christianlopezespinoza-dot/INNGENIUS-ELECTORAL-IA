# Informe estratégico — IA agéntica empresarial y aplicación a INNGENIUS

> **Documento de análisis estratégico — aporte de investigación, no decisión de arquitectura.** Traduce el informe de Dynatrace a capacidades que INNGENIUS puede construir y demostrar. Las propuestas requieren evaluación, priorización y evidencia antes de considerarse aprobadas o implementadas.
> 

## 1. Ficha de la fuente y lectura ejecutiva

**Fuente primaria:** [The Pulse of Agentic AI in 2026 — Building trust in autonomous operations from pilot to production](https://cdn.dm.dynatrace.com/assets/documents/reports/bae22697-agentic-ai-report-2026.pdf), Dynatrace, 23 de enero de 2026. Informe de 32 páginas.

**Metodología declarada:** encuesta global de 919 directivos y responsables que participan en el desarrollo o implementación de IA agéntica en empresas con ingresos anuales de al menos USD 100 millones. Trabajo de campo: noviembre-diciembre de 2025, realizado por Y2/Qualtrics en nombre de Dynatrace. Incluye 15 países, entre ellos México (50 participantes). El informe declara margen de error de ±3.2% al 95% de confianza. Es una encuesta encargada por un proveedor comercial de observabilidad: sus resultados son una señal útil de prácticas y prioridades empresariales, no una norma técnica, un censo de todas las empresas ni una prueba independiente de que Dynatrace sea la solución que debamos comprar.

**Idea central:** el reto competitivo ya no es demostrar que un agente puede responder o ejecutar una tarea aislada. Es demostrar que un sistema de agentes puede trabajar de forma repetible, segura, observable, recuperable y medible, bajo límites y responsabilidades explícitas.

La IA generativa produce resultados probabilísticos; una empresa necesita operaciones basadas en hechos verificables y controles deterministas. La observabilidad debe conectar ambas cosas para comprender qué ocurrió, por qué, con qué datos, qué agente actuó, qué herramienta utilizó y qué impacto produjo.

### Hallazgos reportados

| Hallazgo | Dato del informe | Lectura para INNGENIUS |
| --- | --- | --- |
| Uso en operaciones TI y DevOps | 72% | Los agentes ya se aplican en procesos operativos críticos. |
| Uso en procesos internos y externos | 50% | La IA agéntica sale del laboratorio y llega a productos y usuarios. |
| Presupuesto esperado al alza | 74% | Las empresas están invirtiendo, pero esperan resultados operativos. |
| Proyectos en producción para casos limitados | 50% | Producción no significa autonomía empresarial completa. |
| Adopción amplia en departamentos seleccionados | 44% | La expansión suele ser gradual y acotada. |
| Integración madura en toda la empresa | 23% | La madurez empresarial todavía es minoritaria. |
| Decisiones de agentes verificadas por personas | 69% | La supervisión humana sigue siendo central. |
| Validación mediante calidad de datos | 50% | La calidad de entradas es un control prioritario. |
| Revisión humana de resultados | 47% | La aprobación humana debe diseñarse en el flujo. |
| Monitoreo de drift o anomalías | 41% | El comportamiento debe vigilarse durante la operación. |
| Seguridad, privacidad o cumplimiento como barrera | 52% | La confianza y el control condicionan la puesta en producción. |
| Dificultad para gestionar y monitorear agentes a escala | 51% | Coordinación y observabilidad son problemas de ingeniería. |
| Observabilidad usada durante implementación | 69% | Debe instrumentarse desde la integración, no añadirse al final. |

**Lectura correcta:** son proporciones de participantes que reportan cada práctica o situación. No deben extrapolarse automáticamente a todas las empresas, a México ni al sector electoral. Algunos indicadores pueden usar bases de respuesta distintas y las cifras redondeadas pueden no sumar 100%.

## 2. Qué están haciendo las empresas y qué aprender

El informe dibuja un patrón empresarial útil como referencia de madurez:

1. **Empiezan por casos medibles y repetibles.** Procesamiento de datos, reportes, monitoreo, soporte y tareas con resultados observables.
2. **Definen objetivos y límites antes de delegar.** El agente recibe una misión acotada, herramientas permitidas, datos autorizados y condiciones de parada.
3. **Avanzan por niveles de autonomía.** Primero prevención y recomendaciones; después ejecución supervisada; solo con evidencia suficiente se considera ampliar autonomía.
4. **Validan entradas, resultados y acciones.** Revisan calidad de datos, seguridad, regresiones, anomalías y salidas.
5. **Instrumentan el ciclo de vida completo.** Desarrollo, pruebas, integración, despliegue y operación.
6. **Miden resultados técnicos y de negocio.** No basta contar conversaciones o llamadas al modelo: miden confiabilidad, tiempo, errores, coste, productividad, satisfacción, riesgo y resultados.
7. **Mantienen responsabilidad humana.** Las personas definen objetivos, políticas, permisos y excepciones; la IA ejecuta tareas delimitadas.

La lección no es copiar la plataforma de un proveedor. Es construir una capacidad propia, interoperable y auditable, instrumentada con estándares abiertos y sustituible sin perder historial ni trazabilidad.

## 3. Modelo operativo propuesto para INNGENIUS

### 3.1 Ciclo de vida de un agente

| Etapa | Qué debe ocurrir | Evidencia mínima |
| --- | --- | --- |
| Diseño | Propósito, alcance, propietario, riesgos, datos y herramientas autorizadas. | Ficha del agente y modelo de amenazas. |
| Desarrollo | Instrucciones versionadas, contratos de herramientas, pruebas y límites. | Código/configuración versionados y pruebas. |
| Evaluación | Casos normales, límites, errores, inyección, datos incorrectos y regresiones. | Dataset de evaluación, resultados y criterios de aceptación. |
| Integración | Identidad, permisos, APIs, almacenamiento y observabilidad. | Pruebas de integración y matriz de permisos. |
| Despliegue | Versión identificable, configuración reproducible y plan de reversión. | Registro de release y rollback probado. |
| Operación | Monitoreo, alertas, costes, incidentes y revisión humana. | Logs, métricas, trazas, alertas e historial de aprobación. |
| Mejora | Análisis de fallos, cambios controlados y reevaluación. | Postmortem, nueva versión y pruebas de regresión. |

### 3.2 Niveles de autonomía

La autonomía no debe ser una propiedad global del agente: debe asignarse por tarea, tipo de dato, riesgo, herramienta y contexto.

| Nivel | Modo | Comportamiento permitido | Condición para avanzar |
| --- | --- | --- | --- |
| A0 | Asistencia | Consulta, explica y resume; no ejecuta acciones externas. | Calidad de respuesta y fuentes verificables. |
| A1 | Recomendación | Analiza y propone; una persona decide. | Evaluación reproducible y límites definidos. |
| A2 | Ejecución con aprobación | Prepara la acción y espera autorización explícita. | Registro de aprobador, alcance y resultado. |
| A3 | Autonomía acotada | Ejecuta acciones reversibles y de bajo riesgo dentro de políticas y cuotas. | Monitoreo, parada, reversión y pruebas de resiliencia. |
| A4 | Autonomía ampliada | Coordina flujos complejos con controles, supervisión y escalamiento. | Evidencia operacional sostenida y aprobación formal de riesgo. |

**Regla propuesta:** ningún agente obtiene permisos por el simple hecho de ser técnicamente capaz. La autonomía se concede por caso de uso, con mínimo privilegio, límites de consumo, validación externa y mecanismo de interrupción.

### 3.3 Plano de control y observabilidad

Adoptar como concepto un **plano de control agéntico**: políticas, identidades, validaciones, telemetría y mecanismos de intervención que gobiernan las acciones. No significa comprar un producto llamado “control plane”, ni confiar en que un dashboard sustituya controles de seguridad.

| Capa | Qué observar | Pregunta que debe responderse |
| --- | --- | --- |
| Negocio | Objetivo, resultado, coste, tiempo, calidad e impacto. | ¿La operación produjo el resultado esperado? |
| Aplicación | Experiencia, API, errores, latencia y permisos. | ¿Qué experimentó el usuario y qué servicio intervino? |
| Orquestación | Flujo, delegaciones, reintentos, dependencias y estado. | ¿Cómo se coordinó la tarea y dónde se atascó? |
| Agentes | Identidad, versión, objetivo, acciones y comunicación entre agentes. | ¿Qué agente hizo qué, con qué autorización? |
| Modelo/LLM | Proveedor/modelo, versión, latencia, tokens, coste y evaluación. | ¿Qué modelo produjo la salida y con qué rendimiento? |
| Recuperación/RAG | Documento, fragmento, fuente, versión, permisos, ranking y fecha. | ¿En qué evidencia se apoyó la respuesta? |
| Infraestructura | CPU, memoria, red, almacenamiento, disponibilidad y límites. | ¿Qué recursos o fallos afectaron la operación? |

**Registro mínimo de ejecución:** identificador de correlación; actor que inició; agente y versión; tarea y objetivo; política aplicada; fuentes consultadas y versiones; modelo utilizado; herramientas invocadas; aprobaciones humanas; tiempos y coste; resultado; errores/reintentos; estado final. Nunca registrar contraseñas, tokens, claves ni datos personales innecesarios en telemetría.

### 3.4 Controles de seguridad y confiabilidad

- Identidad por agente y herramienta; distinguir quién inicia, decide y ejecuta.
- Mínimo privilegio por función, recurso y operación; evitar credenciales compartidas.
- Autorización fuera del modelo: el LLM puede proponer una llamada; un servicio determinista decide si está permitida.
- Separar lectura y escritura; iniciar con acceso de solo lectura.
- Aprobación humana para operaciones sensibles, irreversibles o externas.
- Validar entradas y salidas: esquema, tipos, rangos, integridad, procedencia y reglas de negocio.
- Proteger contra prompt injection: documentos, webs y resultados de herramientas son datos no confiables, no autoridad para cambiar políticas.
- Resiliencia: timeout, límites de reintentos, idempotencia, circuit breaker, colas, degradación segura y rollback.
- Versionar prompts, modelos, herramientas, políticas, datasets y evaluaciones.
- Conservar evidencia suficiente para reconstruir la ejecución sin exponer secretos.

## 4. Aplicación concreta a INNGENIUS ELECTORAL IA

El contexto electoral exige controles estrictos. Un error puede propagarse a reportes, estructuras, mapas, decisiones administrativas o comunicaciones. El sistema debe separar información oficial, datos aportados por usuarios, inferencias analíticas y recomendaciones de IA.

### 4.1 Casos de uso potenciales

| Área | Uso potencial de agentes | Límite y control |
| --- | --- | --- |
| Ingesta documental | Detectar formato, extraer campos, clasificar documentos y señalar faltantes. | Validar contra fuente y esquema; no convertir extracción en dato oficial automáticamente. |
| Calidad y trazabilidad | Detectar duplicados, inconsistencias, fechas anómalas y cambios de estructura. | Reglas deterministas y reporte; nunca corregir silenciosamente. |
| Geografía electoral | Asistir en validación de claves, correspondencias y cobertura territorial. | Fuente oficial, versión y fecha de corte; revisión de discrepancias. |
| Estructura administrativa | Detectar pendientes, duplicados y asignaciones incompletas. | Permisos por rol; altas, bajas y reasignaciones auditadas y autorizadas. |
| Reportes y dashboard | Preparar resúmenes, indicadores y explicaciones enlazados a datos subyacentes. | Cada indicador reproducible; mostrar fecha, universo, fórmula y fuente. |
| Centro de comunicación | Clasificar solicitudes, resumir incidencias y preparar borradores. | Aprobación antes de enviar mensajes o ejecutar acciones externas. |
| Soporte interno | Consultar manuales, procedimientos y documentación. | RAG con documentos versionados, permisos y citas; distinguir norma vigente de borrador. |
| Auditoría operativa | Reconstruir quién hizo qué, cuándo, con qué dato y autorización. | Logs protegidos, acceso restringido y políticas de retención. |

Estos son **casos potenciales para evaluación**, no autorización de desarrollo ni cambios al alcance vigente.

### 4.2 Requisitos no negociables

1. **Fuente y fecha de corte visibles:** organismo fuente, documento/conjunto, fecha de publicación y consulta, ámbito, versión y transformaciones.
2. **No inventar ni completar silenciosamente:** usar “desconocido”, “incompleto” o “requiere revisión” cuando la evidencia no alcance.
3. **Separar hechos de inferencias:** dato oficial, dato capturado, cálculo, estimación y recomendación con etiquetas distintas.
4. **Reproducibilidad:** conservar fórmula, parámetros, universo, filtros, código/versión y resultado.
5. **Control humano de acciones críticas:** agentes no acreditan personas, modifican registros sensibles ni envían comunicaciones masivas sin autorización y validaciones aplicables.
6. **Privacidad y minimización:** limitar datos personales al propósito autorizado; definir acceso, retención y exportación.
7. **Neutralidad y uso legítimo:** no inferir atributos sensibles ni automatizar decisiones discriminatorias sobre personas.
8. **Auditoría integral:** rastro desde origen del dato hasta el reporte, recomendación o acción.

### 4.3 Ejemplo de ejecución auditable

**Escenario:** un agente detecta que un registro de estructura electoral tiene una clave geográfica que no coincide con el catálogo de referencia.

1. Recibe el registro y obtiene identificador de correlación.
2. Consulta el catálogo autorizado y registra su versión/fecha de corte.
3. Ejecuta validación determinista de formato y correspondencia.
4. Si hay discrepancia, genera incidencia con valor original, regla, fuente y evidencia.
5. No modifica el registro ni el catálogo.
6. Un usuario autorizado revisa y decide corregir, rechazar o escalar.
7. Se registran actor, aprobación, cambio, fecha y valores antes/después.
8. El dashboard actualiza el estado desde el registro validado, no desde la opinión del agente.

**Resultado:** IA para detectar y acelerar; reglas para validar; personas autorizadas para decidir cambios críticos; auditoría para reconstruir el proceso.

## 5. Cómo competir: capacidades que debemos demostrar

No competir únicamente por “tener agentes”. Competir por la confianza demostrable en su operación.

| Capacidad | Qué debe demostrar INNGENIUS |
| --- | --- |
| Trazabilidad de extremo a extremo | Reconstruir origen, transformaciones, agente, herramienta, aprobación y resultado. |
| Interoperabilidad | Exportar logs, métricas, trazas, datos y evidencias en formatos abiertos. |
| Gobernanza de agentes | Inventario, propietario, propósito, versión, permisos, autonomía y validación. |
| Seguridad por diseño | Identidad, mínimo privilegio, segregación, validación y respuesta a incidentes. |
| Calidad verificable | Pruebas deterministas, evaluación de IA, regresiones y revisión humana. |
| Resiliencia | Detectar fallos, limitar propagación, recuperar operación y demostrar rollback. |
| Observabilidad útil | Conectar señales técnicas con resultados y métricas de negocio. |
| Transparencia | Mostrar qué se sabe, qué se infiere, qué falta y de dónde procede. |
| Portabilidad | Sustituir modelo, proveedor o herramienta sin perder contratos, historial y evidencia. |

**Posicionamiento propuesto:** “INNGENIUS desarrolla soluciones de IA que no solo automatizan tareas: permiten gobernar, verificar y auditar cómo se producen los resultados”. Es una propuesta de posicionamiento, no una afirmación comercial para publicar hasta contar con capacidades probadas.

## 6. Indicadores para medir madurez y valor

Definir una línea base antes de fijar metas. No inventar objetivos porcentuales sin datos de operación.

| Dimensión | Indicador | Definición |
| --- | --- | --- |
| Calidad | Tasa de resultados aceptados | Resultados que pasan criterios / resultados evaluados. |
| Exactitud factual | Tasa de afirmaciones sustentadas | Afirmaciones con fuente válida / afirmaciones auditadas. |
| Seguridad | Acciones bloqueadas correctamente | Intentos no autorizados detenidos / intentos no autorizados probados. |
| Supervisión | Acciones sensibles aprobadas | Acciones con aprobación previa / total de acciones sensibles. |
| Trazabilidad | Ejecuciones reconstruibles | Ejecuciones con expediente completo / ejecuciones muestreadas. |
| Fiabilidad | Tasa de éxito de tareas | Tareas completadas con resultado válido / tareas iniciadas. |
| Resiliencia | Tiempo medio de recuperación | Tiempo desde detección hasta recuperación. |
| Rendimiento | Latencia p50/p95 | Tiempo mediano y percentil 95 por tarea. |
| Coste | Coste por tarea válida | Coste atribuible / tareas aceptadas. |
| Operación | Tasa de escalamiento humano | Tareas derivadas a revisión / total de tareas. |
| Datos | Incidencias de calidad por fuente | Errores, severidad y tendencia por conjunto. |
| Negocio | Tiempo ahorrado con calidad estable | Diferencia frente a línea base, descontando revisión y retrabajo. |

Segmentar por agente, versión, tarea, fuente, autonomía y entorno. Un promedio general puede ocultar fallos graves en una tarea específica.

## 7. Arquitectura de referencia: piezas desacopladas

Propuesta conceptual para evaluar, no arquitectura aprobada:

- **Agent Registry:** inventario de agentes, versiones, responsables, propósitos y permisos.
- **Orchestrator:** coordina tareas, estados, delegación, límites, reintentos y escalamiento.
- **Policy/Authorization Service:** aplica permisos deterministas antes de ejecutar herramientas.
- **Tool Gateway:** punto controlado para APIs, bases de datos, archivos y servicios.
- **Evidence & Provenance Store:** fuentes, versiones, transformaciones, aprobaciones y resultados.
- **Evaluation Harness:** pruebas funcionales, factuales, de seguridad, regresión y escenarios adversos.
- **Telemetry Pipeline:** logs, métricas, trazas y eventos con convenciones interoperables.
- **Human Review Console:** presenta evidencia y permite aprobar, rechazar o escalar.
- **Incident & Recovery:** alertas, contención, rollback y análisis posterior.

Priorizar estándares y formatos abiertos. OpenTelemetry ofrece convenciones emergentes para spans y operaciones GenAI/agentes; comprobar estabilidad y compatibilidad antes de fijar atributos como contrato obligatorio.

## 8. Plan de adopción propuesto, sin alterar el tablero vigente

Secuencia de madurez sugerida, no autorización para abrir frentes ni cambiar prioridades.

| Fase | Resultado | Criterio de salida |
| --- | --- | --- |
| 0. Inventario y gobierno | Identificar agentes, tareas, fuentes, herramientas, riesgos y responsables. | Cada agente tiene ficha, límites y propietario. |
| 1. Observabilidad básica | Correlacionar ejecuciones y registrar entradas, herramientas, salidas, errores y coste. | Una ejecución puede reconstruirse. |
| 2. Evaluación y seguridad | Pruebas deterministas, datasets de evaluación, permisos, inyección y regresiones. | Controles críticos pasan pruebas repetibles. |
| 3. Supervisión humana | Aprobaciones explícitas, bitácora, escalamiento y separación de roles. | Acciones sensibles no se ejecutan sin autorización. |
| 4. Resiliencia | Límites, idempotencia, circuit breaker, rollback y simulación de fallos. | Fallos controlados sin corrupción ni propagación inaceptable. |
| 5. Autonomía gradual | Ampliar permisos por tarea según evidencia de operación. | Aprobación formal basada en métricas, riesgo y auditoría. |

### Encaje con la prioridad actual

El material aporta criterios y preguntas para **P01 — Aseguramiento Arquitectónico y Calidad del Software (Auditoría Arquitectónica)**: límites de confianza, responsabilidades, permisos, trazabilidad, validación, resiliencia y observabilidad.

No se registra aquí como decisión aprobada, no se cambia el estado de P01 y no se activan P03, P04 ni otros frentes. Los casos electorales quedan como aplicaciones potenciales para evaluación posterior, respetando dependencias y bloqueos del Tablero Maestro.

## 9. Riesgos de interpretar mal el informe

- **Sesgo de proveedor:** Dynatrace comercializa observabilidad. El informe orienta preguntas, pero no demuestra que su producto sea necesario o superior.
- **Muestra empresarial:** empresas de al menos USD 100 millones no representan automáticamente organizaciones pequeñas, proyectos locales o todos los contextos electorales.
- **Autorreporte:** los porcentajes reflejan respuestas declaradas, no auditorías independientes de cada despliegue.
- **Correlación no es causalidad:** que una práctica sea frecuente no prueba que por sí sola produzca éxito.
- **Observabilidad no equivale a seguridad:** ver una acción no impide que ocurra; se requieren autorización, aislamiento, validación y controles de ejecución.
- **Human-in-the-loop no garantiza buen juicio:** requiere información suficiente, roles claros, tiempos razonables y responsabilidad.
- **Más agentes no significa mejor sistema:** aumenta superficie de ataque, complejidad, coste y posibles fallos en cascada.
- **Autonomía no es el objetivo universal:** para ciertos procesos la recomendación supervisada es más segura.

## 10. Contraste con referencias técnicas independientes

- [NIST AI Risk Management Framework 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf): funciones GOVERN, MAP, MEASURE y MANAGE. Es un marco de resultados y actividades, no una lista automática de cumplimiento.
- [OWASP Top 10 for Agentic Applications 2026](https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/): riesgos específicos de sistemas agénticos, útil para threat modeling y pruebas.
- [OWASP Top 10 for LLM Applications 2025](https://owasp.org/www-project-top-10-for-large-language-model-applications/): riesgos como agencia excesiva, inyección y manejo inseguro de salidas.
- [OpenTelemetry GenAI Semantic Conventions](https://github.com/open-telemetry/semantic-conventions-genai): convenciones en evolución para instrumentar clientes GenAI, agentes, herramientas, evaluaciones y MCP. Revisar madurez/estabilidad antes de adoptarlas.
- [OpenTelemetry — Agent spans](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/gen-ai-agent-spans.md): referencia para registrar operaciones de agentes.
- [Dynatrace — página del informe](https://www.dynatrace.com/info/reports/the-pulse-of-agentic-ai-in-2026/): resumen del proveedor y contexto del estudio.

## 11. Propuestas de evidencia para la auditoría arquitectónica

Candidatos de evidencia; no se consideran registrados en el Tablero Maestro hasta autorización y evaluación.

| ID propuesto | Evidencia | Qué demostraría |
| --- | --- | --- |
| E-AGAI-001 | Modelo de observabilidad por capas | Seguir una operación desde resultado de negocio hasta infraestructura. |
| E-AGAI-002 | Matriz de autonomía y supervisión humana | Cada tarea tiene nivel, límites, aprobaciones y escalamiento. |
| E-AGAI-003 | Catálogo de guardrails y autorización determinista | Las herramientas aplican permisos fuera del modelo. |
| E-AGAI-004 | Esquema de trazabilidad de agentes | Una ejecución se reconstruye con identidad, versión, fuentes y acciones. |
| E-AGAI-005 | Plan de resiliencia y recuperación | Existen límites, contención, rollback y pruebas de fallos. |
| E-AGAI-006 | Plan de evaluación y regresión de agentes | Las versiones se comparan con pruebas reproducibles. |
| E-AGAI-007 | Matriz de riesgos de IA agéntica | Los riesgos OWASP/NIST se relacionan con controles y pruebas. |

## 12. Glosario operativo

- **IA agéntica:** sistema de IA capaz de planear pasos y utilizar herramientas para alcanzar un objetivo dentro de límites.
- **Orquestación:** coordinación del trabajo entre agentes, modelos, herramientas y servicios.
- **Plano de control:** políticas y mecanismos que gobiernan identidades, permisos, ejecución, observación e intervención.
- **Observabilidad:** capacidad de inferir el estado interno a partir de logs, métricas, trazas y eventos.
- **Trazabilidad:** posibilidad de seguir una operación y sus datos desde el origen hasta el resultado.
- **Human-in-the-loop:** intervención humana explícita en una decisión o acción.
- **Drift:** cambio en datos o comportamiento respecto a una línea base.
- **Guardrail:** control que limita o valida entradas, salidas o acciones.
- **Idempotencia:** repetir una operación no produce efectos adicionales no deseados.
- **Circuit breaker:** mecanismo que interrumpe llamadas ante fallos repetidos para evitar propagación.
- **RAG:** recuperación de información externa para fundamentar el contexto de una respuesta.
- **MCP:** protocolo para conectar modelos/agentes con herramientas y fuentes de contexto; cada integración requiere autenticación y autorización propias.

## 13. Conclusión ejecutiva

La ventaja competitiva no estará en exhibir una colección de agentes, sino en demostrar que trabajan como un sistema gobernado. El informe describe una industria que invierte, pero que todavía enfrenta dificultades para confiar, validar, observar y escalar sus agentes.

Para INNGENIUS, la oportunidad es convertir esas dificultades en capacidades de producto: agentes con identidad y límites; datos con procedencia; acciones con autorización; resultados con evaluación; operaciones con telemetría; y personas con capacidad real de supervisar e intervenir.

Para INNGENIUS ELECTORAL IA, la exigencia es mayor: cada dato, cálculo, recomendación y cambio debe ser explicable y rastreable. La IA puede acelerar el trabajo, pero no debe convertirse en una fuente opaca de verdad ni sustituir controles oficiales y humanos.

**Principio rector propuesto:** ningún agente debe realizar una acción crítica que el sistema no pueda autorizar, registrar, explicar, detener y auditar.

---

**Registro documental:** aporte derivado del informe Dynatrace 2026 y contrastado inicialmente con NIST, OWASP y OpenTelemetry. Mantener como referencia estratégica y fuente de criterios para P01. No constituye aprobación de arquitectura, compra de herramientas, cambio de alcance ni actualización del Tablero Maestro.