# Caso H — De Chango a Inngenius: el mapa del dueño de negocio con IA

## Fuente

Mapa "De Chango a Inngenius", compartido por Christian el 2026-12-02.
Resumen en `docs/MAPA_CHANGO_A_INNGENIUS.md`. Datos del mapa, sin
inventar nada más:

- 10 niveles: Fundamentos Chango, Mentalidad, Prompts Millonarios,
  Sistemas, Ventas con IA, Automatiza tu Chamba, Crea Contenido,
  Escala, Monetiza, Conviértete en Inngenius
- Sistema de progreso: **100 puntos, 10 por nivel completado**
- Flujo: **IDEA → INVESTIGAR → ESQUEMA → PUBLICAR** (4 pasos)
- Consejo del mapa: **automatiza 1 tarea diaria**

Es el mapa gemelo del Caso G (ML Kids, 10 pasos): ese mapa ya
estaba programado como caso; este solo existía como documento y
como app interactiva, sin `src`, sin tests y sin salidas.

## Modelo

Con n el nivel completado (n = 0, 1, ..., 10), los puntos son:

- `p(n) = 10*n`
- `p(0) = 0, p(1) = 10, ..., p(5) = 50, p(10) = 100`

Es el medidor de evolución del mapa, no una medición: el mapa
solo da 10 niveles y 10 puntos por nivel, no una curva de
avance real.

## Números verificados

| n | Nivel | p(n) |
|---|-------|------|
| 0 | Chango (inicio) | 0 |
| 1 | Fundamentos Chango | 10 |
| 2 | Mentalidad | 20 |
| 3 | Prompts Millonarios | 30 |
| 4 | Sistemas | 40 |
| 5 | Ventas con IA | 50 |
| 6 | Automatiza tu Chamba | 60 |
| 7 | Crea Contenido | 70 |
| 8 | Escala | 80 |
| 9 | Monetiza | 90 |
| 10 | Conviértete en Inngenius | **100** |

- Progreso en nivel 5: **50% = 0.5**; en nivel 7 faltan **30 puntos**
- 70 puntos → nivel 7
- Flujo, reparto equitativo: tras ESQUEMA van **3/4 = 0.75**;
  cada paso vale 1/4 = 0.25
- Automatiza 1 tarea diaria: 7 días → **7 tareas**;
  30 días → **30 tareas**
- Ajuste lineal de los 11 puntos: **y = 10x + 0, R² = 1.0**,
  y proyecta p(10) = 100, igual que el modelo

Controles independientes, con la plantilla de microMathematics:

- Integral Simpson de `p(x) = 10x` en `[0, 10]` = **500**,
  igual que la integral analítica `[5x²]₀¹⁰ = 500`.
- Derivada numérica de `p` = **10** en cualquier x.

## Archivos

- `src/chango_inngenius.py` — `modelo()`, `puntos()`,
  `progreso()`, `puntos_restantes()`, `nivel_desde_puntos()`,
  `avance_flujo()`, `tareas_automatizadas()`, `resumen_chango()`.
- `examples/chango_inngenius.py` — el ejemplo paso a paso, con la
  plantilla de 5 pasos de microMathematics. Genera
  `examples/salidas/tabla_chango_inngenius.csv` y
  `grafica_chango_inngenius.svg`.
- `tests/test_chango_inngenius.py` — 9 tests con valores a mano,
  incluidos los dos controles independientes y el ajuste lineal.

## Límites

- Llegar a 100 puntos es la meta del mapa, no una garantía de
  resultado de negocio.
- El 25% por paso del flujo es un reparto equitativo, no un
  dato del mapa.
- "Automatiza 1 tarea diaria" es el consejo del mapa: 7 tareas
  en 7 días y 30 en 30 días son cuentas, no mediciones.
