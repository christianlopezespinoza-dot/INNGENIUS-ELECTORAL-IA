# Challenge 01 — Cálculo de factura: resultado cerrado

Confidencialidad: Interno
Dominio: Model Lab
Estado: Vigente
ID documental: DOC-7
Proyecto: INNGENIUS MODEL LAB
Resumen: GLM y DeepSeek corrigieron el cálculo de subtotal para considerar cantidad; ambos alcanzaron 3/3 pruebas con diff limitado al archivo permitido. Empate técnico.
Tipo: Informe
Versión: 1.0

# Especificación resumida

Corregir el cálculo de factura para multiplicar precio por cantidad, modificando únicamente [invoice.py](http://invoice.py). No cambiar tests, README ni dependencias.

# Baseline

2 pruebas aprobadas y 1 fallida.

# Resultados

GLM y DeepSeek implementaron la corrección funcional equivalente. Ambos obtuvieron 3/3 pruebas y respetaron el límite de archivo.

# Observación

GLM presentó un error aritmético en su explicación (17.50 en vez de 17.40), aunque el código fue correcto.

# Conclusión

Empate técnico en este desafío. No permite declarar un ganador general. Challenge 01 cerrado.