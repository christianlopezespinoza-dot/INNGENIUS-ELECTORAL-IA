# MA-002 — Inferencia local, cuantización y modelos MoE: aportes seleccionados para INNGENIUS

# Dictamen ejecutivo

**Resultado: conservar conocimiento arquitectónico; no adoptar ni instalar todavía.**

El video aporta conceptos útiles para la estrategia tecnológica de INNGENIUS: ejecución local de modelos grandes, cuantización, gestión de memoria heterogénea, separación entre modelo/motor/agente y evaluación comparativa reproducible. No justifica comprar hardware ni integrar software en el repositorio electoral.

# Aportes que sí se conservan

## 1. Arquitectura MoE y cómputo disperso

Los modelos Mixture of Experts (MoE) mantienen una gran cantidad de parámetros totales, pero activan subconjuntos de expertos según la tarea/token. Esto permite estudiar modelos de alta capacidad con costos de cómputo por token inferiores a los de una arquitectura densa equivalente.

**Aplicación INNGENIUS:** criterio para evaluar modelos locales y proveedores; no asumir que el total de parámetros determina por sí solo el requisito de VRAM ni el rendimiento.

## 2. Cuantización como variable de ingeniería

Las variantes de baja precisión reducen almacenamiento y memoria a cambio de posibles desviaciones respecto de los pesos de mayor precisión. La selección no debe basarse únicamente en el tamaño del archivo o la velocidad declarada.

**Aplicación INNGENIUS:** incorporar precisión/calidad de cuantización como dimensión explícita del Model Lab. Comparar al menos calidad de respuesta, exactitud de código, tasa de errores, estabilidad en contexto largo, tokens/s, latencia inicial, memoria máxima y costo total.

Las cifras IQ1_M e IQ2_XS del video son resultados del expositor y no deben convertirse en valores de referencia universales.

## 3. Gestión de memoria heterogénea

El experimento distribuye componentes entre memoria unificada, RAM y almacenamiento SSD. Esto ilustra que el rendimiento depende de ancho de banda, latencia y patrón de acceso, no solo de capacidad nominal.

**Aplicación INNGENIUS:** al evaluar hardware para inferencia local, medir conjuntamente:

- capacidad y ancho de banda de memoria;
- compatibilidad real de GPU/CPU y kernels;
- proporción del modelo residente en RAM/VRAM;
- lecturas desde SSD y penalización por offload;
- temperatura y rendimiento sostenido;
- espacio de almacenamiento y margen operativo.

No extrapolar los resultados del GMKtec EVO-X3 a otros equipos ni asumir que 128 GB de memoria bastan para cualquier cuantización.

## 4. Separación de capas: modelo, formato, motor y agente

El video permite distinguir cuatro componentes que deben permanecer desacoplados:

1. **Modelo:** pesos y capacidades de inferencia.
2. **Formato/cuanti­zación:** representación y precisión de los pesos, por ejemplo GGUF.
3. **Motor de inferencia:** carga, ejecución, memoria y exposición de endpoints.
4. **Agente/aplicación:** herramientas, instrucciones, memoria de trabajo, permisos y flujo de ejecución.

**Aplicación INNGENIUS:** diseñar integraciones mediante adaptadores y APIs, evitando acoplar un agente a un único modelo o motor. Strata se conserva como candidato de evaluación separado; el video no demuestra que el expositor haya usado Strata. La transcripción menciona un fork de GGUF, kernels modificados y Ollama.

## 5. Inferencia local y privacidad

La ejecución local puede reducir la transferencia de información a proveedores externos, pero no garantiza privacidad por sí misma. Hay que auditar logs, telemetría, permisos de herramientas, almacenamiento, actualizaciones y acceso de agentes a archivos.

**Aplicación INNGENIUS:** considerar inferencia local para tareas que manejen información interna, siempre con controles de acceso, aislamiento, registro y pruebas de seguridad. No introducir datos electorales sensibles en un prototipo sin evaluación y autorización.

## 6. Evaluación de agentes y ciclo de corrección

Los ejemplos de desarrollo web, juegos y escenas 3D muestran un patrón útil: generar, inspeccionar el resultado, detectar defectos y solicitar correcciones. La demostración no prueba calidad de producción, pero sí refuerza la necesidad de evaluar ciclos completos de agente.

