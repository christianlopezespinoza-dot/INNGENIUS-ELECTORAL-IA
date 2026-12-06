# MODEL LAB — Estrategia de evaluación y router inteligente

Confidencialidad: Interno
Dominio: Model Lab
Estado: Vigente
ID documental: DOC-6
Proyecto: INNGENIUS MODEL LAB
Resumen: Estrategia para caracterizar modelos y asignar tareas al menor esfuerzo de razonamiento que permita calidad verificable; primero evidencia, luego reglas deterministas y aprendizaje posterior.
Tipo: Arquitectura
Versión: 0.1

# Objetivo

Construir un Intelligent Model Router con base empírica, sin complejidad prematura.

# Principio

Cada tarea recibe la menor cantidad de recursos de razonamiento que permita una solución de calidad verificable. Escalar solo cuando la evidencia lo justifique.

# Fases

1. Gobierno y reglas del laboratorio.
2. Biblioteca documental de proveedores, modelos y OpenCode.
3. Base de evidencias SQLite, JSONL y Markdown.
4. Motor de desafíos con baseline y pruebas.
5. Caracterización autónoma e investigativa.
6. Router de reglas deterministas.
7. Integración controlada en repositorio de prueba.
8. Mejora continua y regresiones.

# Modelos conocidos

DeepSeek V4.1 Flash Free (Low, Default, High, Max) y GLM-5.3-Flash Free. Los perfiles de esfuerzo de DeepSeek no son modelos distintos. No asumir que los endpoints gratuitos exponen exactamente las capacidades de la API oficial.

# Métricas

Separar calidad técnica de eficiencia económica/operativa. Registrar tokens, llamadas, tiempo y coste como métricas distintas. Unknown cuando no estén disponibles.