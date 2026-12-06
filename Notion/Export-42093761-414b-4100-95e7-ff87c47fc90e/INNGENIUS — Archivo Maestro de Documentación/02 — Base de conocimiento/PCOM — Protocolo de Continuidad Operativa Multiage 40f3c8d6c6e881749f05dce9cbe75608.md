# PCOM — Protocolo de Continuidad Operativa Multiagente y Estándar INNGENIUS 10/10

Confidencialidad: Interno
Dominio: Transversal
Estado: En revisión
ID documental: DOC-11
Proyecto: INNGENIUS ELECTORAL IA / INNGENIUS MODEL LAB
Resumen: Define la continuidad documental multiagente, roles actuales, gobierno de modelos, niveles de autorización y diez principios de calidad. Propuesta en revisión para P01; no autoriza aún cambios de repositorio.
Tipo: Arquitectura
Versión: 0.1

# Control documental

- **Estado:** En revisión.
- **Versión:** 0.1.
- **Naturaleza:** estándar/protocolo propuesto para revisión dentro de P01; la autorización para documentarlo no equivale a aprobación arquitectónica ni a permiso para modificar el repositorio.
- **Ámbito:** INNGENIUS ELECTORAL IA y su laboratorio independiente de evaluación de modelos, con aplicación transversal cuando se autorice.

# 1. Propósito

Establecer una fuente documental común para que distintos modelos y sesiones puedan colaborar en el mismo proyecto sin depender de la memoria interna de una conversación. El objetivo es conservar continuidad, consistencia, seguridad, trazabilidad e interoperabilidad al cambiar de modelo o de entorno.

# 2. Nomenclatura

**PCOM — Protocolo de Continuidad Operativa Multiagente.**

Es el flujo mediante el cual un modelo consulta las instrucciones y el estado documental, ejecuta únicamente una tarea autorizada, registra evidencias y deja el contexto actualizado para la siguiente sesión o modelo.

**Estándar INNGENIUS 10/10.**

Conjunto de principios de calidad y control: seguridad, corrección, trazabilidad, integridad, auditabilidad, interoperabilidad, mantenibilidad, reproducibilidad, revisión independiente y autorización humana.

Estos nombres se registran como nomenclatura de trabajo propuesta; su aprobación formal corresponde al gobierno de P01.

# 3. Arquitectura documental

