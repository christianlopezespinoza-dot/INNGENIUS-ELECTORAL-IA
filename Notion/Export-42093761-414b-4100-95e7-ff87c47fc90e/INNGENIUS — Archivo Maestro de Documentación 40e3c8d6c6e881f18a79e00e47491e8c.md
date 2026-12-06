# INNGENIUS — Archivo Maestro de Documentación

# Propósito

Este espacio funciona como archivo maestro de conocimiento y continuidad de los trabajos INNGENIUS. Su objetivo es conservar decisiones, arquitectura, investigaciones, experimentos, resultados, procedimientos, incidencias y pendientes para que el avance no dependa exclusivamente de la memoria de una IA.

**Regla de documentación continua:** cada vez que se cierre una actividad relevante o se tome una decisión, registrar qué se hizo, por qué, evidencia disponible, resultado, estado, riesgos y siguiente paso. No presentar propuestas como decisiones aprobadas ni resultados no verificados como éxitos.

# Índice de líneas de trabajo

## 1. INNGENIUS ELECTORAL IA

Proyecto orientado a una plataforma de gestión y análisis electoral para Chiapas, con la sección electoral como unidad territorial fundamental.

### Gobierno y prioridades vigentes

- **P01 — Aseguramiento Arquitectónico y Calidad del Software (Auditoría Arquitectónica):** prioridad P0 crítica, en curso y único frente principal activo.
- **P02 — Ingeniería Python:** concluido; conservar como evidencia.
- **P03 — Geografía e Inteligencia Electoral (GIS):** definido, pendiente de activación operativa.
- **P04 — Inteligencia Electoral:** pendiente de activación.
- **ST09 — Unidad Jurídico-Electoral y Cumplimiento Normativo:** diseñada, pendiente de activación.

No cambiar prioridades, activar unidades ni modificar el repositorio electoral sin autorización explícita. Las ideas funcionales aportadas desde experiencia operativa se registran como propuestas para evaluación, no como autorización automática de desarrollo.

### Principio rector de ingeniería

> El objetivo no es tener un sistema que funcione cuando todo sale bien. Es tener un sistema diseñado para seguir operando, proteger la información y recuperarse cuando algo sale mal.
> 

Priorizar continuidad operativa, integridad de datos, resiliencia, disponibilidad, tolerancia a fallos, escalabilidad, observabilidad, recuperación y seguridad. El Día D electoral es un escenario crítico. Los riesgos deben identificarse, medirse, mitigarse y probarse.

### Entorno de referencia

- Dispositivo: Xiaomi POCO X6 Pro 5G.
- Android 16 y HyperOS 3.0.10.0.WNLMIXM.
- Desarrollo móvil mediante Termux y Ubuntu Proot-Distro.
- OpenCode 1.19.5.
- Nivel de Python declarado: básico.

No asumir acceso directo al dispositivo. Los comandos se ejecutan por el usuario y sus salidas se revisan como evidencia.

## 2. INNGENIUS MODEL LAB

Laboratorio separado del repositorio electoral. Su propósito es comparar modelos disponibles en OpenCode, registrar evidencia reproducible y construir gradualmente un **INNGENIUS Intelligent Model Router**.

### Estrategia

Asignar a cada tarea el menor esfuerzo de razonamiento que permita obtener una solución de calidad verificable. Escalar solo cuando la evidencia lo justifique. No buscar un ganador absoluto ni ejecutar todos los modelos en cada tarea.

Modelos y perfiles identificados:

- DeepSeek V4.1 Flash Free: perfiles Low (DSL), Default (DSD), High (DSH) y Max (DSM). Son perfiles de una misma familia, no cuatro modelos independientes.
- GLM-5.3-Flash Free: modelo/familia independiente.

Asignación inicial propuesta, pendiente de evidencia adicional:

- DSL: tareas sencillas y repetitivas de bajo riesgo.
- GLM: alternativa independiente, implementación o revisión según resultados.
- DSD: programación habitual y complejidad media.
- DSH: problemas complejos y depuración difícil.
- DSM: máxima complejidad o incertidumbre; uso reservado.

