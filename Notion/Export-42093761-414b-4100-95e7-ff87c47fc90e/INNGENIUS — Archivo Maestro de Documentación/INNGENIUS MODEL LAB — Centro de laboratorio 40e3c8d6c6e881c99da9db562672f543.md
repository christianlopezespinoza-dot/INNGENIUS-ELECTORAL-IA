# INNGENIUS MODEL LAB — Centro de laboratorio

# Misión

Laboratorio independiente del repositorio electoral para caracterizar modelos disponibles, evaluar configuraciones, conservar evidencia reproducible y construir gradualmente el **INNGENIUS Intelligent Model Router**.

# Principio de asignación

> Cada tarea debe recibir la menor cantidad de recursos de razonamiento que permita obtener una solución de calidad verificable.
> 

No desperdiciar capacidad ni sacrificar calidad. Escalar solo cuando las pruebas o el riesgo lo justifiquen. No buscar un ganador absoluto ni ejecutar todos los modelos en cada tarea.

# Inventario

- DeepSeek V4.1 Flash Free: perfiles Low (DSL), Default (DSD), High (DSH), Max (DSM). Los perfiles pertenecen a una familia, no son modelos distintos.
- GLM-5.3-Flash Free: modelo independiente.
- OpenCode 1.19.5 dentro de Ubuntu Proot-Distro en Termux.

Las ofertas gratuitas pueden cambiar y no deben asumirse permanentes. Alias, proveedor y API no garantizan capacidades idénticas. Registrar versión, proveedor, fecha, perfil y límites observados.

# Modalidades

- **Autónoma:** no consulta soluciones de otros modelos.
- **Investigativa:** puede consultar referencias autorizadas; evaluar investigación, síntesis, justificación y mejora.

Registrar accesos cruzados. No etiquetar como autónoma una ejecución con acceso a soluciones ajenas.

# Clasificación

- Dificultad D0–D4.
- Riesgo R0–R3.
- Clasificar ambas dimensiones por separado: una tarea mecánica puede ser de riesgo crítico.

# Evaluación técnica acordada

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

Build, tiempo, tokens, llamadas, coste, éxito al primer intento, escalamiento y regresiones son métricas separadas. No inventar consumo cuando no esté disponible.

# Desafíos documentados

## Challenge 01 — Cálculo de factura

Baseline 2/3 tests. GLM y DeepSeek implementaron precio × cantidad; ambos 3/3. Diff limitado al archivo permitido. GLM cometió un error aritmético en la explicación, no en el código. Empate técnico; cerrado.

## Challenge 02 — Cálculo robusto de órdenes

Baseline: 13 pruebas, 2 aprobadas, 10 fallidas y 1 error.

| Ejecución | Funcional | Resistencia | Build |
| --- | --- | --- | --- |
| GLM-5.3-Flash Free | 13/13 | 5/5 | 2:08 |
| DeepSeek V4.1 Flash Free — Default | 13/13 | 4/5 | 2:45 |
| DeepSeek V4.1 Flash Free — High | 13/13 | 5/5 | 3:19 |

DeepSeek High accedió a baseline, GLM y Default. No hay prueba de copia literal ni intención indebida. Clasificar esa ejecución como investigativa con referencias, no como comparación autónoma limpia.

Incidencia de entorno: pytest reportó Python 3.14.8 desde Termux aunque los archivos estaban bajo Ubuntu Proot. Normalizar intérprete y entorno antes de comparaciones definitivas.

Hashes de la solución High:

- [order.py](http://order.py): `17b985e389d1d95b4c6b532d58ebe0dbeca951b8d33f156af196c31d770779af`
- test_[order.py](http://order.py): `1c123840f39550b97b046abaeb1d03d672ce06802bbe2696ce1e156d11816506`
- [README.md](http://README.md): `b6cd3b85716d33279a69aaf802459fe06fb6a2418681bc6621abcee0f550abb5`

# Siguiente paso registrado

Crear una copia limpia del baseline en `challenge02/deepseek_max`, verificar hashes, seleccionar Max, ejecutar con permisos mínimos y después evaluar DSL. No reorganizar el laboratorio durante el desafío en curso.

# Seguridad experimental

- Mantener el laboratorio separado del repositorio electoral y del Audit Engine.
- Usar datos sintéticos o públicos autorizados.
- No introducir secretos ni datos sensibles.
- Permisos mínimos; no autorizar carpetas padre o accesos amplios sin necesidad.
- Conservar logs, prompts, baseline, diffs, tests, entorno, hashes y resultados.

# Arquitectura futura

Primero evidencia y protocolos; después reglas deterministas del router; aprendizaje de patrones solo cuando exista historial suficiente. No construir complejidad antes de validar la necesidad.

# Registros relacionados

- [Portafolio de proyectos](01%20%E2%80%94%20Portafolio%20de%20proyectos%2071af58777ff74da3b03b7a628da1cb95.md)
- [Base de conocimiento](02%20%E2%80%94%20Base%20de%20conocimiento%204d9ff2eea0614407aafb8dcfbdeadbd1.md)
- [Registro de decisiones](03%20%E2%80%94%20Registro%20de%20decisiones%202b83b3cd62a640e991d19c36ddf19ac3.md)
- [Experimentos y ejecuciones](04%20%E2%80%94%20Experimentos%20y%20ejecuciones%20489bf545d87a48a885c9ee6af8c05e39.md)
- [Acciones y pendientes](05%20%E2%80%94%20Acciones%20y%20pendientes%2035f1c1d9a6ed4c178a2efd1e8eacc0d7.md)
- [Fuentes y evidencias](06%20%E2%80%94%20Fuentes%20y%20evidencias%20507447b295d14e37ae481a8a67ed3cfd.md)
- [Riesgos e incidencias](07%20%E2%80%94%20Riesgos%20e%20incidencias%20e54b4b38d3584be891dad0b295474213.md)

[INNGENIUS MODEL LAB — Programa de auditoría y evaluación comparativa de modelos de IA](INNGENIUS%20MODEL%20LAB%20%E2%80%94%20Centro%20de%20laboratorio/INNGENIUS%20MODEL%20LAB%20%E2%80%94%20Programa%20de%20auditor%C3%ADa%20y%20eval%2040e3c8d6c6e88154b8ade8e6b876b10b.md)

# Programa de auditoría de modelos de IA

Se formalizó una línea de trabajo de auditoría y evaluación comparativa de modelos de IA, independiente de P01 y alojada en INNGENIUS MODEL LAB.

- Programa y metodología: [INNGENIUS MODEL LAB — Programa de auditoría y evaluación comparativa de modelos de IA](INNGENIUS%20MODEL%20LAB%20%E2%80%94%20Centro%20de%20laboratorio/INNGENIUS%20MODEL%20LAB%20%E2%80%94%20Programa%20de%20auditor%C3%ADa%20y%20eval%2040e3c8d6c6e88154b8ade8e6b876b10b.md).
- Acción en el tablero: [MODEL LAB — Operar el programa de auditoría comparativa de modelos de IA](05%20%E2%80%94%20Acciones%20y%20pendientes/MODEL%20LAB%20%E2%80%94%20Operar%20el%20programa%20de%20auditor%C3%ADa%20compar%2040e3c8d6c6e8814c902df97c0e8b21ff.md).
- Decisión aprobada: [Ubicar la auditoría comparativa de modelos de IA como línea independiente de INNGENIUS MODEL LAB](03%20%E2%80%94%20Registro%20de%20decisiones/Ubicar%20la%20auditor%C3%ADa%20comparativa%20de%20modelos%20de%20IA%20c%2040e3c8d6c6e881168d87f61edc30faf9.md).

La línea utiliza las bases existentes de acciones, experimentos, decisiones y evidencias. No crea un tablero paralelo, no altera prioridades electorales y no autoriza cambios en el repositorio electoral.