| Artefacto | Responsabilidad | Ciclo de actualización |
| --- | --- | --- |
| [AGENTS.md](http://AGENTS.md) | Reglamento común: rol, stack verificado, convenciones, límites, procedimientos y rutas documentales. | Cambios controlados; revisión técnica. |
| opencode.json | Configuración de OpenCode y permisos efectivos de herramientas. | Solo después de inspeccionar versión y configuración existente. |
| PROJECT_[STATUS.md](http://STATUS.md) | Estado vigente, prioridades, fase activa, bloqueos y decisiones. | Cada cambio de estado validado. |
| ENGINEERING_[PROTOCOL.md](http://PROTOCOL.md) | Procedimientos de trabajo, auditoría, validación, revisión y entrega. | Cuando se apruebe un cambio metodológico. |
| TASK_[REGISTER.md](http://REGISTER.md) | Tarea autorizada, alcance, responsable/modelo asignado, dependencias y aceptación. | Antes y después de cada ejecución. |
| MODEL_[EVALUATION.md](http://EVALUATION.md) | Versiones, proveedores, perfiles, modalidad, resultados y límites observados de cada modelo. | Por campaña de evaluación. |
| SESSION_[BRIEF.md](http://BRIEF.md) | Paquete compacto, fechado y versionado para asistentes que no pueden leer directamente el repositorio o Notion. | Generado desde la documentación vigente; nunca es fuente primaria. |

Notion conserva el gobierno, las decisiones y el índice de evidencias. Git conserva código, pruebas, diffs y documentos operativos versionados. Dropbox puede conservar entregables y respaldos cuando exista un archivo que deba distribuirse o archivarse. No se crean copias redundantes sin propósito.

# 4. PCOM — flujo de continuidad

1. **Inicio de sesión:** identificar proveedor, modelo, versión/perfil, entorno y modalidad de trabajo.
2. **Carga de contexto:** consultar [AGENTS.md](http://AGENTS.md) y, según la tarea, PROJECT_[STATUS.md](http://STATUS.md), ENGINEERING_[PROTOCOL.md](http://PROTOCOL.md), TASK_[REGISTER.md](http://REGISTER.md) y MODEL_[EVALUATION.md](http://EVALUATION.md).
3. **Verificación del estado:** revisar rama, estado de Git, archivos relevantes, versión de herramientas y bloqueos. No asumir que un resumen conversacional es el estado vigente.
4. **Autorización de tarea:** confirmar que la tarea existe en el tablero o cuenta con autorización explícita; comprobar alcance, archivos permitidos, dependencias y criterio de aceptación.
5. **Plan previo:** presentar un plan corto antes de editar. Si hay ambigüedad material, detenerse y preguntar.
6. **Ejecución aislada:** cambios pequeños, limitados y reversibles; usar rama o copia de laboratorio cuando corresponda.
7. **Validación:** ejecutar pruebas definidas, inspeccionar diff y revisar seguridad, regresiones y cumplimiento.
8. **Revisión independiente:** el modelo que produjo el cambio no aprueba por sí solo su propio trabajo. La aceptación requiere verificación independiente y/o revisión humana según el riesgo.
9. **Registro:** guardar resultado, archivos modificados, comandos, pruebas, hashes cuando proceda, limitaciones, incidencias y decisión.
10. **Traspaso:** actualizar el estado documental y dejar un resumen de continuidad para el siguiente modelo. No declarar éxito si falta evidencia.

# 5. Compatibilidad entre entornos

- **OpenCode en Termux:** puede leer [AGENTS.md](http://AGENTS.md) y otros documentos disponibles en el repositorio cuando la configuración y el contexto de trabajo lo permiten. La carga efectiva debe verificarse en la versión instalada.
- **Aplicación DeepSeek en Android:** no debe suponerse que puede leer automáticamente el repositorio, [AGENTS.md](http://AGENTS.md), Notion o Dropbox. Para estas sesiones se entrega un SESSION_[BRIEF.md](http://BRIEF.md) o extracto controlado, copiado por el usuario o suministrado mediante una integración comprobada.
- **Cambio de modelo en OpenCode:** el archivo común de instrucciones reduce la repetición, pero cada sesión debe comprobar que las instrucciones fueron cargadas y que el modelo entiende la tarea.
- **Portabilidad:** mantener documentos en Markdown y formatos abiertos, con versiones y referencias, para evitar dependencia de un único proveedor.

# 6. Gobierno de modelos y responsabilidades vigentes

| Agente / herramienta | Función actual | Estado y límites |
| --- | --- | --- |
| GPT-6 | Orquestación conversacional, diseño de especificaciones, criterios de evaluación, análisis de evidencias y coordinación. | Coordinador de esta metodología; no tiene ejecución local automática por el solo hecho de coordinar. |
| DeepSeek — app Android | Asistencia y pruebas de desarrollo de código desde el POCO. | En evaluación; registrar por separado versión de app, modelo y resultados. No se presupone acceso automático a archivos locales. |
| DeepSeek — OpenCode/Termux | Pruebas de programación, razonamiento, seguimiento de instrucciones y comportamiento del agente. | En evaluación; registrar modelo/perfil, proveedor, entorno y modalidad. |
| GLM — OpenCode/Termux | Pruebas comparativas de desarrollo y cumplimiento de especificaciones. | En evaluación; no se le concede autoridad de producción por participar en el laboratorio. |
| Gemini | Apoyo de investigación, análisis de datos, estadística y visualización. | Colaborador analítico; no se presume que haya aprobado pruebas de ingeniería de código no ejecutadas. |
| OpenCode | Entorno/agente de interacción con modelos, repositorio y herramientas. | No es un modelo de IA; sus permisos y configuración deben auditarse. |
| Termux, Git y Python | Ejecución local, aislamiento, versionado, pruebas y trazabilidad. | Herramientas de infraestructura; comandos y versiones se registran. |

**Claude Code queda fuera de la arquitectura operativa y de las asignaciones actuales.** No se le atribuyen tareas de programación o auditoría mientras no exista acceso/plan de facturación y una decisión explícita de incorporarlo.

# 7. Niveles de autorización

| Nivel | Capacidad | Regla |
| --- | --- | --- |
| L1 | Leer e inspeccionar archivos permitidos. | Permitido según el alcance de la tarea. |
| L2 | Analizar y proponer código, diffs o parches. | Permitido; la propuesta no modifica por sí sola el repositorio. |
| L3 | Aplicar cambios en una rama o copia de trabajo y ejecutar pruebas. | Requiere permisos explícitos y alcance acotado. |
| L4 | Commit, push, migraciones, eliminación, publicación, despliegue o cambios irreversibles. | Confirmación humana explícita antes de ejecutar. |

La instrucción escrita en [AGENTS.md](http://AGENTS.md) orienta al modelo, pero no constituye una barrera de seguridad. Los permisos efectivos deben configurarse en OpenCode (por ejemplo, ask/deny/allow según la versión) y verificarse en ejecución. Nunca confiar exclusivamente en el prompt para bloquear comandos.

# 8. Estándar INNGENIUS 10/10

1. **Seguridad:** mínimo privilegio, protección de secretos y datos sensibles.
2. **Corrección:** requisitos verificables, pruebas y resultados reproducibles.
3. **Trazabilidad:** registrar origen, modelo, versión, prompt, cambios y evidencias.
4. **Integridad:** preservar baselines, datos, archivos y control de versiones.
5. **Auditabilidad:** diffs legibles, pruebas inspeccionables y decisiones documentadas.
6. **Interoperabilidad:** Markdown, formatos abiertos y exportación/importación verificable.
7. **Mantenibilidad:** modularidad, convenciones consistentes y cambios pequeños.
8. **Reproducibilidad:** entorno, dependencias, intérprete y comandos registrados.
9. **Revisión independiente:** separar generación, verificación y aceptación.
10. **Gobierno humano:** ninguna IA amplía su autoridad ni aprueba por sí sola su propio trabajo.

La denominación 10/10 representa los diez principios del estándar; no es una calificación automática ni una afirmación de que el proyecto ya cumple todos ellos.

# 9. Separación entre P01 y MODEL LAB

- P01 — Aseguramiento Arquitectónico y Calidad del Software conserva prioridad P0 crítica y es el único frente principal activo del proyecto electoral.
- La auditoría de DeepSeek y GLM pertenece a INNGENIUS MODEL LAB, como línea de evaluación independiente. Sus pruebas no autorizan modificaciones del repositorio electoral.
- La adopción de PCOM en el proyecto electoral debe incorporarse respetando la secuencia P01-F01→F07, sus dependencias y la aprobación correspondiente.
- Esta especificación no activa P02, P03, P04, ST09 ni integraciones aplazadas.

# 10. Criterios de aceptación para futura implantación

- La versión aprobada de [AGENTS.md](http://AGENTS.md) define reglas concisas, stack comprobado, límites y rutas documentales.
- La configuración OpenCode se basa en la versión instalada y aplica permisos efectivos verificables.
- Una sesión nueva de DeepSeek y otra de GLM pueden identificar el mismo estado y la misma tarea autorizada leyendo el paquete documental.
- La aplicación Android utiliza un paquete de sesión explícito; no se atribuye lectura automática de archivos.
- Una prueba de traspaso deja registro de contexto, diff, pruebas, bloqueos y siguiente paso.
- Se demuestra que acciones L4 requieren confirmación y que las credenciales no aparecen en logs ni documentos.
- La aceptación final la determina P01 con evidencia, no el agente que redactó la propuesta.

# 11. Riesgos y cuestiones abiertas

- Confirmar la sintaxis y comportamiento de [AGENTS.md](http://AGENTS.md) y permissions en OpenCode 1.19.5 instalado en Ubuntu Proot-Distro/Termux.
- Definir la ubicación exacta del repositorio electoral y su estructura real antes de fijar stack, comandos de prueba y rutas prohibidas.
- Comprobar qué documentos puede cargar cada proveedor y qué límites tiene el contexto.
- Definir generación/versionado del SESSION_[BRIEF.md](http://BRIEF.md) sin divergencia respecto de la fuente documental.
- No incluir secretos, datos personales electorales ni información restringida en paquetes de contexto para modelos externos.

# 12. Control de cambios

- 4 de noviembre de 2026 — Versión 0.1: formalización inicial a partir de la metodología discutida. Se incorpora PCOM, la separación de funciones, el estándar 10/10, los niveles de autorización y los criterios de aceptación. Estado En revisión; pendiente de revisión y aprobación técnica de P01.