# Proyecto INNGENIUS — VS Code
### De Chango a Inngenius, con el ADN de Panchito

**Dueño:** Christian
**Asistente:** Panchito, experto en cálculos matemáticos y ciencias exactas
**ADN:** Samuel Fuenlabrada de la Vega Trucíos, Serie Fuenlabrada, McGraw-Hill
**Semilla:** ISBN 970104706-0 — *Cálculo integral*, edición revisada 2004

## Cómo abrirlo en tu HP con Windows

1. Instala VS Code para Windows 64 bits desde https://code.visualstudio.com/
   - NO uses `VSCode-darwin-arm64.dmg`, ese es solo para Mac con chip Apple Silicon.
   - El archivo correcto es `VSCodeUserSetup-x64.exe`
   - O por terminal: `winget install Microsoft.VisualStudioCode`
2. Descomprime este proyecto y ábrelo en VS Code: `Archivo > Abrir carpeta > inngenius-vscode-project`
3. VS Code te va a sugerir instalar las extensiones recomendadas. Acepta.
4. Crea el entorno virtual y corre la demo:
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python src\main.py
python -m pytest tests -v
```

## Qué hay aquí

- `PANCHITO_DNA.md` — Las instrucciones de Panchito para cualquier agente de IA que trabaje en este proyecto. Léelo primero.
- `AGENTS.md` — Lo mismo, en formato para Claude Code y otros agentes.
- `.github/copilot-instructions.md` — Instrucciones para Muse / Copilot en VS Code.
- `src/fibonacci.py` — Tu código Fibonacci, N < 13, iterativo y recursivo con memoización. Ya corregido para que `fibonacci_rec` y `fibonacci_sequence` también rechacen booleanos.
- `src/math_fuenlabrada.py` — Fórmulas de la Serie Fuenlabrada: diferenciales, antiderivadas, integrales inmediatas, integración por partes, sustitución.
- `src/inngenius_agents.py` — Los 6 agentes: Explorador, Analista, Verificador, Sintetizador, Orquestador y Crítico.
- `src/main.py` — Demo en consola: Fibonacci + integral definida + flujo de agentes.
- `src/ml_kids.py` — Caso G, ML Kids: aprender ML jugando, Inngenius Kids 6-12. Datos [2, 4, 6, 8, 10, 12], patrón +2, modelo `f(n) = 2*n + 2`, siguiente dato **14**, accuracy 92% = 0.92, epochs 12/20 = 60%, faltan 8. Ejemplo en `examples/ml_kids.py`, salidas en `examples/salidas/` (tabla y gráfica). Ver `docs/ML_KIDS.md`. **93 tests en total, 9 nuevos de ML Kids.**
- `src/chango_inngenius.py` — Caso H, De Chango a Inngenius: el mapa del dueño de negocio con IA. 10 niveles, `p(n) = 10*n`, meta **100 puntos**, progreso en nivel 5 = 50%, en nivel 7 faltan 30 puntos, flujo IDEA → INVESTIGAR → ESQUEMA → PUBLICAR (tras ESQUEMA 75%), automatiza 1 tarea diaria (7 días → 7, 30 días → 30). Ejemplo en `examples/chango_inngenius.py`, salidas en `examples/salidas/` (tabla y gráfica). Ver `docs/CHANGO_INNGENIUS.md`. **102 tests en total, 9 nuevos de Chango a Inngenius.**
- `docs/MAPA_CHANGO_A_INNGENIUS.md` — Los 10 niveles de dueño de negocio con IA.
- `docs/MAPA_ML_KIDS.md` — Los 10 pasos para aprender ML jugando.
- `assets/imagenes/` — Las 5 imágenes de referencia, con su descripción en `assets/imagenes/README.md`: el cartel de INGENIUS.CO, la derivada fraccionaria de LiNeΔX, el NEON GT CONCEPT, la arquitectura BoTMaCHine - PIT SECTOR 9 y, desde el 2026-12-06, el F1 FRACTIONAL BOT V12.
- `src/graficas_micromathematics.py` — Plantilla estándar de gráficas en 5 pasos, basada en microMathematics Plus 2.23.3: intervalo, función, tabla, análisis (Simpson, derivada) y proyección (lineal/cuadrático, R²). Gráfica en SVG, sin matplotlib.
- `examples/graficas_estandar.py` — 3 casos estándar: x² en [0,2], cos vs Taylor N=5, datos + proyección. Salidas en `examples/salidas/` (.svg y .csv).
- `docs/HOJA_TRABAJO_MICROMATHEMATICS.md` — Cómo replicar la plantilla paso a paso en la app de microMathematics, y `docs/microMathematics-v2.23.3-es.pdf` — el manual original.
- `src/regresion_inngenius.py` — Regresión INNGENIUS α-Fibonacci, fórmula propia: ŷ(u) = a + b·u + c·u^0.5/Γ(1.5), pesos Fibonacci truncados en 13, con pruebas de alcance por rango y extrapolación acotada. Ver `docs/REGRESION_INNGENIUS.md`.
- `examples/regresion_inngenius.py` — Casos E1/E2/E3 de la regresión propia.
- `docs/ECC_COMPATIBILIDAD.md` — Nota: ecc-universal@2.2.3 sigue en V1, el port a JSON Schema + `ctx.tool.transform` necesita el plugin original (635 líneas), que no está en este proyecto.
- `docs/Area_entre_curvas.pdf` — Área entre curvas aplicada a crypto, Crypto Area Engine (CAE), 5 páginas, guardado el 2026-12-02. Resumen en `docs/AREA_ENTRE_CURVAS.md`: EMA9/EMA21, ventana 50, dominancia, VWAP y Z-score.
- `src/crypto_area_engine.py` — CAE programado: EMA9/EMA21, área acumulada/absoluta, dominancia, VWAP y Z-score, con señales LONG/SHORT/SQUEEZE/DÉBIL del PDF. Ejemplo en `examples/crypto_area_engine.py` con 120 velas sintéticas (backtesting, no dinero real): área Riemann 67.69, Simpson 69.57, dominancia final -1.0 → SHORT fuerte. Salidas en `examples/salidas/` (SVG y CSV).
- `examples/cae_datos_reales.py` — CAE con tus velas reales: pon tu CSV en `data/velas_reales.csv` (formato `timestamp,open,high,low,close,volume`; también acepta nombres en español y `;`) y corre `python examples\cae_datos_reales.py`, o pásale la ruta: `python examples\cae_datos_reales.py data\velas_ejemplo.csv`. El cargador `cargar_velas_csv` valida el archivo antes de calcular. Si no existe `data/velas_reales.csv`, genera `data/velas_ejemplo.csv` (120 velas sintéticas, solo para ver el formato) y corre el CAE sobre él: mismos resultados que el ejemplo sintético. 46 tests en total, 6 nuevos del cargador.
- `examples/derivada_fraccionaria.py` — Caso D, derivada fraccionaria de la lámina de LiNeΔX: `f(x) = x²/2` con `D^0.5 f(2) = 2.127692` y `D^α sin(x)` con `D^0.5 sin(1) = 0.846057`. Salidas en `examples/salidas/` (SVG y CSV).
- `src/integral_fraccionaria.py` — Caso I, integral fraccionaria: los α negativos de la misma lámina (Sección 2, α = -0.5 y -1), que el Caso D no cubría porque rechazaba α < 0. `D^-1 f = x³/6` (en x=2, 4/3, igual a la integral Simpson de f en [0,2]) y `D^-0.5 f(1) = 1/Γ(3.5) = 0.300901111`; `D^-1 sin(1) = 1 - cos(1) = 0.459697694`. Corrección: la fase `sin(x + απ/2)` de la Sección 3 vale con límite -∞; con límite 0 difiere en 1. Ejemplo en `examples/integral_fraccionaria.py`, salidas en `examples/salidas/` (tabla y gráfica con las 5 curvas). Ver `docs/INTEGRAL_FRACCIONARIA.md`. **111 tests en total, 9 nuevos del Caso I.**
- `src/caputo_vs_rl.py` — Caso J, Caputo vs Riemann-Liouville: las definiciones 3 y 5 de la misma lámina, que los casos D e I no distinguían porque con `f(0) = 0` coinciden. Con `f(x) = 1 + x²/2`, `D^0.5_RL f = D^0.5_C f + x^-0.5/Γ(0.5)`: en x=1 Caputo `0.752252778`, RL `1.316442362`, diferencia `1/√π = 0.564189584`; en x=2 Caputo `2.127692162`, RL `2.526634443`. Con `1 + sin(x)` la diferencia es la misma `1/√π`, porque solo depende de `f(0)`. Límite honesto: la definición 2 de Liouville para `x^(-2)` no se programa, `Γ(-1)` es un polo y la integral diverge en 0. Ejemplo en `examples/caputo_vs_rl.py`, salidas en `examples/salidas/` (tabla y gráfica). Ver `docs/CAPUTO_VS_RL.md`. **120 tests en total, 9 nuevos del Caso J.**
- `src/f1_fractional_bot.py` — Caso K, F1 Fractional Bot V12, de la imagen `05-f1-fractional-bot-v12.jpg`: ventana de 12 velas, velocidad fraccionaria `D^0.5` del ajuste cuadrático a los últimos 12 cierres (controles: constante 0, recta +1 → 3.742410, `u²/2` → 27.444342) combinada mitad y mitad con la dominancia EMA9/EMA21 del CAE: `S = 0.5·dominancia + 0.5·tanh(v_frac/3)`. Con las 120 velas sintéticas del CAE: score final -0.7084 → SHORT fuerte, y en la vela 90 el fraccionario ya es -0.82 mientras el CAE aún marca +0.55, así que el bot queda NEUTRAL en el giro. Backtesting sintético, no señal para operar con dinero real; "F1" es la identidad del logo, no un dato de F1 en la fórmula. Ejemplo en `examples/f1_fractional_bot.py`, salidas en `examples/salidas/` (tabla y 2 gráficas). Ver `docs/F1_FRACTIONAL_BOT.md`. **129 tests en total, 9 nuevos del Caso K.**
- `src/tabla_historica_corregida.py` — Caso L, tabla histórica corregida de la lámina de LiNeΔX, con la descripción que Christian pasó el 2026-12-06: "Laprôix" → Lacroix (1819), "Léonville" → Liouville (1832), a Cauchy le faltaba el ∫ y su denominador Γ(-α) no corresponde a una integral de orden ν > 0, y la fila de Laurent (1884) traía símbolos deformados. Verificaciones: Lacroix `D^0.5 x(1) = 1.128379167`, Liouville `D^0.5 e^(2x)(1) = 10.449703348`, Liouville `D^0.5 x^-2(1) = 1.329340388·i` (imaginario puro, sin curva real), Cauchy `I^1 (x²/2)(2) = 4/3` e `I^2 = 2/3`, también por Simpson. Seno en [0, 10] con la leyenda corregida: en x=0 la curva que vale 1 es α=1 (cos), en x=π/2 la que vale 1 es α=0 (sin); la fase `sin(x+απ/2)` se equivoca en x=0 por 0.707106781 con α=0.5. Ejemplo en `examples/tabla_historica_corregida.py`, salidas en `examples/salidas/` (tabla y gráfica del seno corregido). Ver `docs/TABLA_HISTORICA_CORREGIDA.md`. **138 tests en total, 9 nuevos del Caso L.**
- `src/micromathematics_inngenius.py` — Caso M, microMathematics INNGENIUS, la versión completa del manual v2.23.3 (no solo la plantilla de 5 pasos): hoja de trabajo con constantes, unidades, intervalos, funciones, matrices, vista de resultados, texto e imagen; §2 f/g/h en [-30, 30] (`f(0) = 25`, `g(0) = 1`), §3 polar caracol (`r(1) = 0.261341`) y arce japonés, §4 3D (`F(1, 0) = sin(3)`) con superficie por matrices y mapa de calor, §5.2 serie de binomios (`(1+3)² = 16` exacto) y §5.3 integral Simpson `7.794228634 = 9·√3/2`, §6.2 icono polar (`r(0) = 3.6`). Ejemplo en `examples/micromathematics_inngenius.py`, salidas en `examples/salidas/` (tablas, gráficas y mapa 3D). El manual en PDF es `docs/MICROMATHEMATICS_INNGENIUS.pdf` (7 páginas A4, se genera con `examples/crear_pdf_micromathematics.py`, necesita matplotlib). Ver `docs/MICROMATHEMATICS_INNGENIUS.md`. **147 tests en total, 9 nuevos del Caso M.**
- `src/gis_tuxtla.py` — Caso N, GIS base de Tuxtla Gutiérrez, Chiapas, para las elecciones locales del 6 de junio de 2027 (40 diputados: 24 MR + 16 RP). Distritos locales 1, 2 y 13 (cabecera Tuxtla), federales 6 y 9, **255 secciones** (clave INEGI 07101). Lista nominal con corte al 31 de agosto de 2026 (IEPC Anexo 6): D1 115 secciones y 183,763 electores, D2 87 secciones y 181,791, D13 107 secciones y 195,575; las 33 secciones de Tuxtla en el D2 son deducción (255 − 115 − 107), a confirmar con el catálogo EDMSLM. Fórmulas: participación = votos/lista nominal, % partido = votos/votos válidos, margen = % ganador − % segundo; join por clave `EE-DD-MMM-SSSS` (ej. `07-01-101-0001`) y cargador GeoJSON para cuando se descargue el Shapefile. Límite honesto: los polígonos oficiales del INE NO se pudieron descargar desde esta máquina (el SIGE no responde por terminal y descarga por formulario), así que el mapa es **esquemático** y los votos del ejemplo son **sintéticos**; `examples/descargar_cartografia_sige.py` documenta los pasos exactos para bajar la cartografía real. Ejemplo en `examples/gis_tuxtla.py`, salidas en `examples/salidas/` (tabla y mapa esquemático). Ver `docs/GIS_TUXTLA.md`. **156 tests en total, 9 nuevos del Caso N.**
- `src/pypiripau.py` — Fórmula PyPyRiPaU: pichar el IPS en un rango de 3 puntos por triangulación baricéntrica, sin perder la cola. `pichar_ips()` en `examples/pypiripau.py`, con gráfica en `examples/salidas/triangulo_pypiripau.svg`. Ver `docs/PYPIRIPAU.md`.
- `src/diferenciales.py` — Diferenciales de orden superior, con dx fijo: `dⁿy = f⁽ⁿ⁾(x) dxⁿ`. Ejemplo del libro, `y = 4x⁵ - 5x² - 1`, con `d³y = 240x² dx³` (240 en x=1, 960 en x=2, con dx=1). Ejemplo en `examples/diferenciales.py`, salidas en `examples/salidas/` (tabla y gráfica). Ver `docs/DIFERENCIALES.md`.
- `src/neon_gt.py` — Caso E, NEON GT CONCEPT de la imagen `03-neon-gt-concept.jpg`: 0-100 km/h en 1.8 s con aceleración constante, `a = 15.432099 m/s² = 1.5731 g`, distancia 0-100 = **25.0 m** exactos, ~1200 HP = 882.60 kW. Ejemplo en `examples/neon_gt.py`, salidas en `examples/salidas/` (tabla y gráfica). Ver `docs/NEON_GT.md`. **75 tests en total, 9 nuevos del NEON GT.**
- `src/jet_mach3.py` — Caso F, jet supersónico Mach 3 de la imagen `04-botmachine-mathgarage-pit-sector-9.jpg` (BoTMaCHine - PIT SECTOR 9): `v = 3 × 343 = 1029 m/s = 3704.4 km/h`, distancia en 60 s = **61740 m = 61.74 km**, 100 km en **97.181730 s**, 37.044 veces el NEON GT, fuel restante 78% / consumido 22%. Ejemplo en `examples/jet_mach3.py`, salidas en `examples/salidas/` (tabla y gráfica). Ver `docs/JET_MACH3.md`. **84 tests en total, 9 nuevos del jet Mach 3.**
- `tests/test_derivada_fraccionaria.py` — 7 tests nuevos para el caso D, con controles `α=0, 1, 2`.
- `tests/test_fibonacci.py` — Tus 8 tests. Ya verificados con Django 6.1.4 y Python puro.

## Los 6 agentes de INNGENIUS

1. **Explorador** — Busca información y ejemplos.
2. **Analista** — Encuentra el patrón y explica el porqué.
3. **Verificador** — Revisa cálculos, pasos y fuentes. No deja pasar errores.
4. **Sintetizador** — Resume en pasos claros, al estilo Fuenlabrada.
5. **Orquestador** — Coordina a los demás y decide el siguiente paso.
6. **Crítico** — Busca qué puede fallar y cómo mejorarlo.

Flujo simple de automatización: IDEA → INVESTIGAR → ESQUEMA → PUBLICAR

## Reglas de oro

- Empieza pequeño, automatiza 1 tarea diaria.
- Documenta cada prompt que funcione.
- Mide resultados cada semana.
- No automatices el caos, ordena primero.
- Sigue el mapa, mide, itera, escala.

Contacto INNGENIUS: +52 663 670 4644 — @inngenius.co