**Aplicación INNGENIUS:** en Test Factory, medir no solo si el modelo genera una respuesta, sino si el agente completa la tarea, valida el resultado, corrige fallos, conserva cambios trazables y evita modificaciones no autorizadas.

# Elementos descartados del alcance documental

Se omiten porque no aportan una decisión o capacidad reutilizable para INNGENIUS:

- Publicidad del patrocinador y licencias comerciales de Windows/Office.
- Opiniones promocionales y comparaciones absolutas con modelos propietarios sin protocolo homogéneo.
- Demostraciones de Tetris, clon de Mario, pueblo RPG, meteorito y sistema solar como evidencia de arquitectura; se consideran muestras visuales, no pruebas de calidad de producción.
- Velocidades, consumo y afirmaciones de calidad no reproducidas independientemente.
- Recomendación implícita de comprar un equipo de 128 GB.
- Instalación de DeepSeek 763B en el POCO X6 Pro 5G: no es un objetivo viable para el laboratorio móvil actual.

# Correcciones y límites de evidencia

- El contenido recibido es una transcripción aportada por el usuario; las pruebas de rendimiento descritas pertenecen al creador del video.
- No se ha reproducido el experimento ni validado el hardware.
- No se debe atribuir Strata al entorno del creador: la transcripción identifica un fork de GGUF y Ollama.
- Los nombres de versiones, parámetros, tablas Engram y cuantizaciones deben cotejarse contra la ficha exacta del modelo y el código correspondiente antes de usarse como especificación.
- La afirmación de superioridad frente a otros modelos no se acepta sin benchmarks comparables, versiones identificadas, configuración y resultados reproducibles.

# Decisión para INNGENIUS

**Conservar como conocimiento de arquitectura y criterios de evaluación. No adoptar todavía.**

| Elemento | Tratamiento |
| --- | --- |
| MoE y cómputo disperso | Conservar |
| Cuantización y evaluación de calidad | Conservar |
| Memoria unificada/RAM/SSD | Conservar como criterio de hardware |
| Separación modelo-formato-motor-agente | Conservar como principio arquitectónico |
| APIs/adaptadores independientes del proveedor | Conservar como principio de diseño |
| Strata | Candidato para evaluación aislada |
| DeepSeek V4.1 Flash 1017 | Candidato de benchmark, no aprobado |
| GMKtec EVO-X3 128 GB | Referencia de laboratorio, no compra aprobada |
| Demos y publicidad | Excluir del conocimiento operativo |

## Aplicación por plataforma

- **AI-Assisted:** evaluar modelos locales y remotos mediante adaptadores.
- **Custom Development:** mantener desacoplados los endpoints y motores de inferencia.
- **Data Platform:** evaluar procesamiento local solo cuando el caso de uso y los controles de datos lo justifiquen.
- **Test Factory / Model Lab:** establecer benchmarks reproducibles para modelo, cuantización, motor y agente.
- **INNGENIUS ELECTORAL IA:** posible aplicación futura, sin integración ni cambios al repositorio durante la auditoría P01.

# Próximas acciones propuestas — no ejecutadas

1. Añadir al programa de Model Lab una matriz de benchmark para modelos locales.
2. Comparar una misma tarea con distintas cuantizaciones y motores.
3. Evaluar Strata en un entorno aislado y compatible antes de considerarlo dependencia.
4. Preparar una ficha de requisitos mínimos de hardware basada en mediciones reproducibles.
5. Emitir un ADR únicamente cuando exista evidencia suficiente y una necesidad concreta.

# Fuentes

- Video original: [https://youtu.be/ets5ep2G5wA](https://youtu.be/ets5ep2G5wA)
- Repositorio Strata: [https://github.com/Niko1221/Strata](https://github.com/Niko1221/Strata)
- GGUF / llama.cpp: [https://github.com/ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- Ollama: [https://github.com/ollama/ollama](https://github.com/ollama/ollama)

**Estado documental:** análisis selectivo basado en la transcripción recibida. No equivale a validación experimental ni autoriza cambios de arquitectura, repositorios o despliegues.