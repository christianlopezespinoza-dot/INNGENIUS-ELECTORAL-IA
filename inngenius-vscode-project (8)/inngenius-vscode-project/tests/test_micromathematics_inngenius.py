"""Tests del Caso M — microMathematics INNGENIUS, versión completa.

Valores verificados a mano / contra el manual v2.23.3:
- |5 + 3i| = 5.830951895; 45°30'15" = 45.504166667°
- Matriz §1.2.5: M(5, 10) = -1.39106, M(10, 5) = -1.92467
- §2: f(0) = 25, g(0) = 1; f(30) = 17.785045
- Caracol: r1(0) = 1.1, r(1) = 0.261341; icono: s(0) = 4, r(0) = 3.6
- 3D: F(1, 0) = sin(3); superficie centro = 0 exacto
- Binomio α = 2: (1 + 3)² = 16; integral manual = 9·√3/2
"""
import math
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from graficas_micromathematics import intervalo
from micromathematics_inngenius import (
    Cantidad,
    Hoja,
    angulo_dms,
    arce_s1,
    arce_s2,
    binomio_exacta,
    convertir,
    curva_polar,
    f_grafica,
    funcion_3d_f,
    funcion_3d_r,
    g_grafica,
    h_grafica,
    integral_manual_exacta,
    integral_manual_simpson,
    matriz_manual_m,
    matriz_r_manual,
    numero_complejo,
    polar_a_cartesiano,
    punto_icono,
    r_arce,
    r_caracol,
    r_icono,
    r1_caracol,
    r2_caracol,
    resumen_vector,
    s_icono,
    serie_binomio,
    superficie_matrices,
    vista_resultados,
)


def test_constantes_y_complejo():
    z = numero_complejo(5, 3)
    assert z == 5 + 3j
    assert z.real == 5.0 and z.imag == 3.0
    assert abs(abs(z) - 5.830951895) < 1e-9
    assert abs(math.pi - 3.141592654) < 1e-9
    assert abs(math.e - 2.718281828) < 1e-9


def test_angulo_dms_y_unidades():
    assert abs(angulo_dms(45, 30, 15) - 45.504166667) < 1e-9
    assert abs(convertir(10, "km/hr", "m/s") - 2.777777778) < 1e-9
    assert abs(convertir(10, "m", "cm") - 1000) < 1e-9
    assert abs(convertir(math.pi, "rad", "°") - 180) < 1e-9
    assert abs(Cantidad(10, "km/hr").a("m/s").valor - 2.777777778) < 1e-9
    with pytest.raises(ValueError):
        convertir(10, "m", "s")
    with pytest.raises(ValueError):
        convertir(10, "m", "parsec")
    with pytest.raises(ValueError):
        angulo_dms(45, 60, 0)


def test_matriz_manual_y_fuera_de_rango_es_nan():
    m = matriz_manual_m()
    assert abs(m[5, 10] - (-1.39106)) < 1e-5
    assert abs(m[10, 5] - (-1.92467)) < 1e-5
    assert math.isnan(m[10j, 100])
    assert math.isnan(m[90, 210])
    assert math.isnan(m[-1, 0])
    r = matriz_r_manual()
    assert r.vector() == [5.0, 0.0, -4.0, 6.0]
    assert r[1] == 0.0
    assert math.isnan(r[4])
    assert math.isnan(r[-1])


def test_hoja_y_vista_de_resultados():
    hoja = Hoja()
    hoja.definir_constante("N", 200)
    hoja.definir_constante("r", 10, "m")
    assert hoja.valor("N") == 200
    assert hoja.valor("r").a("cm").valor == 1000
    xs = hoja.definir_intervalo("x", 0, 10, 101)
    assert len(xs) == 101 and xs[0] == 0.0 and xs[-1] == 10.0
    hoja.definir_funcion("f", lambda x: x**2)
    vista = hoja.calcular("f", "x")
    assert vista["n"] == 101
    assert vista["primeros"] == pytest.approx([0.0, 0.01, 0.04, 0.09, 0.16, 0.25])
    assert vista["ultimo"] == 100.0
    # Sin intervalo, la vista es solo el número.
    assert vista_resultados(2.5) == 2.5
    assert resumen_vector([1, 2, 3])["primeros"] == [1.0, 2.0, 3.0]
    hoja.agregar_texto("titulo", "Gráfica de una función")
    hoja.agregar_imagen("foto", "assets/imagenes/01-capital-combustible-inteligencia-motor.jpg")
    assert hoja.textos["titulo"].startswith("Gráfica")
    assert hoja.imagenes["foto"]["ruta"].endswith(".jpg")
    with pytest.raises(KeyError):
        hoja.valor("no_existe")


