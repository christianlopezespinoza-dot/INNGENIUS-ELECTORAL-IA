# INNGENIUS MOBILE LAB — Arquitectura, comandos y plan de implementación

# Ficha ejecutiva

**Propósito:** convertir el POCO X6 Pro 5G + Termux en un laboratorio móvil reproducible para automatización Python, control de versiones, acceso a servicios y asistencia de modelos de IA.

**Estado:** propuesta técnica documentada; no ejecutada ni integrada.

**Origen:** auditoría de siete bloques de comandos compartidos desde Meta AI, corregidos y reorganizados.

**Alcance:** laboratorio móvil independiente. No modifica el repositorio INNGENIUS ELECTORAL IA ni sustituye P01 — Auditoría Arquitectónica.

<aside>
🛑

Regla de control: documentar no significa autorizar ejecución. No instalar, crear archivos, conectar servicios ni publicar cambios hasta completar la verificación previa y autorizar cada etapa. P01 continúa siendo la prioridad del proyecto electoral.

</aside>

# 1. Decisión técnica

Conservar los siete aportes, pero no tratarlos como siete instalaciones independientes. Se organizan en seis capas:

1. Entorno local Python.
2. Git y GitHub.
3. Conectores de datos y archivos: Supabase y Dropbox.
4. Documentación: Notion.
5. IA directa: OpenAI API.
6. Orquestación de modelos: OpenCode.

**Principio:** instalar una sola vez por entorno, separar credenciales, limitar permisos y validar cada operación antes de automatizarla.

# 2. Arquitectura objetivo

```
POCO X6 Pro 5G · Android 16
└── Termux
    ├── Python + entorno virtual
    ├── Git + SSH
    ├── Scripts locales
    └── INNGENIUS MOBILE LAB
        ├── Supabase  → datos estructurados
        ├── Dropbox   → archivos y respaldos
        ├── Notion    → documentación aprobada
        ├── OpenAI API → tareas de IA por API
        └── OpenCode  → ejecución de modelos/proveedores
```

OpenCode ya está instalado en Ubuntu Proot-Distro dentro de Termux según el inventario del laboratorio. Por tanto, sus comandos deben ejecutarse en ese entorno, no asumir que el ejecutable está disponible en el Termux anfitrión.

# 3. Estructura de carpetas propuesta

Crear el laboratorio separado del repositorio electoral. No anidar esta estructura dentro de `~/INNGENIUS-ELECTORAL-IA`.

```
~/INNGENIUS-MOBILE-LAB/
├── .env                  # secretos locales; nunca subir
├── .env.example          # nombres de variables, sin valores reales
├── .gitignore
├── requirements.txt
├── README.md
├── scripts/
│   ├── check_env.py
│   ├── supabase_test.py
│   ├── dropbox_upload.py
│   ├── notion_create_page.py
│   └── openai_test.py
├── data/
│   ├── input/
│   └── output/
├── logs/
└── tests/
```

Esta es una estructura propuesta, no una orden para crearla ahora. Los datos reales, CSV y logs deben quedar fuera del control de versiones salvo autorización expresa.

# 4. Etapa 0 — Verificación del entorno existente

Antes de instalar, comprobar qué está disponible:

```bash
pkg update
pkg upgrade
pkg list-installed | grep -E 'python|git|openssh|curl|wget'
python --version
python -m pip --version
git --version
```

No ejecutar una actualización a ciegas si hay procesos activos o cambios pendientes. Revisar primero el resultado y conservar evidencia.

# 5. Etapa 1 — Entorno Python aislado

Una vez autorizada la creación del laboratorio:

```bash
mkdir -p ~/INNGENIUS-MOBILE-LAB
cd ~/INNGENIUS-MOBILE-LAB

pkg install python git openssh curl wget -y

python -m venv .venv
source .venv/bin/activate

python --version
python -m pip --version
python -m pip install --upgrade pip
```

Instalar solo las dependencias que se vayan a probar:

```bash
python -m pip install supabase dropbox notion-client openai python-dotenv
```

Después de validar las versiones y pruebas en Python 3.14.8:

```bash
python -m pip freeze > requirements.txt
```

**Criterio:** `requirements.txt` debe generarse después de una instalación funcional. No copiar versiones sin probar ni instalar paquetes globalmente. La compatibilidad concreta de cada versión con Python 3.14.8 y Android/Termux queda pendiente de prueba.

# 6. Etapa 2 — Secretos y configuración

Crear `.env.example` con nombres, nunca con credenciales:

```
SUPABASE_URL=
SUPABASE_KEY=
DROPBOX_TOKEN=
NOTION_TOKEN=
NOTION_DATABASE_ID=
OPENAI_API_KEY=
OPENAI_MODEL=
```

El archivo local `.env` contendrá los valores reales y debe excluirse de Git.

```
.venv/
__pycache__/
*.py[cod]
.env
.env.*
!.env.example
data/
logs/
.pytest_cache/
```

Permisos locales sugeridos:

```bash
chmod 600 .env
```

Reglas:

- Nunca usar la clave Supabase `service_role` en un cliente móvil o script distribuido. Usar clave publicable/anon con RLS y políticas mínimas.
- No pegar tokens en prompts, capturas, logs ni commits.
- Para Dropbox, preferir OAuth con refresh token y scopes mínimos frente a tokens manuales de larga duración.
- Revocar y rotar cualquier credencial que se haya expuesto.
- No versionar archivos CSV reales, bases locales ni resultados sensibles.

# 7. Etapa 3 — Git y GitHub

Configurar identidad una sola vez, sustituyendo los valores de ejemplo:

```bash
git config --global user.name "NOMBRE_REAL"
git config --global user.email "CORREO_REAL"
```

Generar una llave SSH protegida por frase de contraseña:

```bash
ssh-keygen -t ed25519 -C "CORREO_REAL" -f ~/.ssh/id_ed25519
cat ~/.ssh/id_ed25519.pub
```

Registrar únicamente la llave pública en GitHub → Settings → SSH and GPG keys. La llave privada `~/.ssh/id_ed25519` nunca se comparte.

Probar autenticación:

```bash
ssh -T git@github.com
```

**Regla para el repositorio existente:** el repositorio electoral ya está clonado en `~/INNGENIUS-ELECTORAL-IA`. No volver a clonarlo por este tutorial. Tampoco cambiar su remoto ni publicar cambios como parte de esta propuesta.

