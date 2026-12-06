# Fórmula PyPyRiPaU

## Qué es, en claro

PyPyRiPaU es el nombre que le puso Christian a esta fórmula.
Aquí se arma con esta interpretación, para que él la corrija si
IPS era otra cosa:

- **IPS = Índice de Picheo Sintético**: un valor `v` asociado a un
  punto `(x, y)`.
- **Los 3 puntos** son los vértices de un triángulo:
  `P1=(x1,y1,v1)`, `P2=(x2,y2,v2)`, `P3=(x3,y3,v3)`.
- **Pichar IPS**: en el lenguaje coloquial de Christian, pichar
  significa invitar. Aquí cada vértice "picha" su IPS a un punto
  nuevo Q, con su peso baricéntrico. La función en código se llama
  `pichar_ips()`.
- **Triangular el picheo**: interpolar con coordenadas baricéntricas.
- **Sin perder la cola**: si Q está fuera del triángulo, no se
  recorta al borde. Se extrapola y se amortigua, para que la cola
  siga existiendo.

## La fórmula, paso a paso (estilo Fuenlabrada)

1. Área del triángulo:
   `A = 0.5 · |det(P2-P1, P3-P1)|`
   Si `A = 0`, los 3 puntos son colineales y no hay triángulo.

2. Coordenadas baricéntricas de Q:
   `Q = λ1·P1 + λ2·P2 + λ3·P3`, con `λ1+λ2+λ3 = 1`.
   Dentro si `λi >= 0` para los tres.

3. IPS lineal:
   `IPS_lineal(Q) = λ1·v1 + λ2·v2 + λ3·v3`

4. Cola:
   `d` = distancia de Q al triángulo (0 si está dentro),
   `L` = lado más largo, `d_norm = d / L`,
   `factor_cola = 1 / (1 + d_norm)^α`, α = 0.5 estándar.
   `IPS(Q) = v_media + (IPS_lineal(Q) - v_media) · factor_cola`

   Dentro: `factor_cola = 1`, `IPS = IPS_lineal`.
   Fuera: `factor_cola < 1`, la desviación se frena con raíz
   cuadrada. La dirección se conserva, la magnitud no se dispara
   ni se recorta a cero.

## Ejemplo verificado

Triángulo `P1=(0,0,10)`, `P2=(4,0,20)`, `P3=(0,3,30)`. Área 6.

- Q=(1,1), dentro: λ=(5/12, 1/4, 1/3), **IPS = 19.1667**.
- Q=(5,0), fuera: λ=(-1/4, 5/4, 0), IPS lineal 22.5,
  distancia 1, factor cola 0.9129, **IPS = 22.2822**.
  No se recortó a 20 (el borde) ni se dejó en 22.5 sin freno.
- Q en el centroide (4/3, 1): **IPS = 20**, la media.

## Archivos

- `src/pypiripau.py` — `ips_triangular()`, `pichar_ips()`,
  `ips_rango_3_puntos()`, `area_triangulo()`, `factor_cola()`.
- `examples/pypiripau.py` — los 3 casos, genera
  `examples/salidas/triangulo_pypiripau.svg`.
- `tests/test_pypiripau.py` — 10 tests con valores a mano.

## Límites

- Se necesitan exactamente 3 puntos no colineales.
- Si IPS era otra cosa (un índice de béisbol por lanzamiento,
  un índice de trading, etc.), cambia solo qué es `v`. La
  triangulación y la cola no cambian.
- La cola amortigua, no garantiza: a mucha distancia del
  triángulo, el IPS tiende a la media, y eso hay que decirlo.