def test_grafica_funcion_seccion_2():
    assert f_grafica(0) == 25.0
    assert g_grafica(0) == 1.0
    assert h_grafica(0) == 1.0
    assert abs(f_grafica(30) - 17.785045) < 1e-6
    assert abs(g_grafica(30) - 7.389056) < 1e-6
    assert abs(h_grafica(30) - 7.389056) < 1e-6
    # h es el mínimo, así que nunca supera a f ni a g.
    for x in (-30, -10, 0, 10, 30):
        assert h_grafica(x) <= f_grafica(x) + 1e-12
        assert h_grafica(x) <= g_grafica(x) + 1e-12


def test_polar_caracol_y_arce():
    assert r1_caracol(0) == 1.1
    assert abs(r2_caracol(0) - 2.688501) < 1e-6
    assert r_caracol(0) == 0.0
    assert abs(r_caracol(1) - 0.261341) < 1e-6
    assert abs(r_caracol(10) - 2.940613) < 1e-6
    assert arce_s1(0) == 1.0
    assert abs(arce_s2(0) - 0.95) < 1e-12
    assert r_arce(0) == 0.0
    assert abs(r_arce(1, ruido=0.0) - 0.542788) < 1e-6
    x, y = polar_a_cartesiano(1, 0)
    assert (x, y) == (1.0, 0.0)
    x, y = polar_a_cartesiano(1, math.pi / 2)
    assert abs(x) < 1e-12 and abs(y - 1) < 1e-12
    xs, ys = curva_polar(np.array([0.0, math.pi / 2]), lambda f: 2.0)
    assert abs(xs[0] - 2) < 1e-12 and abs(ys[1] - 2) < 1e-12


def test_icono_seccion_6_2():
    assert s_icono(0) == 4.0
    assert r_icono(0) == 3.6
    assert punto_icono(0) == (3.6, 0.0)
    assert abs(s_icono(1) - 2.192244) < 1e-6
    assert abs(r_icono(1) - 2.012480) < 1e-6


def test_3d_y_superficie_por_matrices():
    assert funcion_3d_f(0, 0) == 0.0
    assert abs(funcion_3d_f(1, 0) - math.sin(3)) < 1e-12
    assert funcion_3d_f(0, 1) == 0.0
    assert funcion_3d_r(1, 1) == 0.0
    assert abs(funcion_3d_r(1, 2) - (-0.958924)) < 1e-6
    sup = superficie_matrices(100, 100)
    assert sup["xn"][50] == 0.0 and sup["ym"][50] == 0.0
    assert sup["r"][50, 50] == 0.0 and sup["t"][50, 50] == 0.0
    assert sup["F"][50, 50] == 0.0
    assert sup["F"].shape == (101, 101)


def test_binomio_e_integral_manual():
    assert serie_binomio(3, 2, 2) == 16.0
    assert abs(serie_binomio(3, 2, 5) - binomio_exacta(3, 2)) < 1e-12
    assert abs(serie_binomio(0.25, 0.5, 10) - math.sqrt(1.25)) < 1e-6
    assert abs(binomio_exacta(0.25, 0.5) - math.sqrt(1.25)) < 1e-12
    assert abs(integral_manual_exacta() - 7.794228634) < 1e-9
    assert abs(integral_manual_exacta() - 9 * math.sqrt(3) / 2) < 1e-12
    # Simpson, como en el manual §5.3: error del orden de 1e-9 o menos.
    assert abs(integral_manual_simpson() - integral_manual_exacta()) < 1e-6
    # El intervalo del ejemplo usa N = 300 puntos, como en §2.
    xs = intervalo(-30, 30, 301)
    assert len(xs) == 301