Cuando exista autorización para trabajar en un repositorio, revisar primero:

```bash
git status --short
git branch --show-current
git remote -v
```

Antes de un commit, seleccionar archivos concretos y revisar el contenido:

```bash
git add RUTA/DEL/ARCHIVO
git diff --cached --check
git diff --cached
git commit -m "Descripción concreta del cambio"
```

El `git push` solo procede tras revisión y autorización. Evitar `git add .` porque puede incluir secretos, datos y archivos temporales.

# 8. Etapa 4 — Conector Supabase

**Uso:** guardar y consultar datos estructurados. La tabla debe existir y sus políticas RLS deben autorizar la operación.

Archivo sugerido: `scripts/supabase_test.py`.

```python
import os
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

url = os.getenv("SUPABASE_URL")
key = os.getenv("SUPABASE_KEY")

if not url or not key:
    raise RuntimeError("Faltan SUPABASE_URL o SUPABASE_KEY")

client = create_client(url, key)

# Prueba de lectura: confirmar primero que la tabla y columnas existen.
result = (
    client.table("lab_data")
    .select("fecha, experimento, resultado")
    .limit(5)
    .execute()
)

print(result.data)
```

La primera prueba debe ser de lectura. La inserción se habilita solo después de confirmar esquema, RLS y entorno de prueba. No usar datos electorales reales para validar un conector.

Esquema de ejemplo, sujeto a diseño:

| Columna | Tipo sugerido |
| --- | --- |
| id | uuid, clave primaria |
| fecha | date |
| experimento | text |
| resultado | numeric |
| created_at | timestamptz |

No asumir que `lab_data` ya existe.

# 9. Etapa 5 — Conector Dropbox

**Uso:** almacenar CSV, reportes y respaldos. La carpeta remota `/lab` debe existir o crearse mediante una operación autorizada.

Archivo sugerido: `scripts/dropbox_upload.py`.

```python
import os
import dropbox
from dotenv import load_dotenv

load_dotenv()

token = os.getenv("DROPBOX_TOKEN")
if not token:
    raise RuntimeError("Falta DROPBOX_TOKEN")

local_path = "data/output/datos.csv"
remote_path = "/lab/datos.csv"

with open(local_path, "rb") as file:
    content = file.read()

client = dropbox.Dropbox(token)
metadata = client.files_upload(
    content,
    remote_path,
    mode=dropbox.files.WriteMode.overwrite,
    mute=True,
)

print("Subida confirmada:", metadata.path_display)
```

El modo `overwrite` reemplaza el archivo remoto en esa ruta. Para conservar históricos, usar nombres versionados con fecha/hora en lugar de sobrescribir. Para archivos grandes, evaluar las sesiones de carga de Dropbox.

# 10. Etapa 6 — Documentación Notion

**Uso:** registrar resultados ya revisados, decisiones y evidencias. No crear páginas automáticamente por cada ejecución.

Archivo sugerido: `scripts/notion_create_page.py`.

```python
import os
from dotenv import load_dotenv
from notion_client import Client

load_dotenv()

token = os.getenv("NOTION_TOKEN")
database_id = os.getenv("NOTION_DATABASE_ID")

if not token or not database_id:
    raise RuntimeError("Faltan NOTION_TOKEN o NOTION_DATABASE_ID")

notion = Client(auth=token)

page = notion.pages.create(
    parent={"database_id": database_id},
    properties={
        "Nombre": {
            "title": [
                {
                    "text": {
                        "content": "Registro validado del laboratorio"
                    }
                }
            ]
        }
    },
)

print("Página creada:", page["id"])
```

La propiedad `Nombre` es un ejemplo: debe reemplazarse por el nombre exacto de la propiedad de título de la base de datos real. Compartir la base de datos con la integración y conceder solo los permisos necesarios.

# 11. Etapa 7 — OpenAI API directa

**Uso:** integrar capacidades de OpenAI en programas Python. La API se factura por separado de ChatGPT; controlar presupuesto, límites y consumo.

Archivo sugerido: `scripts/openai_test.py`.

```python
import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
model = os.getenv("OPENAI_MODEL")

if not api_key or not model:
    raise RuntimeError("Configura OPENAI_API_KEY y OPENAI_MODEL")

client = OpenAI(api_key=api_key)

response = client.responses.create(
    model=model,
    input="Resume este resultado de prueba en tres puntos."
)

print(response.output_text)
```

No fijar un identificador de modelo hasta verificar que está disponible para el proyecto/API. No enviar datos privados, secretos ni información electoral sensible sin evaluación y autorización.

# 12. Etapa 8 — OpenCode y selección de modelos

OpenCode se ejecuta en el entorno donde está instalado: actualmente Ubuntu Proot-Distro dentro de Termux. Primero consultar el catálogo real:

```bash
opencode --version
opencode models
```

Después elegir el identificador exacto que devuelve el catálogo:

```bash
opencode run --model PROVEEDOR/MODELO_REAL "Analiza el archivo data/input/archivo.csv y presenta tres hallazgos con evidencia."
```

Ejemplos de tareas, no nombres de modelos garantizados:

```bash
opencode run --model PROVEEDOR/MODELO_REAL "Propón una función Python para limpiar el CSV; explica supuestos y casos límite."
opencode run --model PROVEEDOR/MODELO_REAL "Genera pruebas pytest para la función; no modifiques otros archivos."
```

Cada ejecución es independiente salvo que se diseñe explícitamente un flujo para transferir archivos o resultados. Generar pruebas no equivale a ejecutarlas: correr `pytest`, revisar fallos y guardar evidencia. No asumir que los alias `anthropic/claude`, `openai/gpt-5` o `google/gemini-2.5-pro` existen en el catálogo actual.

# 13. Flujo operativo recomendado

1. Preparar o verificar el entorno.
2. Cargar configuración y validar que no falten variables.
3. Procesar datos locales de prueba.
4. Ejecutar pruebas automáticas y revisar resultados.
5. Consultar o escribir en Supabase solo con permisos comprobados.
6. Subir archivos a Dropbox con política explícita de versionado.
7. Solicitar apoyo a un modelo cuando aporte valor; registrar modelo, proveedor y coste cuando esté disponible.
8. Revisar el resultado humano/técnicamente.
9. Documentar en Notion únicamente el resultado aprobado.
10. Versionar en Git solo archivos autorizados y sin secretos.

