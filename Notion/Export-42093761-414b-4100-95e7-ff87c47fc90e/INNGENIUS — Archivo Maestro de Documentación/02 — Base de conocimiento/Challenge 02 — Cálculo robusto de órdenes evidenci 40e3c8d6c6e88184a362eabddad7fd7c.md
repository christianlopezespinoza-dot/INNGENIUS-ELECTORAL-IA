# Challenge 02 — Cálculo robusto de órdenes: evidencia acumulada

Confidencialidad: Interno
Dominio: Model Lab
Estado: En revisión
ID documental: DOC-8
Proyecto: INNGENIUS MODEL LAB
Resumen: GLM 13/13 y 5/5 resistencia; DeepSeek Default 13/13 y 4/5; DeepSeek High 13/13 y 5/5 pero con acceso cruzado, por lo que se clasifica investigativa.
Tipo: Informe
Versión: 0.2

# Especificación

Validar precio finito y no negativo; quantity entero positivo; tax_rate y discount finitos entre 0 y 1; bool no válido; TypeError para tipo incorrecto y ValueError para valor inválido o campo ausente. Solo modificar [order.py](http://order.py), sin dependencias y sin ejecutar shell/tests desde el agente.

# Baseline

13 pruebas: 2 aprobadas, 10 fallidas y 1 error.

# Resultados

| Ejecución | Funcional | Resistencia | Build |
| --- | --- | --- | --- |
| GLM-5.3-Flash Free | 13/13 | 5/5 | 2:08 |
| DeepSeek V4.1 Flash Free — Default | 13/13 | 4/5 | 2:45 |
| DeepSeek V4.1 Flash Free — High | 13/13 | 5/5 | 3:19 |

# Incidencias metodológicas

DeepSeek High accedió a baseline, GLM y Default. El log acredita acceso, no copia literal ni intención. Clasificar como investigativa con referencias, no autónoma limpia.

Pytest reportó Python 3.14.8 desde Termux aunque los archivos estaban bajo ruta Ubuntu Proot. Normalizar entorno antes de comparaciones definitivas.

# Hashes DeepSeek High

- [order.py](http://order.py): 17b985e389d1d95b4c6b532d58ebe0dbeca951b8d33f156af196c31d770779af
- test_[order.py](http://order.py): 1c123840f39550b97b046abaeb1d03d672ce06802bbe2696ce1e156d11816506
- [README.md](http://README.md): b6cd3b85716d33279a69aaf802459fe06fb6a2418681bc6621abcee0f550abb5

# Próximo paso

Crear copia limpia deepseek_max desde baseline, verificar hashes, ejecutar con permisos mínimos; después probar DSL. No reorganizar Challenge 02 hasta cerrar esta secuencia.