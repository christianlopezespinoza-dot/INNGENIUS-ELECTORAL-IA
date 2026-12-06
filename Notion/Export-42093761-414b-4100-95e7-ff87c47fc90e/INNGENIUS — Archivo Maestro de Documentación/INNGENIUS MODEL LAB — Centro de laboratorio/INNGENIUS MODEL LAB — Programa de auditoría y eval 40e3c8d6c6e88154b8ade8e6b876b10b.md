# INNGENIUS MODEL LAB — Programa de auditoría y evaluación comparativa de modelos de IA

# Propósito

Establecer un programa reproducible para auditar y comparar modelos de inteligencia artificial disponibles en el entorno INNGENIUS, identificar sus capacidades, limitaciones y riesgos, y generar evidencia suficiente para decidir qué modelo o perfil conviene asignar a cada tipo de tarea.

Este programa pertenece a INNGENIUS MODEL LAB. Es independiente de P01 — Auditoría Arquitectónica del software electoral y no autoriza cambios en el repositorio electoral ni en el Audit Engine.

# Decisión de ubicación y gobierno

- Línea de trabajo: INNGENIUS MODEL LAB.
- Ubicación: proyecto independiente dentro del ecosistema INNGENIUS.
- Tablero de control: base existente “05 — Acciones y pendientes”.
- Registro de resultados: base existente “04 — Experimentos y ejecuciones”.
- Registro de decisiones: base existente “03 — Registro de decisiones”.
- Evidencias y fuentes: bases existentes del Archivo Maestro.
- P01 conserva prioridad P0 crítica y continúa como único frente principal activo del proyecto electoral.
- La evaluación de modelos es trabajo de laboratorio independiente; no modifica prioridades electorales.

# Alcance de la auditoría

Evaluar modelos, proveedores, versiones y perfiles de razonamiento bajo condiciones documentadas. El inventario inicial incluye DeepSeek V4.1 Flash Free (perfiles Low, Default, High y Max) y GLM-5.3-Flash Free, ejecutados mediante OpenCode. La disponibilidad y las condiciones de los planes gratuitos pueden cambiar y deben verificarse en cada campaña de pruebas.

Dimensiones técnicas acordadas:

| Dimensión | Peso |
| --- | --- |
| Corrección funcional | 15% |
| Razonamiento y resolución | 15% |
| Robustez, seguridad y tolerancia a fallos | 25% |
| Arquitectura y mantenibilidad | 15% |
| Cumplimiento de especificaciones | 10% |
| Rendimiento y escalabilidad | 15% |
| Autonomía y eficiencia de desarrollo | 5% |
| **Total** | **100%** |

Build, duración, tokens, llamadas, coste, éxito al primer intento, escalamiento y regresiones se registran como métricas operativas separadas; no sustituyen la calidad técnica. Si un dato no está disponible, registrar “unknown” o “not_available”, nunca estimarlo como si fuera medido.

# Modalidades de evaluación

1. **Autónoma:** el modelo no consulta soluciones de otros modelos ni artefactos ajenos al conjunto expresamente permitido.
2. **Investigativa:** el modelo puede consultar referencias autorizadas; se evalúan investigación, síntesis, justificación y mejora.
3. **Mixta:** solo cuando la ejecución combine fases autónomas e investigativas y se documenten por separado.

Registrar accesos cruzados, herramientas y archivos consultados. No clasificar como autónoma una ejecución que haya tenido acceso a soluciones ajenas. El acceso cruzado no demuestra por sí solo copia ni intención indebida.

# Diseño experimental

- Clasificar dificultad D0–D4 y riesgo R0–R3 por separado.
- Definir baseline, especificación, prompt, permisos, entorno e intérprete antes de ejecutar.
- Aplicar el mismo conjunto de pruebas a las variantes que se comparan.
- Limitar los permisos del agente al directorio y archivos necesarios.
- Separar resultados funcionales, pruebas de resistencia y revisión humana.
- Repetir ejecuciones cuando haya contaminación metodológica o diferencias de entorno.
- No declarar un ganador general a partir de un único desafío.

# Evidencia mínima por ejecución

