# Caso E — NEON GT CONCEPT: 0-100 km/h en 1.8 s

## Fuente

Imagen “NEON GT CONCEPT — Hyper Future”, compartida por Christian
el 2026-12-02 y guardada en
`assets/imagenes/03-neon-gt-concept.jpg`. Datos de la imagen,
sin inventar nada más:

- ~1200 HP, eléctrico quad-motor
- 0-100 km/h en 1.8 s
- 4620 mm de largo, 2100 mm de ancho, 1080 mm de alto
- Levitación magnética (sin números en la imagen: no se calcula)

## Modelo

Aceleración constante: es la aceleración **media** entre 0 y
100 km/h. La imagen solo da el tiempo 0-100, no la curva real,
así que `v(t) = a·t` es el modelo, no una medición.

- `v_final = 100 km/h = 27.777778 m/s`
- `a = 27.777778 / 1.8 = 15.432099 m/s²`
- En g, con `g = 9.81 m/s²`: **`a = 1.5731 g`**
- `v(t) = a·t`, `s(t) = (1/2)·a·t²`

## Números verificados

| t (s) | v (km/h) | v (m/s) | s (m) |
|-------|----------|---------|-------|
| 0.5 | 27.78 | 7.716049 | 1.929012 |
| 0.9 | 50.00 | 13.888889 | 6.25 |
| 1.0 | 55.56 | 15.432099 | 7.716049 |
| 1.08 | 60.00 | 16.666667 | 9.00 |
| 1.8 | 100.00 | 27.777778 | **25.0** |

- Distancia 0-100: **25.0 m exactos**
  (`(1/2)·15.432099·1.8² = 25.0`)
- Potencia: `1200 HP = 882.60 kW` (HP métrico, 735.49875 W).
  Con HP imperial (745.699872 W) serían 894.84 kW; la imagen
  dice “~1200 HP”, así que la potencia es aproximada.
- Huella: `4.62 × 2.10 m = 9.702 m²`; largo/ancho = 2.2.

Controles independientes, con la plantilla de microMathematics:

- Integral Simpson de `v(t)` en `[0, 1.8]` = **25.0 m**, igual
  que `s(1.8)` por fórmula.
- Derivada numérica de `v(t)` en `t = 1` = **15.432099 m/s²**,
  igual que `a`.

## Archivos

- `src/neon_gt.py` — `kmh_a_ms()`, `aceleracion_neon()`,
  `velocidad()`, `distancia()`, `tiempo_a_velocidad()`,
  `hp_a_kw()`, `huella_m2()`, `resumen_neon()`.
- `examples/neon_gt.py` — el ejemplo paso a paso, con la
  plantilla de 5 pasos de microMathematics. Genera
  `examples/salidas/tabla_neon_gt.csv` y
  `grafica_neon_gt.svg`.
- `tests/test_neon_gt.py` — 9 tests con valores a mano,
  incluidos los dos controles independientes.

## Límites

- Aceleración constante es un modelo. Un quad-motor real no
  acelera igual en todo el rango; el 1.8 s es el dato, la recta
  es la aproximación.
- Sin la masa del auto en la imagen no se calculan fuerza
  (`F = m·a`) ni energía cinética (`E = (1/2)·m·v²`).
- La levitación magnética no tiene números en la imagen y no
  se programa aquí.
