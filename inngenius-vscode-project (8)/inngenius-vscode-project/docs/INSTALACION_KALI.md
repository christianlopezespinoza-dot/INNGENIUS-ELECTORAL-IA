# INNGENIUS en Kali Linux (HP de Christian)

Confirmado 2026-12-06: la HP corre Kali Linux. En Kali **no** va el
`.exe` de Windows ni el `.dmg` de macOS: va el paquete **.deb x64**.

## 1. VS Code

1. Abrir https://code.visualstudio.com/download
2. En la tarjeta **Linux**, elegir **.deb · x64** (el botón principal
   "Download for Linux" es ese mismo).
3. En la terminal, desde la carpeta de la descarga:

```bash
sudo apt install ./code_*.deb
```

Eso instala VS Code con su repositorio, así se actualiza solo con
`sudo apt update && sudo apt upgrade`.

## 2. Python y dependencias

```bash
sudo apt update
sudo apt install -y python3 python3-pip python3-venv
```

Dentro de la carpeta del proyecto, con entorno virtual (recomendado,
para no tocar el Python del sistema de Kali):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

`requirements.txt` solo pide `pytest>=8.0` y `numpy>=1.26`.
Sin venv también vale `pip install --user -r requirements.txt`,
pero el venv es lo limpio en Kali.

## 3. Probarlo

Todo con `python3`, no `python`:

```bash
python3 -m pytest tests -v
python3 examples/integral_fraccionaria.py   # Caso I
python3 examples/tabla_historica_corregida.py  # Caso L
python3 examples/f1_fractional_bot.py      # Caso K
```

## Verificación (2026-12-06, en Linux con Python 3.12.3)

- `python -m pytest tests -q`: **138 passed in 0.79s**
- Caso I corre limpio: `D^-1 f(8) = 85.333333333`,
  `D^-0.5 f(8) = 54.468919351`, Simpson en [0,2] = 1.333333333 exacto.
- Caso L corre limpio: `D^0.5 sin(π/2) = 0.619792030`,
  fase − RL en x=0, α=0.5 = 0.707106781.
- Caso K corre limpio: controles constante 0, recta +1 = 3.742410,
  `u²/2` = 27.444342 exactos.

Pendiente verificar en la HP misma de Christian: que el `.deb`
instale y que estos mismos comandos den los mismos números en Kali.