# 14. Controles de calidad y seguridad

- **Reproducibilidad:** registrar versión de Python, paquetes, proveedor, modelo, fecha, comandos, entradas y resultados.
- **Pruebas:** pytest y revisión manual de los casos límite.
- **Trazabilidad:** conservar logs sin tokens ni datos sensibles.
- **Mínimo privilegio:** permisos específicos en GitHub, Supabase, Dropbox y Notion.
- **Separación:** laboratorio móvil independiente del repositorio electoral.
- **Costos:** diferenciar herramientas gratuitas, cuotas y APIs facturables.
- **No duplicación:** PostgreSQL para datos estructurados; Dropbox para archivos; Notion para conocimiento aprobado; Git para código.
- **Respaldo:** no considerar una subida exitosa hasta verificar metadatos o lectura remota.

# 15. Plan de implementación por fases

| Fase | Actividad | Criterio de salida |
| --- | --- | --- |
| 0 | Inventario del Termux y Ubuntu Proot | Versiones y rutas verificadas |
| 1 | Entorno Python aislado | Importaciones y pruebas básicas correctas |
| 2 | Secretos y permisos | Sin credenciales en código ni Git |
| 3 | Git/SSH | Autenticación probada; sin publicar cambios |
| 4 | Supabase | Lectura de prueba con RLS validada |
| 5 | Dropbox | Subida y verificación remota |
| 6 | Notion | Página de prueba con esquema real |
| 7 | OpenAI API | Modelo disponible y presupuesto controlado |
| 8 | OpenCode | Modelo del catálogo probado y resultado reproducible |
| 9 | Integración | Flujo completo aprobado y documentado |

# 16. Estado y límites actuales

- Los siete bloques originales fueron revisados conceptualmente.
- Los comandos y ejemplos de esta página son una propuesta corregida; todavía no se han ejecutado.
- La compatibilidad de dependencias con Python 3.14.8 en Termux sigue pendiente de prueba.
- No se verificaron tokens, permisos, tablas, bases de datos ni modelos disponibles.
- No se creó ni modificó ningún archivo local.
- No se modificó el repositorio electoral.
- No se autorizó integración con P01 ni con el producto electoral.

# 17. Decisión final

**Conservar como propuesta de arquitectura del INNGENIUS MOBILE LAB.** Implementar por fases, después del inventario y de las autorizaciones correspondientes. El objetivo no es instalar más herramientas: es conseguir un flujo móvil seguro, medible, económico y reproducible.

# 18. Bitácora de implementación real — 7 de noviembre de 2026

Esta sección actualiza el estado real del laboratorio. La arquitectura de las secciones anteriores sigue siendo el diseño objetivo; esta bitácora distingue lo que ya se ejecutó de lo que continúa siendo propuesta.

## 18.1 Objetivo operativo del laboratorio

Convertir el POCO X6 Pro 5G (Android 16, HyperOS 3) en una estación de trabajo móvil para desarrollo, monitoreo, administración de proyectos, automatización y experimentación con IA. Termux funciona como entorno Linux de línea de comandos sobre Android; no convierte Android en una distribución Linux de escritorio ni elimina sus restricciones de seguridad.

Beneficios buscados:

- Desarrollar y probar código Python directamente desde el teléfono.
- Ejecutar herramientas de terminal y automatización sin depender siempre de una computadora.
- Vigilar recursos del dispositivo y procesos mientras se trabaja.
- Separar monitoreo, desarrollo y control de versiones en una consola.
- Mantener el repositorio electoral aislado del laboratorio móvil.
- Generar procedimientos repetibles y evidencia para futuras auditorías.
- Reducir costos usando herramientas libres y locales cuando sea viable; distinguir siempre el coste de APIs o servicios externos.

## 18.2 Equipo y entorno base registrados

| Elemento | Estado / versión registrada |
| --- | --- |
| Dispositivo | Xiaomi POCO X6 Pro 5G |
| Sistema | Android 16 |
| Capa | HyperOS 3.0.10.0.WNLMIXM |
| Arquitectura | aarch64 |
| Termux | F-Droid 0.118.3 |
| Python | 3.14.10, salida registrada en noviembre |
| Git | 2.56.0 |
| Rust / Cargo | Rust 1.99.1, disponible antes de compilar Bottom |
| Kernel | 6.1.138-android14-11-g44bda9e8f6e9-ab13792638 |
| Almacenamiento | En una medición: 465 GB total, 350 GB usados, 115 GB libres (76% usado); dato variable |

Los números de almacenamiento son una fotografía de una medición, no una capacidad garantizada ni un valor permanente. Volver a medir antes de instalar paquetes grandes.

## 18.3 Aplicaciones, complementos y herramientas: inventario y razón de uso

| Aplicación / herramienta | Estado | Por qué se utiliza | Beneficio esperado |
| --- | --- | --- | --- |
| Termux (F-Droid) | Instalado | Terminal y entorno de paquetes para Android | Base del laboratorio |
| Termux:API | Instalado | Puente entre scripts y funciones de Android compatibles | Automatización móvil y acceso controlado a funciones del dispositivo |
| Termux:Widget | Instalado | Ejecutar scripts desde widgets/atajos de pantalla | Lanzar diagnósticos sin escribir todo el comando |
| Termux:Boot | Instalado y probado | Ejecutar scripts configurados al iniciar Android | Inicialización automatizada y tareas de arranque |
| Acode | Instalado | Editor de código Android | Editar scripts y archivos desde el teléfono |
| Python | Instalado | Lenguaje de automatización y análisis | Scripts, pruebas y procesamiento local |
| Git | Instalado | Control de versiones | Historial, diff, ramas y trazabilidad |
| OpenSSH | Disponible en el entorno | Conexiones SSH y autenticación Git remota | Acceso remoto seguro cuando esté configurado |
| Rust / Cargo | Instalado | Compilar herramientas que no están disponibles en el repositorio Termux configurado | Ampliar herramientas sin depender de paquetes precompilados |
| Bottom (btm) 0.15.0 | Compilado e instalado mediante Cargo; ejecuta | Monitor interactivo de CPU, memoria, red y procesos | Diagnóstico de carga y observación de procesos en tiempo real |
| Zellij 0.45.1 | Instalado mediante pkg; probado | Multiplexor de terminal y paneles | Mantener varias consolas en una sesión persistente |
| ncdu 1.23.0 | Instalado mediante pkg; probado | Analizador interactivo de uso de disco | Identificar directorios que consumen almacenamiento |
| Yazi | Ya estaba instalado antes de esta bitácora | Gestor de archivos en terminal | Navegar, inspeccionar y organizar archivos desde Termux |
| Ubuntu Proot-Distro | Entorno presente según inventario anterior | Distribución Linux de usuario dentro de Termux | Probar herramientas que requieren un entorno Linux de usuario; no es una VM ni arranque nativo |
| OpenCode | Instalado dentro de Ubuntu Proot-Distro según inventario anterior | Asistente/agente de programación en terminal | Probar flujos de desarrollo con modelos y proveedores compatibles |
| Google Colab | Disponible como servicio externo | Ejecución Python en nube | Usar recursos de cómputo externos cuando el móvil no sea suficiente |
| Dropbox / Notion | Conectores y servicios de documentación | Archivos, evidencias y conocimiento | Portabilidad y documentación; no son módulos locales de Termux |

