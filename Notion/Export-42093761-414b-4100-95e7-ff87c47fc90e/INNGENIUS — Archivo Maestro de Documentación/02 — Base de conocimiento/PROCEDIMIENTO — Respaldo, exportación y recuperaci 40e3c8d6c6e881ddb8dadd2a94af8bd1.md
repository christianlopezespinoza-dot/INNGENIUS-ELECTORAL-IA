# PROCEDIMIENTO — Respaldo, exportación y recuperación del Archivo Maestro Notion

Confidencialidad: Interno
Dominio: Transversal
Estado: En revisión
ID documental: DOC-10
Proyecto: INNGENIUS
Resumen: Procedimiento operativo para exportar, verificar y recuperar la documentación INNGENIUS. Incluye límites de exportación de Notion y prueba de restauración pendiente.
Tipo: Procedimiento
Versión: 1.0

# 1. Objetivo

Establecer una rutina verificable para conservar fuera de Notion el conocimiento, las decisiones, los registros y los archivos de INNGENIUS, y definir cómo comprobar que una pérdida o indisponibilidad no impida reconstruir el archivo.

# 2. Estado actual

- La estructura Notion 1.0 contiene ocho bases maestras, dos centros de proyecto, gobierno/metodología, ecosistema de agentes y expediente Code Checker V2.
- No existe todavía una exportación completa ejecutada ni una copia externa verificada.
- No se ha realizado un ejercicio de recuperación.
- Este documento define el procedimiento; no certifica que el respaldo ya exista.

# 3. Exportación completa del espacio de trabajo

La exportación completa se realiza desde Notion web o escritorio:

1. Abrir **Settings → General**.
2. Buscar **Export all workspace content**.
3. Elegir Markdown & CSV o HTML y activar la inclusión de archivos cuando la opción esté disponible.
4. Iniciar la exportación.
5. Descargar el ZIP desde el enlace que Notion entrega por correo o bandeja de entrada.
6. Guardar el ZIP original sin modificarlo y registrar fecha, tamaño y hash SHA-256.

El enlace de descarga puede caducar a los siete días. La exportación completa no está disponible desde la aplicación móvil. Notion indica que un espacio exportado no se puede recrear instantáneamente reimportando el ZIP; la exportación es un respaldo portable, no una restauración automática. [[1]](https://www.notion.com/help/back-up-your-data)

# 4. Alternativa desde móvil

Para respaldar el Archivo Maestro o un centro de proyecto individual:

1. Abrir la página de nivel superior.
2. Abrir el menú **••• → Export**.
3. Seleccionar **Markdown & CSV**.
4. Activar **Include subpages**.
5. Exportar y guardar el ZIP en una ubicación externa.

Esta opción respalda la página seleccionada y sus subpáginas; no debe confundirse con la exportación de todo el espacio de trabajo. [[2]](https://www.notion.com/help/export-your-content)

# 5. Verificación del respaldo

Después de descargar el archivo:

- Confirmar que el ZIP abre sin errores.
- Comprobar que existe el índice/sitemap cuando la exportación lo incluya.
- Comprobar que están presentes los archivos Markdown de las páginas principales.
- Comprobar los CSV de las ocho bases maestras y revisar que contienen filas.
- Revisar que los archivos adjuntos y medios esperados están presentes.
- Comparar el número de registros exportados con las vistas de Notion.
- Calcular SHA-256 del ZIP y guardar el valor en la bitácora.
- Registrar omisiones, archivos inaccesibles o exportaciones parciales.

No declarar respaldo válido hasta completar esta verificación.

# 6. Recuperación y prueba

1. Crear un espacio de prueba separado; nunca ensayar sobre el archivo maestro de producción.
2. Seleccionar una muestra representativa: una página hub, un documento, una decisión, una acción, una ejecución y una fuente.
3. Reconstruir la muestra usando los archivos Markdown/CSV y los adjuntos exportados.
4. Comparar títulos, contenido, propiedades, relaciones, enlaces y adjuntos.
5. Documentar qué elementos se recuperaron y cuáles requieren reconstrucción manual.
6. No asumir que las relaciones entre bases, vistas, permisos, automatizaciones o integraciones se restauran desde el ZIP.
7. Registrar el resultado y corregir el procedimiento antes de considerarlo validado.

# 7. Política operativa propuesta

- Ejecutar una exportación completa semanal y después de hitos documentales relevantes.
- Mantener al menos dos copias externas en ubicaciones distintas; cifrar cualquier copia que contenga información interna o restringida.
- Conservar un ZIP original inmutable y una copia de trabajo.
- No almacenar tokens, contraseñas, claves API ni credenciales en Notion ni en el respaldo.
- Registrar cada respaldo en la bitácora: fecha, responsable, alcance, formato, ubicación, tamaño, SHA-256, resultado de verificación y observaciones.

La frecuencia semanal es una propuesta operativa pendiente de adopción formal.

# 8. Criterios de aceptación

- [ ]  Exportación completa descargada.
- [ ]  ZIP íntegro y SHA-256 registrado.
- [ ]  Ocho bases maestras presentes en CSV.
- [ ]  Páginas hub y subpáginas presentes.
- [ ]  Adjuntos críticos identificados y disponibles.
- [ ]  Prueba de recuperación realizada en espacio separado.
- [ ]  Diferencias y omisiones documentadas.
- [ ]  Procedimiento corregido y aprobado.

# 9. Fuentes oficiales

- [Back up your data](https://www.notion.com/help/back-up-your-data)
- [Export your content](https://www.notion.com/help/export-your-content)