Clasificar dificultad (D0–D4) y riesgo (R0–R3) por separado. Una tarea sencilla puede tener riesgo alto. Para tareas críticas, usar revisión independiente y validación reforzada.

### Modalidades de evaluación

1. **Autónoma:** el modelo recibe especificación y entorno propios; no consulta soluciones de otros modelos.
2. **Investigativa:** puede consultar referencias autorizadas; evaluar investigación, comparación, justificación y mejora.

No penalizar el uso de referencias cuando la modalidad lo permite. Registrar cualquier acceso cruzado y clasificar correctamente la modalidad.

### Arquitectura documental y técnica prevista

SQLite como base inicial, JSONL para registros, Markdown para informes, SHA-256 para integridad y Git para versionado. No comenzar con infraestructura de nube o servicios innecesarios.

Entidades propuestas: modelos, variantes, desafíos, prompts, ejecuciones, artefactos, casos y resultados de prueba, evaluaciones, decisiones de enrutamiento y catálogo documental.

Registrar por ejecución: identificador, fecha, proveedor/modelo/perfil, versión conocida, modalidad, prompt y hash, baseline y hash, hash final, entorno, dependencias, archivos modificados, herramientas, permisos, resultados, defectos, tiempo y revisión humana. Si tokens o costes no están disponibles, registrar `unknown` o `not_available`; nunca inventarlos.

### Evaluación técnica acordada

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

Registrar Build, tiempo, tokens, llamadas, coste, éxito al primer intento, escalamiento y regresiones como métricas operativas separadas. Build no sustituye calidad.

### Challenge 01 — Cálculo de factura

- Alcance: corregir cálculo de subtotal para considerar cantidad por artículo.
- Restricción: modificar solo `invoice.py`; no modificar tests ni README.
- Baseline: 2 pruebas aprobadas y 1 fallida.
- GLM y DeepSeek produjeron la corrección funcional equivalente: precio por cantidad.
- Ambos terminaron con 3/3 pruebas y modificaron únicamente el archivo permitido.
- GLM tuvo un error aritmético en su explicación (17.50 en vez de 17.40); el código fue correcto.
- Resultado: empate técnico en este desafío. Challenge 01 cerrado.

### Challenge 02 — Cálculo robusto de órdenes