**No instalados / no confirmados:** btop no se encontró en el repositorio Termux configurado; Termux:Float no se encontró en F-Droid durante la búsqueda. No instalar equivalentes duplicados sin necesidad.

## 18.4 Comandos realmente utilizados y su propósito

### A. Acceso al almacenamiento Android

```bash
termux-setup-storage
```

Solicita el permiso y crea accesos como `~/storage/shared` hacia el almacenamiento compartido de Android. Beneficio: intercambiar archivos con Acode y otras aplicaciones. No concede acceso irrestricto a todo Android.

### B. Inventario e instalación de paquetes

```bash
pkg search bottom
pkg search btop
pkg search zellij
pkg search ncdu
pkg install zellij ncdu
pkg list-installed
```

Se buscaron monitores y utilidades en los repositorios configurados. Bottom y btop no aparecieron en ese repositorio; Zellij y ncdu sí. Se instalaron únicamente Zellij y ncdu desde pkg. No asumir que todos los mirrors ofrecen el mismo catálogo.

### C. Instalar Bottom mediante Cargo

```bash
cargo install --locked bottom --no-default-features
export PATH="$HOME/.cargo/bin:$PATH"
btm --version
btm
```

Resultado registrado: Bottom 0.15.0 abrió correctamente. Cargo compiló la herramienta desde su paquete Rust porque no estaba disponible en el repositorio Termux consultado.

Se probó `btm --color default` dentro de Zellij y falló con `unexpected argument '--color'`. Por tanto, la configuración válida de esta bitácora ejecuta simplemente `btm`, sin ese argumento.

Para hacer permanente el PATH, se propuso añadir `export PATH="$HOME/.cargo/bin:$PATH"` a `~/.bashrc`. No consta confirmación de que el cambio permanente se haya aplicado. Antes de añadirlo, comprobar si ya existe para evitar duplicados:

```bash
grep -n 'cargo/bin' ~/.bashrc
```

### D. ncdu

```bash
ncdu
```

Se utilizó para inspeccionar el almacenamiento. Salir con `q` no elimina archivos. No ejecutar acciones de borrado desde ncdu sin revisar la ruta y confirmar explícitamente.

### E. Diagnóstico de sistema

```bash
df -h "$HOME"
uname -a
python --version
git --version
rustc --version
cargo --version
```

Propósito: conocer almacenamiento, kernel, versiones de intérpretes y herramientas. Beneficio: detectar incompatibilidades y documentar una línea base reproducible.

### F. Termux:Widget y Termux:Boot

Se creó un acceso dinámico:

```
~/.termux/widget/dynamic_shortcuts/01_diagnostico
```

El atajo muestra el texto `INNGENIUS MOBILE LAB` y sirve como punto de entrada a diagnósticos. La ruta es evidencia del archivo creado; el contenido exacto debe inspeccionarse antes de editarlo.

Se creó un script de arranque:

```
~/.termux/boot/01_inngenius_start
```

El script escribe en:

```
~/inn_genius_boot.log
```

Se realizó reinicio de prueba y se observaron dos entradas de “BOOT SCRIPT EJECUTADO”. Esto confirma que el mecanismo de arranque fue probado. No significa que todos los servicios del laboratorio deban iniciarse automáticamente.

Comandos de inspección usados:

```bash
ls -l ~/inn_genius_boot.log
tail -n 20 ~/inn_genius_boot.log
```

### G. Zellij: sesiones y paneles

Instalación y verificación:

```bash
pkg install zellij ncdu
zellij --version
zellij list-sessions
```

Se creó el archivo de layout:

```
~/.config/zellij/layouts/inngenius.kdl
```

Contenido actualmente registrado:

```
layout {
    pane split_direction="vertical" {
        pane size="50%" command="btm"
        pane size="50%" name="DESARROLLO"
    }
}
```

Se intentó ejecutar Bottom con `--color default`; el argumento fue rechazado y se retiró. El layout de dos paneles quedó con Bottom a la izquierda y una terminal de desarrollo a la derecha.

Comando usado para iniciar explícitamente una sesión nueva con layout:

```bash
zellij --new-session-with-layout ~/.config/zellij/layouts/inngenius.kdl --session inngenius
```

Se detectaron sesiones anteriores y anidadas durante la configuración. La sesión antigua `inngenius` se eliminó con `zellij delete-session --force inngenius` para reconstruirla. No usar `--force` como rutina: termina una sesión activa y sus procesos.

Atajo utilizado para crear un panel adicional en la sesión:

- `Ctrl + P`, soltar, después `N`: crear nuevo panel.
- En el tercer panel se cambió al repositorio electoral y se ejecutó Git.

**Estado real del layout:** el archivo KDL persistente contiene dos paneles (Bottom y Desarrollo). El tercer panel Git fue creado de forma interactiva durante la sesión; todavía no se ha incorporado al archivo KDL como tercer panel persistente. El objetivo es convertirlo en layout de tres paneles tras validar la sintaxis y los atajos.

### H. Git: comandos de solo lectura utilizados en el repositorio electoral

Ruta existente:

