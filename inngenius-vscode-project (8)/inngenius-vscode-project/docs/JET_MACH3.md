# Caso F — Jet supersónico Mach 3: BoTMaCHine - PIT SECTOR 9

## Fuente

Imagen “BoTMaCHine - MaTHGarage Architecture - PIT SECTOR 9”,
compartida por Christian el 2026-12-02 y guardada en
`assets/imagenes/04-botmachine-mathgarage-pit-sector-9.jpg`.
Datos de la imagen, sin inventar nada más:

- `self.mach = 3.0`, `HANGAR_MODE = ACTIVO`, `cooling = NOMINAL`
- `fuel = 78%`, Estado: OPERATIVO
- Velocidad: MACH 3 — SUPERSÓNICA, Modo: DESPEGUE
- 3 capas: Capa 1 MaTHGarage Engineer (ingeniería humana),
  Capa 2 MonKI.NnGeNiUs - La Voz (núcleo IA de voz),
  Capa 3 PIT SECTOR 9 - Acción (el jet)
- LOGS: SIN ERRORES, SEGURIDAD: ACTIVA
- La hora “23:47 UTC” del panel es la hora de la imagen, no un
  dato de vuelo: no se usa en ningún cálculo.

## Modelo

Crucero a Mach 3 constante: es la velocidad de crucero que da
la imagen. No da la curva de despegue, así que `v(t) = v` es el
modelo, no una medición.

- Velocidad del sonido: `a = 343 m/s` (aire a 20 °C, valor
  estándar de libro; **no está en la imagen**, se dice de frente)
- `v = 3 × 343 = 1029 m/s = 3704.4 km/h`
- `v(t) = 1029`, `s(t) = 1029·t`

## Números verificados

| t (s) | v (km/h) | s (m) | s (km) |
|-------|----------|-------|--------|
| 1 | 3704.4 | 1029 | 1.029 |
| 5 | 3704.4 | 5145 | 5.145 |
| 10 | 3704.4 | 10290 | 10.29 |
| 30 | 3704.4 | 30870 | 30.87 |
| 60 | 3704.4 | **61740** | **61.74** |

- Distancia en 60 s: **61740 m = 61.74 km**
- Tiempo para 1 km: **0.971817 s**; 10 km: **9.718173 s**;
  100 km: **97.181730 s**
- Contra el NEON GT (27.777778 m/s): **37.044 veces más rápido**
- Fuel: restante **78%**, consumido **22%** (de 100)

Sensibilidad a la temperatura del aire: a 15 °C, `a = 340.3 m/s`,
`v = 1020.9 m/s = 3675.24 km/h`, un 0.79% menos que a 20 °C.

Controles independientes, con la plantilla de microMathematics:

- Integral Simpson de `v(t)` en `[0, 60]` = **61740 m**, igual
  que `s(60)` por fórmula.
- Derivada numérica de `s(t)` en `t = 30` = **1029 m/s**,
  igual que `v`.

## Archivos

- `src/jet_mach3.py` — `mach_a_ms()`, `velocidad_jet()`,
  `velocidad()`, `distancia()`, `tiempo_a_distancia()`,
  `fuel_restante()`, `fuel_consumido()`, `resumen_jet()`.
- `examples/jet_mach3.py` — el ejemplo paso a paso, con la
  plantilla de 5 pasos de microMathematics. Genera
  `examples/salidas/tabla_jet_mach3.csv` y
  `grafica_jet_mach3.svg`.
- `tests/test_jet_mach3.py` — 9 tests con valores a mano,
  incluidos los dos controles independientes.

## Límites

- Mach 3 constante es un modelo de crucero. El despegue real
  acelera de 0 a Mach 3; la imagen no da esa curva ni el tiempo
  que tarda en llegar a Mach 3.
- Sin la tasa de consumo en la imagen no se calculan autonomía
  ni distancia máxima con el fuel del 78%: solo se reportan
  restante (78) y consumido (22).
- Sin la masa del jet en la imagen no se calculan fuerza
  (`F = m·a`) ni energía cinética (`E = (1/2)·m·v²`).
- La velocidad del sonido depende de la temperatura: 343 m/s
  es a 20 °C; a otra temperatura el Mach 3 cambia, como muestra
  el control a 15 °C.
