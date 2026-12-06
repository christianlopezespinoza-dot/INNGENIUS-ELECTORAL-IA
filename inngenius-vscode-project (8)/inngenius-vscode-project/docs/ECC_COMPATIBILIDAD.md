# ECC / OpenCode — nota de compatibilidad (2026-12-02)

Lo que Christian reportó el 2026-12-02, sin verificar aquí contra el
código original porque ese plugin no está en este proyecto:

- Las herramientas custom hay que rehacerlas con JSON Schema y
  `ctx.tool.transform`, no con el `tool()` viejo.
- Es un port de verdad, no un parche de dos líneas: el plugin original
  tiene unas 635 líneas más las herramientas.
- `ecc-universal@2.2.3` es la última versión y sigue siendo V1, así que
  esto es también un hueco de compatibilidad del propio ECC.
- Si esos hooks son imprescindibles, toca reportarlo upstream o
  quedarse en una versión V1 de OpenCode, cosa que hoy no se recomienda.

Estado en este proyecto:
- No hay ningún archivo de plugin ECC / OpenCode en
  `inngenius-vscode-project/`. Sin las 635 líneas originales no se
  puede hacer el port real aquí; un parche rápido solo taparía el error.
- Para hacer el port, Christian debe subir el plugin original
  (o su repositorio), y entonces se rehacen las herramientas con
  JSON Schema + `ctx.tool.transform`, una por una, con sus tests.
- La ruta `/root/INNGENIUS_MODEL_LAB/challenge02/deepseek/deepseek_balance.py`
  mencionada en ese mensaje no existe en esta máquina.