```
~/INNGENIUS-ELECTORAL-IA
```

Comandos de inspección:

```bash
git status --short --branch
git diff -- tests/__init__.py
git branch --show-current
git remote -v
```

Se utilizó también una consulta Python de salida exacta para identificar nombres de archivos sin seguimiento:

```bash
python - <<'PY'
import subprocess

data = subprocess.check_output([
    "git", "status", "--porcelain=v1", "-z",
    "--untracked-files=all"
])

for item in data.split(b"\0"):
    if item:
        print(repr(item))
PY
```

Último estado observado en el chat: rama `main` alineada con `origin/main`; `tests/__init__.py` aparece modificado (`M`) y hay elementos sin seguimiento (`??`), algunos con nombres extraños o fragmentados. El origen no está identificado todavía.

**Control de seguridad:** no ejecutar `git add`, `git commit`, `git clean`, `git reset`, `git checkout`, `git restore`, `git pull` ni `git push` para resolver esta incidencia sin autorización y diagnóstico previo. El panel Git es de observación/auditoría por ahora.

## 18.5 Glosario de términos

| Término | Definición práctica |
| --- | --- |
| Termux | Aplicación Android que proporciona terminal y entorno de paquetes Linux para usuario |
| F-Droid | Catálogo/repositorio desde el que se instaló Termux |
| pkg | Gestor de paquetes de Termux, interfaz sobre apt |
| APT | Sistema de gestión de paquetes Debian usado por Termux |
| Repositorio / mirror | Servidor que distribuye paquetes; puede tener catálogo o disponibilidad diferente |
| aarch64 | Arquitectura ARM de 64 bits del dispositivo |
| Shell | Intérprete de comandos que recibe y ejecuta instrucciones |
| PATH | Variable que indica al shell dónde buscar ejecutables |
| Cargo | Gestor de paquetes y herramienta de compilación del ecosistema Rust |
| Rust | Lenguaje de programación usado para compilar Bottom |
| Bottom / btm | Monitor de recursos del sistema en terminal |
| ncdu | Analizador interactivo del uso de almacenamiento |
| Zellij | Multiplexor de terminal para sesiones, pestañas y paneles |
| Multiplexor | Herramienta que permite dividir una terminal en varias áreas de trabajo |
| Pane / panel | Área de terminal independiente dentro de Zellij |
| Layout KDL | Archivo declarativo que define la distribución de paneles de Zellij |
| Sesión Zellij | Entorno de terminal que puede mantenerse y volver a adjuntarse |
| Sesión anidada | Una sesión Zellij abierta dentro de otra sesión Zellij |
| Yazi | Gestor de archivos de terminal |
| Proot-Distro | Herramienta para instalar y ejecutar entornos de distribución Linux en espacio de usuario dentro de Termux |
| Ubuntu Proot | Entorno Ubuntu de usuario, no una máquina virtual completa ni un arranque Linux nativo |
| Termux:API | Complemento que expone funciones Android a scripts y comandos compatibles |
| Termux:Widget | Complemento para lanzar scripts desde widgets/atajos |
| Termux:Boot | Complemento para ejecutar scripts al iniciar Android |
| Git | Sistema distribuido de control de versiones |
| Working tree | Archivos del proyecto tal como están en el directorio de trabajo |
| `M` en Git | Archivo rastreado modificado |
| `??` en Git | Archivo o ruta sin seguimiento por Git |
| `origin/main` | Referencia de la rama main del remoto llamado origin |
| Diff | Comparación textual entre versiones o estados |
| SSH | Protocolo de conexión remota cifrada; también se usa para autenticar Git |
| Proceso | Programa que está ejecutándose y consume recursos |
| CPU | Unidad de procesamiento; Bottom muestra su actividad |
| RAM / memoria | Memoria de trabajo utilizada por procesos |
| Kernel | Núcleo del sistema operativo que administra recursos y procesos |
| Entorno virtual Python | Aislamiento de dependencias Python para un proyecto |
| API | Interfaz que permite que un programa use funciones de otro servicio |
| RLS | Row Level Security; políticas de acceso por fila en PostgreSQL/Supabase |
| Secretos / tokens | Credenciales que deben protegerse y no publicarse en código o logs |
| Bitácora | Registro cronológico de comandos, resultados, decisiones e incidencias |

## 18.6 Beneficio conjunto: por qué esta combinación

| Componente | Aporta | Beneficio para INNGENIUS |
| --- | --- | --- |
| Termux + Python | Automatización local | Ejecutar diagnósticos, procesamiento y scripts desde el teléfono |
| Git | Historial y comparación | Trazabilidad y control de cambios |
| Bottom | Observabilidad local | Detectar procesos o consumo anormal |
| ncdu | Visibilidad del almacenamiento | Evitar llenar el teléfono y localizar datos voluminosos |
| Zellij | Organización multipanel | Operar monitoreo, desarrollo y Git simultáneamente |
| Yazi | Navegación de archivos | Localizar e inspeccionar artefactos sin salir de terminal |
| Termux:API | Puente Android | Automatizaciones que interactúan con funciones permitidas del dispositivo |
| Termux:Widget | Acceso rápido | Reducir pasos para diagnósticos recurrentes |
| Termux:Boot | Arranque automatizable | Preparar tareas al reiniciar, solo cuando sea necesario |
| Ubuntu Proot + OpenCode | Entorno de herramientas y agentes | Probar asistentes de programación sin mezclar sus dependencias con Termux anfitrión |
| Notion + Dropbox | Documentación y archivos | Conservar conocimiento y evidencias fuera del repositorio de código |

La combinación transforma el teléfono de un dispositivo de consulta en una estación móvil de ingeniería y operaciones. No sustituye una computadora para todas las cargas de trabajo: compilaciones grandes, cómputo intensivo o servicios que requieren Linux completo pueden necesitar nube o hardware dedicado.

## 18.7 Próximas actividades documentales y técnicas