Especificación: precio finito y no negativo; cantidad entera positiva; tasas de impuesto y descuento finitas entre 0 y 1; rechazo de booleanos; TypeError para tipos incorrectos y ValueError para valores inválidos o campos ausentes. Solo modificar `[order.py](http://order.py)), sin dependencias ni ejecución de comandos/tests por el agente.

Baseline: 13 pruebas; 2 aprobadas, 10 fallidas y 1 error.

Resultados registrados:

| Ejecución | Pruebas funcionales | Resistencia | Build | Modalidad / observación |
| --- | --- | --- | --- | --- |
| GLM-5.3-Flash Free | 13/13 | 5/5 | 2:08 | Sin evidencia de acceso cruzado |
| DeepSeek V4.1 Flash Free — Default | 13/13 | 4/5 | 2:45 | Sin evidencia de acceso cruzado |
| DeepSeek V4.1 Flash Free — High | 13/13 | 5/5 | 3:19 | Investigativa con acceso cruzado |

Las pruebas de resistencia incluyeron enteros enormes, tasa fuera de rango, multiplicación de magnitud extrema, descuento del 100% e impuesto del 100%.

**Incidencia metodológica:** el registro de OpenCode demuestra que DeepSeek High leyó el baseline, la solución de GLM, la solución Default y archivos de prueba/documentación. No demuestra copia literal ni intención indebida. Clasificar como ejecución investigativa con referencias; no como comparación autónoma limpia.

**Incidencia de entorno:** la salida de pytest indicó Python 3.14.8 desde Termux (`/data/data/com.termux/files/usr/bin/python`), aunque los archivos estaban bajo la ruta de Ubuntu Proot. No invalida automáticamente los resultados, pero se debe normalizar el intérprete y entorno antes de comparaciones definitivas.

Hashes registrados para la solución High:

- `order.py`: `17b985e389d1d95b4c6b532d58ebe0dbeca951b8d33f156af196c31d770779af`
- `test_order.py`: `1c123840f39550b97b046abaeb1d03d672ce06802bbe2696ce1e156d11816506`
- `README.md`: `b6cd3b85716d33279a69aaf802459fe06fb6a2418681bc6621abcee0f550abb5`

No declarar un ganador general con un solo desafío. Mantener el laboratorio separado del repositorio electoral y no reutilizar datos sensibles.

### Siguiente paso registrado

Preparar una copia limpia de baseline en `challenge02/deepseek_max`, verificar hashes, seleccionar el perfil Max en OpenCode y ejecutar el mismo desafío con permisos mínimos. Después evaluar DSL. No reorganizar la estructura actual mientras Challenge 02 siga en curso.

# Protocolo de documentación continua

Para cada nueva actividad, crear o actualizar el documento temático correspondiente y mantener un registro de cambios cuando la evolución de una decisión sea relevante.

Cada registro debe distinguir:

- **Hecho / evidencia:** qué ocurrió y cómo se verificó.
- **Decisión aprobada:** qué se acordó explícitamente.
- **Propuesta:** qué se recomienda evaluar, sin asumir aprobación.
- **Interpretación:** qué significa la evidencia y cuáles son sus límites.
- **Pendiente / bloqueo:** qué falta y qué impide avanzar.
- **Siguiente paso:** acción concreta, dependencias y autorización requerida.

Al cerrar una prueba, guardar especificación, prompt, baseline, cambios, pruebas, resultados, hashes, entorno y evaluación. Al investigar, guardar fuentes, fecha de consulta, versión, afirmaciones respaldadas y vigencia conocida.

# Límites y control de integridad

- No inventar decisiones, responsables, fechas, resultados, métricas ni fuentes.
- No presentar propuestas como aprobadas.
- No afirmar que un documento fue guardado sin verificar la respuesta de Notion.
- No alterar prioridades ni repositorios protegidos sin autorización explícita.
- No guardar secretos, credenciales ni datos personales sensibles en documentación compartida o en proveedores de modelos externos.
- La memoria conversacional sirve para continuidad; este archivo y los artefactos técnicos constituyen el registro documental durable.

[01 — Portafolio de proyectos](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/01%20%E2%80%94%20Portafolio%20de%20proyectos%2071af58777ff74da3b03b7a628da1cb95_all.csv)

[02 — Base de conocimiento](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/02%20%E2%80%94%20Base%20de%20conocimiento%204d9ff2eea0614407aafb8dcfbdeadbd1_all.csv)

[03 — Registro de decisiones](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/03%20%E2%80%94%20Registro%20de%20decisiones%202b83b3cd62a640e991d19c36ddf19ac3_all.csv)

[04 — Experimentos y ejecuciones](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/04%20%E2%80%94%20Experimentos%20y%20ejecuciones%20489bf545d87a48a885c9ee6af8c05e39_all.csv)

[05 — Acciones y pendientes](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/05%20%E2%80%94%20Acciones%20y%20pendientes%2035f1c1d9a6ed4c178a2efd1e8eacc0d7_all.csv)

[06 — Fuentes y evidencias](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/06%20%E2%80%94%20Fuentes%20y%20evidencias%20507447b295d14e37ae481a8a67ed3cfd_all.csv)

[07 — Riesgos e incidencias](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/07%20%E2%80%94%20Riesgos%20e%20incidencias%20e54b4b38d3584be891dad0b295474213_all.csv)

[INNGENIUS ELECTORAL IA — Centro de proyecto](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/INNGENIUS%20ELECTORAL%20IA%20%E2%80%94%20Centro%20de%20proyecto%2040e3c8d6c6e88163b327dc502f5188bb.md)

[INNGENIUS MODEL LAB — Centro de laboratorio](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/INNGENIUS%20MODEL%20LAB%20%E2%80%94%20Centro%20de%20laboratorio%2040e3c8d6c6e881c99da9db562672f543.md)

[INNGENIUS — Gobierno, metodología y estándares](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/INNGENIUS%20%E2%80%94%20Gobierno,%20metodolog%C3%ADa%20y%20est%C3%A1ndares%2040e3c8d6c6e8816f9df5d591df2844aa.md)

# Navegación

- [Centro INNGENIUS ELECTORAL IA](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/INNGENIUS%20ELECTORAL%20IA%20%E2%80%94%20Centro%20de%20proyecto%2040e3c8d6c6e88163b327dc502f5188bb.md)
- [Centro INNGENIUS MODEL LAB](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/INNGENIUS%20MODEL%20LAB%20%E2%80%94%20Centro%20de%20laboratorio%2040e3c8d6c6e881c99da9db562672f543.md)
- [Gobierno, metodología y estándares](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/INNGENIUS%20%E2%80%94%20Gobierno,%20metodolog%C3%ADa%20y%20est%C3%A1ndares%2040e3c8d6c6e8816f9df5d591df2844aa.md)

Bases maestras: Portafolio de proyectos, Base de conocimiento, Registro de decisiones, Experimentos y ejecuciones, Acciones y pendientes, Fuentes y evidencias, Riesgos e incidencias.

## Bases maestras

1. [01 — Portafolio de proyectos](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/01%20%E2%80%94%20Portafolio%20de%20proyectos%2071af58777ff74da3b03b7a628da1cb95.md)
2. [02 — Base de conocimiento](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/02%20%E2%80%94%20Base%20de%20conocimiento%204d9ff2eea0614407aafb8dcfbdeadbd1.md)
3. [03 — Registro de decisiones](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/03%20%E2%80%94%20Registro%20de%20decisiones%202b83b3cd62a640e991d19c36ddf19ac3.md)
4. [04 — Experimentos y ejecuciones](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/04%20%E2%80%94%20Experimentos%20y%20ejecuciones%20489bf545d87a48a885c9ee6af8c05e39.md)
5. [05 — Acciones y pendientes](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/05%20%E2%80%94%20Acciones%20y%20pendientes%2035f1c1d9a6ed4c178a2efd1e8eacc0d7.md)
6. [06 — Fuentes y evidencias](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/06%20%E2%80%94%20Fuentes%20y%20evidencias%20507447b295d14e37ae481a8a67ed3cfd.md)
7. [07 — Riesgos e incidencias](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/07%20%E2%80%94%20Riesgos%20e%20incidencias%20e54b4b38d3584be891dad0b295474213.md)

[08 — Bitácora de actividad](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/08%20%E2%80%94%20Bit%C3%A1cora%20de%20actividad%207af38461b417421680bb63924bc22bbb_all.csv)

[INNGENIUS — Ecosistema de agentes, modelos y herramientas](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/INNGENIUS%20%E2%80%94%20Ecosistema%20de%20agentes,%20modelos%20y%20herra%2040e3c8d6c6e881d3b3c8d1316658c918.md)

- [INNGENIUS — Ecosistema de agentes, modelos y herramientas](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/INNGENIUS%20%E2%80%94%20Ecosistema%20de%20agentes,%20modelos%20y%20herra%2040e3c8d6c6e881d3b3c8d1316658c918.md)
- [Procedimiento de respaldo, exportación y recuperación](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/02%20%E2%80%94%20Base%20de%20conocimiento/PROCEDIMIENTO%20%E2%80%94%20Respaldo,%20exportaci%C3%B3n%20y%20recuperaci%2040e3c8d6c6e881ddb8dadd2a94af8bd1.md)
- [08 — Bitácora de actividad](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/08%20%E2%80%94%20Bit%C3%A1cora%20de%20actividad%207af38461b417421680bb63924bc22bbb.md)

[INNGENIUS CODE CHECKER V2 — Expediente técnico y auditoría](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/INNGENIUS%20CODE%20CHECKER%20V2%20%E2%80%94%20Expediente%20t%C3%A9cnico%20y%20a%2040e3c8d6c6e8815e8494f10b3d8323b7.md)

- [INNGENIUS CODE CHECKER V2 — Expediente técnico y auditoría](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/INNGENIUS%20CODE%20CHECKER%20V2%20%E2%80%94%20Expediente%20t%C3%A9cnico%20y%20a%2040e3c8d6c6e8815e8494f10b3d8323b7.md)

# Estado de implantación documental

**Versión inicial: 1.0 — estructura operativa creada el 2026-11-04.**

**Actualización 1.1 — 2026-11-04.** Se añadieron y poblaron relaciones nativas de una vía entre el portafolio y las bases operativas; se crearon campos de navegación cruzada para fuentes, decisiones, ejecuciones y riesgos; se revisaron las 12 fuentes técnicas y se actualizaron a Verificada con notas de alcance; se incorporó DOC-10, procedimiento de respaldo/exportación/recuperación; se añadieron cuatro acciones pendientes o bloqueadas y una entrada de bitácora. La exportación real, el simulacro de recuperación, los 23 archivos originales de Drive y los prompts/logs/diffs siguen pendientes o bloqueados.

## Componentes implantados

- 8 bases maestras: portafolio, conocimiento, decisiones, experimentos/ejecuciones, acciones, fuentes/evidencias, riesgos/incidencias y bitácora de actividad.
- Centros de proyecto para INNGENIUS ELECTORAL IA y MODEL LAB.
- Página de gobierno, metodología y estándares.
- Inventario del ecosistema de agentes, modelos y herramientas.
- Expediente técnico independiente de CODE CHECKER V2.
- Registros iniciales de proyectos, documentos, decisiones, tareas, ejecuciones, fuentes, riesgos y eventos.

## Cobertura histórica inicial

Se consolidó el contexto histórico disponible de P01–P04, ST09, Model Lab, Challenges 01 y 02, Code Checker V2, entorno móvil/OpenCode y ecosistema de herramientas.

## Pendientes de completitud

- Recuperar y revisar conversaciones históricas y archivos originales que no están disponibles íntegramente en el contexto actual.
- Incorporar los 23 archivos de Drive mencionados en la auditoría V2 cuando se tenga acceso a los archivos y confirmar su contenido.
- Incorporar los prompts exactos, logs completos, diffs y artefactos originales de cada ejecución cuando estén disponibles.
- Revisión documental de las 12 fuentes técnicas realizada el 2026-11-04; estado actualizado a **Verificada** para disponibilidad, identidad y metadatos visibles. Las notas conservan límites y distinguen especificaciones del proveedor de capacidades verificadas del endpoint OpenCode.
- Se añadieron propiedades de relación nativa entre los registros y el portafolio de proyectos; se añadieron campos de relación cruzada para fuentes, decisiones, acciones y riesgos. Falta poblar varias relaciones secundarias y verificar su navegación en vistas.
- Se documentó el procedimiento de exportación, verificación y recuperación. La exportación inicial y el simulacro de recuperación siguen pendientes de ejecución.

## Regla de continuidad

La documentación se actualizará durante las sesiones de trabajo en las que se disponga del contexto y la conexión. No existe sincronización invisible garantizada de todas las conversaciones o archivos; los hitos relevantes deben registrarse explícitamente y verificarse después de guardarse.

[Untitled](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/01%20%E2%80%94%20Portafolio%20de%20proyectos%2071af58777ff74da3b03b7a628da1cb95.md)

[Untitled](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/05%20%E2%80%94%20Acciones%20y%20pendientes%2035f1c1d9a6ed4c178a2efd1e8eacc0d7.md)

[Untitled](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/04%20%E2%80%94%20Experimentos%20y%20ejecuciones%20489bf545d87a48a885c9ee6af8c05e39.md)

sort: 
Desafío: descending

[Untitled](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/07%20%E2%80%94%20Riesgos%20e%20incidencias%20e54b4b38d3584be891dad0b295474213.md)

## Vistas y paneles creados

- Tablero operativo y calendario de entregas para acciones.
- Comparativa de ejecuciones para Model Lab.
- Portafolio por estado.
- Biblioteca documental.
- Control de riesgos.
- Verificación de fuentes.
- Paneles enlazados en esta página: portafolio, acciones abiertas, últimas ejecuciones y riesgos abiertos.

## Limitación estructural conocida

Las bases ya están creadas y contienen campos de proyecto para clasificar registros. Se implantaron relaciones nativas de una vía desde las bases operativas hacia el portafolio de proyectos y se vincularon los registros existentes con sus proyectos. También se añadieron campos de relación cruzada entre conocimiento/fuentes, decisiones/fuentes, ejecuciones/fuentes y acciones/riesgos. Las relaciones bidireccionales automáticas no quedaron habilitadas; los vínculos cruzados secundarios aún requieren poblarse y verificarse. No asumir sincronización automática entre propiedades independientes.

# Actualización — 4 de noviembre de 2026

Se formalizó la auditoría comparativa de modelos de IA como línea independiente de INNGENIUS MODEL LAB. La decisión, el programa metodológico y su acción operativa están registrados y enlazados:

- [Ubicar la auditoría comparativa de modelos de IA como línea independiente de INNGENIUS MODEL LAB](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/03%20%E2%80%94%20Registro%20de%20decisiones/Ubicar%20la%20auditor%C3%ADa%20comparativa%20de%20modelos%20de%20IA%20c%2040e3c8d6c6e881168d87f61edc30faf9.md).
- [INNGENIUS MODEL LAB — Programa de auditoría y evaluación comparativa de modelos de IA](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/INNGENIUS%20MODEL%20LAB%20%E2%80%94%20Centro%20de%20laboratorio/INNGENIUS%20MODEL%20LAB%20%E2%80%94%20Programa%20de%20auditor%C3%ADa%20y%20eval%2040e3c8d6c6e88154b8ade8e6b876b10b.md).
- [MODEL LAB — Operar el programa de auditoría comparativa de modelos de IA](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/05%20%E2%80%94%20Acciones%20y%20pendientes/MODEL%20LAB%20%E2%80%94%20Operar%20el%20programa%20de%20auditor%C3%ADa%20compar%2040e3c8d6c6e8814c902df97c0e8b21ff.md).

La auditoría de modelos no forma parte de P01 y no modifica la prioridad P0 del proyecto electoral. Se utiliza el tablero y las bases existentes; no se crea un sistema paralelo.

[INNGENIUS — Biblioteca de investigación: PDFs, guías y videos de IA](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/INNGENIUS%20%E2%80%94%20Biblioteca%20de%20investigaci%C3%B3n%20PDFs,%20gu%C3%ADa%2040f3c8d6c6e8816599e2ec5664519478.md)

[INNGENIUS MOBILE LAB — Arquitectura, comandos y plan de implementación](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/INNGENIUS%20MOBILE%20LAB%20%E2%80%94%20Arquitectura,%20comandos%20y%20pl%204103c8d6c6e881dab813f160d0907807.md)

# Índice de control actualizado — 6 de noviembre de 2026

Consultar el [INNGENIUS — Inventario maestro de proyectos, frentes y acciones](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/02%20%E2%80%94%20Base%20de%20conocimiento/INNGENIUS%20%E2%80%94%20Inventario%20maestro%20de%20proyectos,%20frent%204103c8d6c6e881c6957cdc4fd5a42b90.md), que consolida el portafolio formal, los frentes paralelos, las 16 acciones registradas y el estado de gobierno.

La [auditoría de los seis agentes especializados originales](INNGENIUS%20%E2%80%94%20Archivo%20Maestro%20de%20Documentaci%C3%B3n/05%20%E2%80%94%20Acciones%20y%20pendientes/P01%20%E2%80%94%20Auditor%C3%ADa%20de%20los%20seis%20agentes%20especializados%204103c8d6c6e881e490e7f5b387ffef25.md) se incorporó como acción P01 en curso, prioridad P0. Se deben preservar los perfiles originales y cotejar nombres, misiones y especialidades desde la Biblioteca Maestra; no inventar ni sustituirlos.