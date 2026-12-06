# Glosario técnico ampliado — Code Checker V2 e IA agéntica

# Propósito y alcance

Este glosario amplía el vocabulario de INnGeNiUs Code Checker V2.0.0 con conceptos de arquitectura, seguridad de la cadena de suministro, gobernanza de datos y sistemas de IA agéntica. Se conserva como referencia documental reutilizable para INNGENIUS ELECTORAL IA.

**Regla de lectura:** una definición técnica no demuestra que la capacidad esté implementada. El documento fuente identificado para el aporte atribuido a Gemini es Manual.pdf (DOC-IE-001), que debe tratarse como manual de referencia y no como un archivo independiente denominado “Guía de Gemini”. Sus conceptos se registran como documentados o propuestos hasta verificar directamente su contenido; los del informe Dynatrace describen principalmente prácticas y resultados de una encuesta comercial. Ninguno debe interpretarse como aprobación automática de arquitectura.

# 1. Procedencia y control de integridad

| Material | Estado de recuperación | Observación |
| --- | --- | --- |
| Glosario técnico INnGeNiUs Code Checker V2.0.0, versión 1.0 | Recuperado desde Dropbox: [Glosario.pdf](https://www.dropbox.com/scl/fi/4po8igshm4h3o9gw2g2mi) | El documento declara 236 términos. La extracción de texto disponible no permite confirmar los 236; el expediente registra una discrepancia entre el total declarado y los términos legibles. |
| Manual de referencia — `Manual.pdf` (DOC-IE-001) | Archivo confirmado en Dropbox: `/INNGENIUS_ELECTORAL_IA/Biblioteca_Original_Inngenius/Manual.pdf` | Este es el manual al que se refería la conversación; no debe registrarse como una “Guía de Gemini” independiente. La atribución de conceptos concretos a Gemini y su correspondencia con el contenido del manual deben comprobarse mediante revisión directa del archivo. |
| Informe Dynatrace, *The Pulse of Agentic AI in 2026* | Recuperado y analizado en conversación | Fuente corporativa/comercial basada en encuesta. Sus porcentajes describen respuestas de participantes, no una ley universal ni evidencia de que una tecnología concreta sea la mejor. |
| Fuentes técnicas externas | Contraste inicial realizado | Se priorizan documentación oficial y estándares; las definiciones se podrán ampliar con los siguientes videos y PDF. |

**Control de conteo:** el expediente Gemini declara 236 términos originales + 47 ampliados = 283. Sin embargo, también documenta que el PDF original deja visibles aproximadamente 147–160 términos en extracción de texto y que la guía Gemini usó una base de 147. Por tanto, no se certifica todavía ni el inventario de 236 ni una cobertura de 283/283. Se conserva la cifra declarada como antecedente, no como conteo auditado.

# 2. Aportes atribuidos a Gemini y vinculados al Manual.pdf (DOC-IE-001)

## 2.1 Arquitectura y diseño de software

| Término | Definición ampliada | Procedencia / estado |
| --- | --- | --- |
| Clean Architecture | Enfoque que organiza el software en capas o círculos de responsabilidades y procura que las dependencias del código apunten hacia las reglas centrales del dominio. | Gemini; diseño conceptual. |
| Arquitectura Hexagonal | Estilo que separa el núcleo de la aplicación de los sistemas externos mediante puertos y adaptadores. | Gemini; concepto arquitectónico reconocido. |
| Ports and Adapters (Puertos y Adaptadores) | Los puertos expresan contratos que necesita o expone el núcleo; los adaptadores conectan esos contratos con tecnologías concretas, como CLI, archivos o bases de datos. | Gemini. |
| Regla de dependencia | Principio según el cual las capas externas pueden depender de las internas, pero el dominio no debe depender de detalles de infraestructura. | Gemini; relacionado con Clean Architecture. |
| SOLID | Conjunto de cinco principios de diseño orientado a objetos: responsabilidad única, abierto/cerrado, sustitución de Liskov, segregación de interfaces e inversión de dependencias. | Gemini. |
| SRP — Single Responsibility Principle | Una unidad de software debe tener una responsabilidad principal y una razón clara para cambiar. | Gemini; principio SOLID. |
| OCP — Open/Closed Principle | Un componente debe permitir extensión sin exigir modificaciones constantes de su núcleo estable. | Gemini; principio SOLID. |
| LSP — Liskov Substitution Principle | Una implementación derivada debe poder sustituir a su tipo base sin romper las expectativas del contrato. | Gemini; principio SOLID. |
| ISP — Interface Segregation Principle | Los consumidores no deberían depender de interfaces más amplias de lo que necesitan. | Gemini; principio SOLID. |
| DIP — Dependency Inversion Principle | Los módulos de alto nivel deben depender de abstracciones y no de implementaciones concretas. | Gemini; principio SOLID. |
| Inyección de dependencias (DI) | Técnica para proporcionar a un componente las dependencias que necesita, en lugar de construirlas rígidamente dentro de él. | Gemini. |
| Contenedor de dependencias | Mecanismo que configura y entrega dependencias a los componentes; no es obligatorio si una composición sencilla resuelve el problema. | Gemini; diseño, no requisito universal. |
| Acoplamiento débil | Grado reducido de dependencia directa entre componentes, que facilita sustituirlos o probarlos por separado. | Gemini; relacionado con arquitectura modular. |
| Alta cohesión | Una unidad agrupa responsabilidades que pertenecen al mismo propósito funcional. | Gemini. |
| Test-Driven Development (TDD) | Ciclo de desarrollo en el que se escribe primero una prueba que falla, se implementa lo mínimo para hacerla pasar y luego se refactoriza. | Gemini; metodología. |
| Test Oracle | Criterio o mecanismo que permite decidir si el resultado de una prueba es correcto. Puede ser una salida esperada, una propiedad, una comparación o una revisión experta. | Gemini; ampliar el concepto original de pruebas. |

## 2.2 Python moderno y análisis estático

| Término | Definición ampliada | Procedencia / estado |
| --- | --- | --- |
| PEP 695 | Propuesta aceptada para introducir sintaxis más directa de parámetros de tipo en funciones, clases y alias de tipos, incorporada en Python 3.12. | Gemini; Python oficial. |
| Type Parameter Syntax | Sintaxis como `def max[T](...)` o `class Box[T]` para declarar parámetros genéricos de tipo. | Gemini; Python 3.12+. |
| TypeAliasType | Tipo de objeto asociado a alias declarados con la nueva sentencia `type` de PEP 695. | Gemini; Python oficial. |
| Annotation Scope | Ámbito especial que Python utiliza para evaluar determinadas anotaciones y parámetros de tipo; tiene reglas propias de resolución de nombres. | Gemini; Python 3.12+. |
| `type_params` | Campo del AST que expone los parámetros de tipo en determinadas definiciones de funciones, clases y alias. | Gemini; validar según versión de Python analizada. |
| PEP 709 | Cambio de implementación que integra determinadas comprensiones de listas, conjuntos y diccionarios en el código contenedor, preservando el comportamiento de aislamiento de variables. | Gemini; Python 3.12+. |
| Inlined Comprehensions | Comprensiones optimizadas mediante integración en el ámbito de código que las contiene, en vez de compilarlas como funciones anidadas independientes. | Gemini; PEP 709. |
| Evaluación perezosa (Lazy Evaluation) | Evaluación diferida de una expresión o valor hasta que se necesita; PEP 695 aplica evaluación diferida a determinados alias y límites de tipos. | Gemini; concepto con alcance contextual. |

## 2.3 Seguridad, amenazas y cadena de suministro

| Término | Definición ampliada | Procedencia / estado |
| --- | --- | --- |
| Threat Modeling | Proceso estructurado para identificar activos, límites de confianza, amenazas, debilidades y controles antes o durante el diseño de un sistema. | Gemini; relacionado con NIST SSDF y prácticas de seguridad. |
| STRIDE | Modelo de clasificación de amenazas: Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service y Elevation of Privilege. | Gemini; modelo de análisis, no certificación de seguridad. |
| CWE | Common Weakness Enumeration: catálogo de debilidades comunes de software y hardware. Describe clases de debilidad, no necesariamente vulnerabilidades explotadas concretas. | Gemini; MITRE. |
| CVE | Common Vulnerabilities and Exposures: identificador público de una vulnerabilidad divulgada. Un identificador CVE no expresa por sí solo la severidad ni la explotabilidad. | Gemini; MITRE. |
| CVSS | Common Vulnerability Scoring System: sistema para expresar características y severidad técnica de vulnerabilidades mediante métricas y puntuaciones. | Gemini; FIRST. |
| SBOM | Software Bill of Materials: inventario estructurado de componentes, bibliotecas y dependencias que forman parte de un producto de software. | Gemini; seguridad de cadena de suministro. |
| CycloneDX | Formato y estándar abierto para representar SBOM y otros datos de componentes y cadena de suministro. | Gemini; verificar versión/especificación antes de adoptar. |
| SPDX | Estándar abierto para comunicar información de componentes, licencias y procedencia de software. Puede utilizarse como formato de SBOM. | Gemini; Linux Foundation. |
| SLSA | Supply-chain Levels for Software Artifacts: marco de niveles y requisitos para fortalecer la integridad y procedencia de artefactos de software, especialmente el proceso de compilación. | Gemini; usar versión vigente de la especificación. |
| Provenance de compilación | Evidencia verificable sobre quién o qué plataforma produjo un artefacto, con qué proceso y a partir de qué entradas. | Gemini; SLSA. |
| Attestation | Declaración estructurada y verificable que afirma propiedades sobre un artefacto, proceso o evento, normalmente respaldada por una identidad o firma. | Gemini; cadena de suministro. |
| DevSecOps | Integración de prácticas de seguridad en el ciclo de desarrollo, integración, entrega y operación; no consiste únicamente en añadir escáneres al pipeline. | Gemini. |
| CI/CD | Integración continua y entrega o despliegue continuos: automatización de compilación, pruebas y liberación de cambios. La entrega continua no implica necesariamente despliegue automático a producción. | Gemini. |
| SemVer | Esquema de versionado semántico MAJOR.MINOR.PATCH, sujeto a reglas de compatibilidad y cambios de API. | Gemini; especificación SemVer. |
| Versionado documental | Control explícito de versiones de documentos, esquemas, matrices y decisiones para identificar qué cambió, cuándo y con qué compatibilidad. | Gemini; propuesta metodológica. |
| Ruff | Herramienta rápida de linting y formateo para Python. Su adopción debe evaluarse frente a reglas, versiones y configuración reales del proyecto. | Gemini; herramienta, no estándar normativo. |

## 2.4 Datos y contexto electoral

| Término | Definición ampliada | Procedencia / estado |
| --- | --- | --- |
| Data Lineage (Linaje de datos) | Registro del origen de los datos, sus transformaciones, movimientos, dependencias y destinos a lo largo del ciclo de vida. | Gemini; gobernanza de datos. |
| Linaje de datos electorales | Aplicación del linaje a datos electorales: fuente oficial, fecha de corte, ámbito geográfico, transformaciones, reglas de agregación, versiones y salidas derivadas. | Gemini; adaptación conceptual para Electoral IA. |
| Data Governance | Políticas, roles, responsabilidades y controles para asegurar que los datos se administren de forma consistente, segura y responsable. | Gemini; gobernanza. |
| Data Quality | Grado en que los datos cumplen criterios definidos, como completitud, exactitud, consistencia, oportunidad, unicidad y validez. | Gemini; debe definirse por conjunto de datos. |
| Data Contract | Acuerdo explícito sobre estructura, tipos, significado, reglas de calidad, compatibilidad y responsabilidades de un conjunto de datos o interfaz. | Extensión conceptual; útil para evaluar integraciones. |
| Fuente de verdad (Source of Truth) | Fuente o registro autoritativo para un dato específico. Debe identificarse por dominio y no asumirse que un único sistema es fuente de verdad para todo. | Ya aparece en el expediente; se conserva como concepto transversal. |
| Metadatos | Datos que describen otros datos, por ejemplo origen, fecha, formato, responsable, licencia, versión y nivel de sensibilidad. | Extensión para gobernanza y trazabilidad. |

# 3. Aportes del informe Dynatrace sobre IA agéntica

Las siguientes definiciones se incorporan como vocabulario técnico. El informe de Dynatrace aporta contexto de adopción y operación, pero sus recomendaciones comerciales deben contrastarse con estándares y fuentes independientes.

| Término | Definición ampliada | Fuente / alcance |
| --- | --- | --- |
| Agentic AI (IA agéntica) | Sistemas de IA que pueden planear o ejecutar secuencias de pasos y utilizar herramientas para alcanzar objetivos, con distintos grados de autonomía y supervisión. | Informe Dynatrace; definición operativa, no una categoría regulatoria universal. |
| Agente de IA | Componente que recibe un objetivo o instrucción, decide pasos y puede invocar herramientas o servicios dentro de permisos definidos. | Dynatrace; contrastar con la documentación del framework utilizado. |
| Orquestación | Coordinación del flujo de tareas, agentes, modelos, herramientas, datos y reglas que componen una operación. | Dynatrace. |
| Sistema multiagente | Sistema en el que dos o más agentes colaboran, delegan o intercambian resultados para completar una tarea. | Dynatrace; añade complejidad de coordinación y control. |
| Tool Calling / Tool Invocation | Mecanismo por el que un modelo o agente solicita ejecutar una función, API o herramienta externa. La autorización debe aplicarse fuera de la decisión probabilística del modelo. | Dynatrace; seguridad OWASP. |
| RAG (Retrieval-Augmented Generation) | Técnica que recupera información de fuentes externas y la incorpora al contexto de un modelo para generar respuestas más fundamentadas y actualizadas. | Documentación Dynatrace; no garantiza por sí sola que la respuesta sea correcta. |
| Vector Database | Base de datos que almacena vectores o embeddings y permite recuperar elementos por similitud semántica. | Dynatrace; debe acompañarse de control de calidad, permisos y procedencia de documentos. |
| Prompt Injection | Ataque en el que instrucciones maliciosas dentro de una entrada buscan alterar el comportamiento previsto del modelo. | OWASP GenAI. |
| Indirect Prompt Injection | Inyección de instrucciones maliciosas en contenido externo que el agente consulta, recupera o procesa, como páginas web, archivos o respuestas de herramientas. | OWASP GenAI. |
| Guardrails | Controles que restringen o inspeccionan entradas, salidas y acciones para reducir comportamientos no permitidos. No sustituyen autorización, validación ni controles de acceso en los sistemas destino. | Dynatrace y OWASP; controles por capas. |
| Excessive Agency (Agencia excesiva) | Riesgo de conceder a un sistema LLM funciones, permisos o autonomía superiores a los necesarios para su tarea. | OWASP LLM Top 10. |
| Least Privilege (Mínimo privilegio) | Principio que concede a cada usuario, servicio o agente únicamente los permisos mínimos necesarios y durante el tiempo necesario. | Seguridad de sistemas; aplicar a herramientas y credenciales de agentes. |
| Human-in-the-Loop (HITL) | Patrón en el que una persona revisa, valida o autoriza una decisión o acción antes de que el flujo continúe. | Dynatrace/NIST; el punto de aprobación debe ser explícito. |
| Autonomía supervisada | Modo en el que el agente puede ejecutar tareas delimitadas, pero sus acciones o resultados están sujetos a monitoreo y reglas de aprobación. | Informe Dynatrace; clasificación operativa, no estándar formal. |
| Observabilidad de IA | Capacidad de inspeccionar y correlacionar señales del modelo, agentes, herramientas, orquestación, aplicaciones e infraestructura para comprender comportamiento y fallos. | Dynatrace; OpenTelemetry aporta convenciones de instrumentación. |
| Telemetría | Datos emitidos por un sistema para observar su comportamiento, como logs, métricas, trazas y eventos. | OpenTelemetry. |
| Log | Registro de un evento ocurrido en un sistema, con contexto y marca temporal cuando está instrumentado. | OpenTelemetry. |
| Métrica | Medición agregable de una propiedad del sistema a lo largo del tiempo, como latencia, tasa de errores o consumo. | OpenTelemetry. |
| Traza distribuida | Representación del recorrido de una operación a través de servicios o componentes relacionados. | OpenTelemetry. |
| Span | Unidad de trabajo o segmento dentro de una traza, con duración, contexto y atributos. | OpenTelemetry. |
| Convenciones semánticas | Nombres y atributos normalizados para describir señales de telemetría de forma consistente entre herramientas y proveedores. | OpenTelemetry. |
| OpenTelemetry (OTel) | Proyecto y conjunto de especificaciones, APIs, SDKs y herramientas para generar, recopilar y exportar telemetría. | Estándar abierto de instrumentación; no es una plataforma de observabilidad por sí solo. |
| OpenInference | Conjunto de convenciones e instrumentación orientadas a observar aplicaciones LLM y flujos de IA. Puede requerir normalización para interoperar con convenciones GenAI de OpenTelemetry. | Documentación Dynatrace; interoperabilidad a verificar. |
| AI Evaluation (Evaluación de IA) | Proceso sistemático que mide una salida frente a criterios definidos: referencia, política, prueba funcional o rúbrica de calidad. | Dynatrace; combinar métodos deterministas y revisión humana. |
| LLM-as-a-Judge | Uso de un modelo para puntuar o revisar la salida de otro modelo con una rúbrica. Su evaluación también puede contener sesgos o errores y requiere calibración humana. | Dynatrace; no sustituye pruebas deterministas. |
| Offline Evaluation | Evaluación sobre un conjunto de datos fijo antes de desplegar cambios en producción. | Dynatrace. |
| Online Evaluation | Evaluación sobre interacciones reales o tráfico de producción, en tiempo real o casi real, con muestreo y controles de coste/privacidad. | Dynatrace. |
| Model Drift | Cambio en el comportamiento o rendimiento de un modelo respecto a una referencia, asociado a cambios en datos, contexto o entorno. | Dynatrace; requiere métricas y umbrales específicos. |
| Data Drift | Cambio en la distribución o características de los datos de entrada respecto a una línea base. | Dynatrace. |
| Alucinación | Salida generada que presenta información falsa, inventada o no sustentada como si fuera cierta. | Riesgo de GenAI; requiere verificación contra fuentes. |
| Control Plane (Plano de control) | Capa lógica desde la que se definen políticas, permisos, configuración, supervisión y coordinación de operaciones. En el informe Dynatrace se propone observabilidad como plano de control; es una propuesta del proveedor, no una obligación arquitectónica. | Dynatrace; evaluar independientemente. |
| Señal determinística | Dato o resultado obtenido mediante una regla, fuente o cálculo cuyo resultado puede reproducirse bajo entradas y condiciones equivalentes. | Concepto usado por Dynatrace para contrastar la naturaleza probabilística de modelos generativos. |
| SLO (Service Level Objective) | Objetivo medible de nivel de servicio, definido sobre un indicador y una ventana temporal. | Ingeniería de confiabilidad. |
| Error Budget | Margen de incumplimiento permitido por un SLO durante una ventana determinada; ayuda a equilibrar cambios y estabilidad. | Ingeniería de confiabilidad. |
| Model Integrity | Confianza en la identidad, versión, configuración, origen y comportamiento esperado del modelo utilizado. | Dynatrace; debe traducirse a controles comprobables. |
| Outcome Metrics | Métricas que describen el resultado de negocio o de la tarea, no solamente la actividad técnica del sistema. | Dynatrace; deben definirse con métricas observables y atribuibles. |

# 4. Criterios para usar este glosario en INNGENIUS ELECTORAL IA

1. **No convertir vocabulario en implementación.** Que un término aparezca en Gemini o Dynatrace no significa que esté desarrollado, probado o aprobado.
2. **Conservar la procedencia.** Cada concepto debe indicar si procede del glosario original, de Gemini, del informe Dynatrace o de una fuente técnica externa.
3. **Verificar afirmaciones.** Para estándares y tecnologías se priorizarán especificaciones oficiales, documentación primaria y, cuando sea necesario, una segunda fuente independiente.
4. **Separar concepto, diseño y evidencia.** Usar los estados: DOCUMENTADO, DISEÑADO, IMPLEMENTADO, PROBADO, VALIDADO, PENDIENTE y NO VERIFICADO.
5. **Evitar duplicados.** Antes de añadir una entrada nueva, comparar término, sinónimos y definición con el glosario original. Si el término ya existe, ampliar la definición existente en lugar de duplicarlo.
6. **Versionar cambios.** Cada incorporación debe registrar fuente, fecha de consulta, versión de la especificación y razón de inclusión.
7. **Mantener el alcance actual.** Este glosario apoya el análisis documental y P01; no activa P03/P04 ni autoriza cambios al repositorio o al Tablero Maestro.

# 5. Fuentes externas para contraste

## Gestión de riesgo y desarrollo seguro

- [NIST AI Risk Management Framework 1.0](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-1.pdf) — funciones Govern, Map, Measure y Manage.
- [NIST Generative AI Profile — AI 600-1](https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence) — perfil de riesgos y prácticas para IA generativa.
- [NIST SP 800-218 — Secure Software Development Framework](https://csrc.nist.gov/pubs/sp/800/218/final) — prácticas de desarrollo seguro.
- [OWASP Top 10 for LLM Applications](https://owasp.org/projects/top-10-for-large-language-model-applications) — riesgos como prompt injection, manejo inseguro de salidas y agencia excesiva.
- [OWASP Prompt Injection](https://genai.owasp.org/glossary/prompt-injection/) — definición y modalidades de inyección directa e indirecta.
- [OWASP Top 10 for Agentic Applications](https://genai.owasp.org/2025/12/09/owasp-genai-security-project-releases-top-10-risks-and-mitigations-for-agentic-ai-security/) — riesgos específicos de aplicaciones agénticas.

## Python y arquitectura

- [Python 3.12 — What's New (español)](https://docs.python.org/es/3.12/whatsnew/3.12.html) — PEP 695 y annotation scopes.
- [PEP 709 — Inlined Comprehensions](https://peps.python.org/pep-0709/) — alcance y semántica de comprensiones integradas.
- [NIST SSDF](https://csrc.nist.gov/Projects/SSDF) — marco de desarrollo seguro.

## Observabilidad y sistemas agénticos

- [Dynatrace — The Pulse of Agentic AI in 2026](https://cdn.dm.dynatrace.com/assets/documents/reports/bae22697-agentic-ai-report-2026.pdf) — encuesta y modelo de observabilidad por capas.
- [Dynatrace — Terms and concepts about AI Observability and GenAI](https://docs.dynatrace.com/docs/observe/dynatrace-for-ai-observability/terms-and-concepts) — RAG, agentes, guardrails y evaluaciones.
- [Dynatrace — AI Observability](https://docs.dynatrace.com/docs/observe/dynatrace-for-ai-observability) — telemetría, trazas y operación de IA.
- [OpenTelemetry — General Semantic Conventions](https://opentelemetry.io/docs/specs/semconv/general/) — convenciones para spans, métricas, logs y eventos.
- [SLSA — Security Levels](https://slsa.dev/spec/v1.1/levels) — niveles de garantías de procedencia y seguridad de compilación. La documentación indica que existe una versión posterior; comprobar siempre la versión vigente antes de fijar requisitos.

# 6. Pendientes de esta edición

- [ ]  Revisar directamente `Manual.pdf` (DOC-IE-001) para verificar qué conceptos contiene, cuáles corresponden al aporte atribuido a Gemini y qué versión o autoría declara. El manual ya está identificado; no queda pendiente localizar una guía independiente.
- [ ]  Recuperar la matriz Gemini original en CSV/Markdown o una copia legible; el expediente señala que el PDF de matriz no pudo extraerse textualmente.
- [ ]  Reconciliar los 236 términos declarados con el contenido íntegro del PDF original y documentar los términos faltantes.
- [ ]  Reconciliar los 47 términos añadidos por Gemini con las entradas reales, no solo con el total declarado.
- [ ]  Incorporar la guía pendiente de Meta AI cuando el usuario la comparta.
- [ ]  Incorporar los hallazgos de los dos videos y del PDF pendiente antes de cerrar esta edición.
- [ ]  Revisar las definiciones contra fuentes primarias y registrar discrepancias o versiones obsoletas.

**Estado de esta página:** primera ampliación documental creada a partir del glosario original recuperado, los conceptos de Gemini descritos en el expediente V2.1 y el informe Dynatrace. No es todavía una edición final ni certifica la cobertura total del inventario histórico.