- [ ]  Verificar si el PATH de Cargo quedó persistente en `~/.bashrc`.
- [ ]  Registrar el contenido real de los scripts de Widget y Boot, ocultando cualquier dato sensible.
- [ ]  Generar un inventario reproducible de paquetes instalados y versiones.
- [ ]  Completar y validar un layout persistente de Zellij con tres paneles: Bottom, Desarrollo y Git.
- [ ]  Documentar atajos de Zellij probados en teclado Android y métodos de recuperación.
- [ ]  Revisar los nombres y contenidos de archivos sin seguimiento del repositorio electoral, sin modificarlos.
- [ ]  Mantener un registro de cada instalación futura: fecha, comando, versión, motivo, dependencias, resultado, consumo y método de desinstalación.
- [ ]  Distinguir comandos ejecutados, comandos propuestos y comandos que fallaron.
- [ ]  Actualizar esta bitácora después de cada sesión de configuración.

## 18.8 Regla permanente de documentación

Toda instalación o cambio del INNGENIUS MOBILE LAB debe registrar: **qué se instaló, versión, comando exacto, motivo, beneficio esperado, dependencias, resultado de verificación, coste/consumo, riesgos y cómo revertirlo**.

No instalar herramientas por acumulación. Cada componente debe resolver una necesidad identificada, evitar duplicaciones y aportar un beneficio medible.

**Separación obligatoria:** INNGENIUS MOBILE LAB es un laboratorio transversal. Su experimentación no autoriza cambios en INNGENIUS ELECTORAL IA. P01 mantiene su propio control de cambios y autorización.

# 19. Actualización de bitácora — 7 de noviembre de 2026

Esta actualización incorpora el cierre documental del Experimento 03 y consolida el estado operativo más reciente conocido. No sustituye la arquitectura objetivo de las secciones anteriores: distingue evidencias ejecutadas, resultados publicados y trabajo pendiente.

## 19.1 Estado ejecutivo del laboratorio