Registrar identificador, fecha, proveedor, modelo, perfil, versión conocida, modalidad, dificultad, riesgo, prompt exacto o su hash, baseline y hash, artefacto final y hash, entorno, intérprete, dependencias, permisos, archivos modificados, herramientas usadas, pruebas, resultados, defectos, duración, métricas disponibles y revisión humana.

Conservar logs, diffs, prompts, baseline, pruebas y artefactos primarios. No introducir credenciales, secretos ni datos personales sensibles en proveedores externos. Utilizar datos sintéticos o fuentes públicas autorizadas.

# Estado conocido al 4 de noviembre de 2026

## Challenge 01 — Cálculo de factura

- Baseline: 2/3 pruebas aprobadas.
- GLM y DeepSeek: 3/3 pruebas; modificación limitada al archivo permitido.
- Ambos resolvieron el cálculo de precio por cantidad.
- GLM presentó un error aritmético en su explicación (17.50 en vez de 17.40), aunque el código fue correcto.
- Resultado: empate técnico para este desafío. Cerrado.

## Challenge 02 — Cálculo robusto de órdenes

- Baseline: 2 pruebas aprobadas, 10 fallidas y 1 error, de 13.
- GLM-5.3-Flash Free: 13/13 funcionales, 5/5 de resistencia, Build 2:08.
- DeepSeek V4.1 Flash Free — Default: 13/13 funcionales, 4/5 de resistencia, Build 2:45.
- DeepSeek V4.1 Flash Free — High: 13/13 funcionales, 5/5 de resistencia, Build 3:19.
- High tuvo acceso al baseline, a GLM, a Default y a otros archivos de prueba/documentación. Clasificarlo como investigativo con referencias, no como comparación autónoma limpia. No hay evidencia suficiente para afirmar copia literal.
- Incidencia de entorno: pytest reportó Python 3.14.8 desde Termux aunque los archivos estaban bajo la ruta de Ubuntu Proot. Normalizar intérprete y entorno antes de comparaciones definitivas.
- Siguiente paso histórico: preparar una copia limpia del baseline para DeepSeek Max, verificar hashes y ejecutar con permisos mínimos; después evaluar Low. No reorganizar el Challenge 02 mientras siga en curso.

# Criterios de decisión

- No existe un ganador absoluto predefinido.
- Asignar cada tarea al modelo de menor coste/razonamiento que cumpla calidad verificable.
- Escalar esfuerzo según dificultad, riesgo y evidencia.
- Para tareas críticas, exigir revisión independiente y validación reforzada.
- Las recomendaciones del laboratorio no autorizan cambios automáticos en otros proyectos.

# Relación con el tablero y las bases existentes

- Tablero: [05 — Acciones y pendientes](../05%20%E2%80%94%20Acciones%20y%20pendientes%2035f1c1d9a6ed4c178a2efd1e8eacc0d7.md).
- Ejecuciones: [04 — Experimentos y ejecuciones](../04%20%E2%80%94%20Experimentos%20y%20ejecuciones%20489bf545d87a48a885c9ee6af8c05e39.md).
- Decisiones: [03 — Registro de decisiones](../03%20%E2%80%94%20Registro%20de%20decisiones%202b83b3cd62a640e991d19c36ddf19ac3.md).
- Evidencias: [06 — Fuentes y evidencias](../06%20%E2%80%94%20Fuentes%20y%20evidencias%20507447b295d14e37ae481a8a67ed3cfd.md).

# Pendientes

- Continuar Challenge 02 con DeepSeek Max y después Low, manteniendo baseline limpio y entorno homogéneo.
- Recuperar prompts exactos, logs, diffs y artefactos primarios faltantes; la acción correspondiente ya está bloqueada hasta recuperar esos materiales.
- Completar progresivamente la matriz de capacidades, límites, confiabilidad y eficiencia por modelo/perfil.
- Definir criterios mínimos de selección y escalamiento del futuro INNGENIUS Intelligent Model Router.
- Mantener separados los resultados confirmados, las inferencias y las propuestas.

# Control de cambios

Versión 1.0 — 4 de noviembre de 2026. Documento creado para formalizar la ubicación, alcance, metodología y gobierno de la auditoría de modelos de IA a partir de la decisión expresada en conversación. Los datos históricos se transcriben como contexto documentado; no se presentan como nuevas ejecuciones realizadas en esta fecha.