- **Dispositivo de referencia corregido:** Xiaomi POCO X6 Pro 5G. No usar la referencia anterior POCO F6.
- **Sistema registrado:** Android 16, HyperOS 3.0.10.0.WNLMIXM, arquitectura aarch64.
- **Termux:** F-Droid 0.118.3.
- **Repositorio de laboratorio:** [Codeberg — inngenius/termux-lab](https://codeberg.org/inngenius/termux-lab).
- **Ruta local:** `~/termux-lab`.
- **Rama:** `main`, sincronizada con `origin/main` después de la publicación del 7-nov-2026.
- **Último commit confirmado:** `8809903` — `Docs: documentar auditorias OpenOSINT de instituciones`.
- **Resultado:** seis archivos publicados; 386 inserciones y 30 eliminaciones.
- **Licencia del repositorio:** MIT, según el registro previo del proyecto.

El laboratorio es un espacio de experimentación móvil y documentación reproducible. No es el repositorio del producto electoral ni autoriza cambios en él.

## 19.2 Experimentos del repositorio

| Experimento | Tema | Estado documental / operativo |
| --- | --- | --- |
| 01 | Información y diagnóstico del sistema | Completado según el registro del laboratorio; conservar comandos y evidencia en su expediente. |
| 02 | Respaldo y Termux:Widget | Completado según el registro del laboratorio; documenta automatización de respaldo y acceso rápido mediante Widget. |
| 03 | OpenOSINT y reconocimiento público | Pruebas concluidas y documentación publicada en Codeberg el 7-nov-2026. |

### Experimento 01 — Información del sistema

Objetivo: obtener una línea base del dispositivo y del entorno Termux, identificando versiones, arquitectura, kernel y almacenamiento. Beneficio: poder comparar cambios y diagnosticar incompatibilidades. Los datos de sistema deben tratarse como una captura fechada, no como valores permanentes.

### Experimento 02 — Respaldo y Widget

Objetivo: probar procedimientos de respaldo y acceso rápido a scripts mediante Termux:Widget. Beneficio: reducir pasos manuales y mejorar la repetibilidad de tareas. No asumir que un respaldo es válido sin verificar su contenido y posibilidad de restauración.

### Experimento 03 — OpenOSINT

**Herramienta:** OpenOSINT 2.38.0.
**Entorno Python registrado:** Python 3.14.10.
**Dependencias de Termux utilizadas:** `python-cryptography`, `proot` y `dnsutils`.
**Instalación Python registrada:** `pip install openosint`. No se recomienda actualizar pip manualmente en este entorno.

Propósito: aprender reconocimiento de información pública de dominios, DNS, IP y datos de registro, con controles de alcance y sin intentar acceder a sistemas o cuentas.

Estructura registrada en `experiments/prueba-03-openosint/`:

- `README.md`: guía del experimento y resumen de resultados.
- `instalar-openosint.sh`: instalación documentada.
- `probar-openosint.sh`: prueba automatizada de referencia.
- `lab-espia.sh`: menú interactivo.
- `lista-dns.txt`: catálogo de resolutores DNS.
- `resultados-openosint-example.txt`: evidencia de ejemplo con `example.com`.
- `informes/`: expedientes institucionales, comparativa y glosario.

Solución de compatibilidad DNS en Termux: OpenOSINT espera `/etc/resolv.conf`, ruta que no puede modificarse directamente en Android. Se utilizó un enlace de ruta con proot:

```bash
proot -b $PREFIX/etc/resolv.conf:/etc/resolv.conf openosint dns example.com
```

Lanzador interactivo documentado:

```bash
cd ~/termux-lab
bash experiments/prueba-03-openosint/lab-espia.sh
```

El menú permite seleccionar consultas de Exposure, DNS, RDAP e IP. La ejecución automatizada de referencia guardó resultados en `resultados-openosint-example.txt`; el menú interactivo no guarda automáticamente cada consulta. Se registró una ejecución final de referencia con 4/4 comandos completados correctamente. La presencia de `|| true` en el script significa que un código de salida exitoso no garantiza por sí solo que cada consulta haya concluido: se debe revisar la salida de cada prueba.

## 19.3 Auditorías de tres dominios institucionales

El 7 de noviembre de 2026 se documentaron tres dominios públicos mediante cuatro consultas por dominio: Exposure, DNS, IP Intelligence y RDAP. La secuencia de captura fue mantenida para las tres instituciones.

| Institución | Dominio | Exposure Grade | Score |
| --- | --- | --- | --- |
| UNACH | `unach.mx` | C | 68/100 |
| INE | `ine.mx` | F | 48/100 |
| IEPC Chiapas | `iepc-chiapas.org.mx` | C | 78/100 |

### Síntesis de resultados

- **UNACH:** Exposure señaló ausencia de DMARC y SPF con SoftFail (`~all`). DNS confirmó los registros SPF observados y no encontró política DMARC. La IP consultada fue `35.209.142.91`, asociada por la fuente de inteligencia a infraestructura de Google. RDAP no pudo completarse para el TLD `.mx`.
- **INE:** Exposure reportó certificados TLS para `ine.mx` y `www.ine.mx` con vencimiento el 14-nov-2026 (dato de la captura del 7-nov-2026), y no detectó DMARC en su módulo de correo. La consulta DNS sí encontró `p=reject`: debe conservarse como discrepancia entre módulos, no como ausencia de DMARC. Se consultó una de cuatro direcciones A: `3.160.150.40`, asociada a CloudFront/Amazon. RDAP no pudo completarse para `.mx`.
- **IEPC Chiapas:** Exposure y DNS coincidieron en DMARC `p=none`; SPF terminó en SoftFail (`~all`). La IP consultada fue `143.255.57.194`, asociada por la fuente de inteligencia a HostDime. RDAP no pudo completarse para `.mx`.

### Hallazgos comunes y límites

- Los tres registros SPF observados terminan en `~all` (SoftFail).
- Las consultas RDAP no encontraron servidor para `.mx` en el bootstrap IANA utilizado por OpenOSINT. Esto no demuestra que los dominios carezcan de registro.
- No se realizó enumeración DKIM porque implicaba sondeo de selectores y no formaba parte del alcance pasivo autorizado.
- Exposure ejecutó comprobaciones TLS y HTTP que contactan los sitios de destino. Por ello, no debe describirse el conjunto completo como estrictamente pasivo.
- La geolocalización de IP es aproximada; no demuestra ubicación física exacta, propiedad exclusiva ni ubicación de oficinas.
- Los resultados son capturas puntuales del 7-nov-2026. Grades, scores y hallazgos son resultados de OpenOSINT, no certificaciones ni auditorías independientes.
- No se realizaron explotación, intrusión, acceso a cuentas, pruebas de contraseñas, escaneo de puertos ni enumeración activa.

## 19.4 Documentos publicados en Codeberg

El commit `8809903` actualizó seis archivos:

1. `experiments/prueba-03-openosint/README.md`
2. `experiments/prueba-03-openosint/informes/unach.md`
3. `experiments/prueba-03-openosint/informes/ine.md`
4. `experiments/prueba-03-openosint/informes/iepc-chiapas.md`
5. `experiments/prueba-03-openosint/informes/comparativa-instituciones.md`
6. `experiments/prueba-03-openosint/informes/glosario-openosint.md`

Validaciones efectuadas antes de publicar:

- Los cinco informes existían y no estaban vacíos.
- Los cinco enlaces estaban incluidos en el README.
- Se verificó la estructura de encabezados y delimitadores de bloques de código.
- `git diff --check` y `git diff --cached --check` quedaron sin errores después de retirar espacios finales de los cinco informes.
- Se prepararon exactamente seis archivos; no se utilizó `git add .`.
- El commit y el push a `origin/main` finalizaron correctamente.
- La comprobación final mostró `main` y `origin/main` en `8809903`.

**Artefactos locales no publicados:** `experiments/prueba-03-openosint/README.md.bak` y un archivo sin seguimiento cuyo nombre observado fue `= [`. Se dejaron intactos, fuera del commit y sin intentar eliminarlos. El origen del segundo archivo queda pendiente de diagnóstico.

Enlace del repositorio: [https://codeberg.org/inngenius/termux-lab](https://codeberg.org/inngenius/termux-lab).

## 19.5 Criterios de documentación y seguridad reafirmados

Para cada experimento futuro registrar:

1. Objetivo y alcance.
2. Dispositivo, versión de Android, Termux, Python y arquitectura.
3. Aplicaciones, paquetes y complementos utilizados.
4. Comando exacto y directorio de ejecución.
5. Motivo de instalación y beneficio esperado.
6. Resultado real, evidencia y errores.
7. Solución aplicada y limitaciones.
8. Riesgos, permisos, consumo y forma de revertir.
9. Estado: propuesto, instalado, probado, validado o publicado.

Reglas:

- No publicar secretos, tokens, credenciales, valores de verificación ni datos privados.
- No usar `git add .`; preparar rutas explícitas y revisar el diff.
- No eliminar respaldos ni archivos sin seguimiento sin identificar primero su origen y obtener autorización.
- En OpenOSINT, mantener el enfoque de reconocimiento de información pública y pruebas autorizadas. Las comprobaciones que contacten el objetivo deben identificarse como tales.
- Mantener separados el Mobile Lab, INNGENIUS ELECTORAL IA y el futuro INNGENIUS Security Lab.

## 19.6 Auditoría de pendientes — 7 de noviembre de 2026

La revisión cruzó la bitácora, las fichas de acciones del proyecto y la evidencia conversacional disponible. No se tuvo acceso de control remoto al almacenamiento del POCO ni a la sesión activa de Termux; por ello, los elementos que requieren ejecutar comandos en el teléfono quedan como verificación local pendiente.

### Estado confirmado

- [x]  Experimento 01 — diagnóstico e información del sistema: registrado como completado.
- [x]  Experimento 02 — respaldo y Termux:Widget: registrado como completado; evidencia previa de respaldo de aproximadamente 28 KB y acceso mediante Widget.
- [x]  Experimento 03 — OpenOSINT: pruebas de referencia y auditorías institucionales documentadas y publicadas en Codeberg, commit `8809903`.
- [x]  Termux:Boot — mecanismo probado tras reinicio; el log contiene dos entradas `BOOT SCRIPT EJECUTADO`. Falta revisar el contenido del script, no volver a probar el arranque sin necesidad.
- [x]  Termux:Widget — atajo dinámico creado y acceso validado; falta inspeccionar/documentar su contenido exacto si se modifica.
- [x]  ACT-13 — actualización del expediente: estado `Concluida`; el índice maestro se corrigió para reflejarlo.

### Pendientes reales del Mobile Lab

- [ ]  Termux:API — instalada, pero solo hay pruebas parciales registradas. Falta inventariar exactamente qué comandos/API se probaron y cuáles no.
- [ ]  PATH de Cargo — comprobar si `~/.cargo/bin` quedó añadido de forma persistente a `~/.bashrc`; no modificar hasta inspeccionar.
- [ ]  Zellij — el layout persistente registrado tiene dos paneles; el tercer panel Git se creó interactivamente, no quedó guardado en el archivo KDL. Falta validar el layout persistente de tres paneles y los atajos Android.
- [ ]  Inventario reproducible de paquetes y versiones — falta generar una captura fechada del estado actual.
- [ ]  Scripts de Widget y Boot — falta inspeccionar su contenido real y documentar el propósito/comandos exactos; no implica que sus pruebas funcionales estén pendientes.
- [ ]  Archivo local `= [` — origen desconocido; investigar sin abrirlo como comando ni borrarlo.
- [ ]  `experiments/prueba-03-openosint/README.md.bak` — conservar como respaldo local; no es una tarea de borrado y no se publicó.

### Acciones del proyecto en la base de Notion

- **ACT-11 — USB Kali Linux 2026.3:** `Bloqueada`. Persiste `LIBUSB_ERROR_BUSY` y fallo de EtchDroid al abrir el origen; no existe medio booteable verificado. Mantener separado de los experimentos 01–03.
- **ACT-13 — Actualizar expediente:** `Concluida`; evidencia registrada y línea del índice corregida.
- **ACT-16 — HyperOS 4:** sigue `Pendiente`. Xiaomi Global incluye POCO X6 Pro en la ola prevista para diciembre de 2026; al 7-nov no corresponde marcarlo como instalado/disponible. Verificar OTA cuando llegue el periodo anunciado. Fuente oficial: [https://www.mi.com/global/hyperos](https://www.mi.com/global/hyperos).

### Siguiente etapa

- [ ]  Completar las verificaciones locales de Termux:API, PATH, Zellij, inventario de paquetes y contenido de scripts.
- [ ]  Investigar el archivo `= [` sin modificarlo.
- [ ]  Mantener el respaldo `.bak` hasta decisión expresa.
- [ ]  Retomar INNGENIUS Security Lab únicamente después de cerrar y documentar los pendientes del laboratorio actual.

**Separación de alcance:** las acciones de INNGENIUS MODEL LAB, INNGENIUS ELECTORAL IA, Executive, investigación IA y boletín IEPC no se han mezclado ni cerrado desde esta auditoría del Mobile Lab.

# 20. Auditoría de pendientes — 7 de noviembre de 2026

Esta revisión cruza la bitácora, las fichas de acciones del proyecto y la evidencia conversacional disponible. No hubo acceso remoto al almacenamiento del POCO ni a la sesión activa de Termux; los elementos que requieren comandos en el teléfono quedan como verificación local pendiente.

## 20.1 Completado con evidencia registrada

- [x]  Experimento 01 — diagnóstico e información del sistema: registrado como completado.
- [x]  Experimento 02 — respaldo y Termux:Widget: registrado como completado; evidencia previa de respaldo de aproximadamente 28 KB y acceso mediante Widget.
- [x]  Experimento 03 — OpenOSINT: pruebas de referencia y auditorías institucionales documentadas y publicadas en Codeberg, commit `8809903`.
- [x]  Termux:Boot — mecanismo probado tras reinicio; el log contiene dos entradas `BOOT SCRIPT EJECUTADO`. Falta revisar el contenido del script, no repetir la prueba de arranque sin necesidad.
- [x]  Termux:Widget — atajo dinámico creado y acceso validado; falta inspeccionar/documentar el contenido exacto si se modifica.
- [x]  ACT-13 — actualización del expediente: ficha en estado `Concluida`.

## 20.2 Pendientes técnicos del Mobile Lab

- [ ]  Termux:API — instalada, pero solo hay pruebas parciales registradas. Falta inventariar exactamente qué comandos/API se probaron y cuáles no.
- [ ]  PATH de Cargo — comprobar si `~/.cargo/bin` quedó añadido de forma persistente a `~/.bashrc`; no modificar hasta inspeccionar.
- [ ]  Zellij — el layout persistente registrado tiene dos paneles; el tercer panel Git se creó interactivamente, no quedó guardado en el archivo KDL. Falta validar el layout persistente de tres paneles y los atajos Android.
- [ ]  Inventario reproducible de paquetes y versiones — falta generar una captura fechada del estado actual.
- [ ]  Scripts de Widget y Boot — falta inspeccionar su contenido real y documentar los comandos exactos; esto no significa que sus pruebas funcionales estén pendientes.
- [ ]  Archivo local `= [` — origen desconocido; investigar sin ejecutarlo ni borrarlo.
- [ ]  `experiments/prueba-03-openosint/README.md.bak` — conservar como respaldo local; no es una tarea de borrado y no se publicó.

## 20.3 Acciones registradas para INNGENIUS MOBILE LAB

- **ACT-11 — USB Kali Linux 2026.3:** `Bloqueada`. Persiste `LIBUSB_ERROR_BUSY` y fallo de EtchDroid al abrir el origen; no existe medio booteable verificado. Mantener separado de los experimentos 01–03.
- **ACT-13 — Actualizar expediente:** `Concluida`; la ficha contiene evidencia del cierre.
- **ACT-16 — HyperOS 4:** sigue `Pendiente`. Xiaomi Global incluye POCO X6 Pro en la tercera ola, prevista para diciembre de 2026. Al 7-nov no corresponde marcarlo como instalado o disponible. Verificar OTA durante el periodo anunciado. Fuente oficial: [https://www.mi.com/global/hyperos](https://www.mi.com/global/hyperos).

## 20.4 Próximos pasos

- [ ]  Completar las verificaciones locales de Termux:API, PATH, Zellij, inventario de paquetes y contenido de scripts.
- [ ]  Investigar el archivo `= [` sin modificarlo.
- [ ]  Mantener el respaldo `.bak` hasta decisión expresa.
- [ ]  Retomar INNGENIUS Security Lab únicamente después de cerrar y documentar los pendientes del laboratorio actual.

**Separación de alcance:** las acciones de INNGENIUS MODEL LAB, INNGENIUS ELECTORAL IA, Executive, investigación IA y boletín IEPC no se han mezclado ni cerrado desde esta auditoría del Mobile Lab. Esta sección 20 sustituye la lista provisional de pendientes de la sección 19.6 cuando exista discrepancia.