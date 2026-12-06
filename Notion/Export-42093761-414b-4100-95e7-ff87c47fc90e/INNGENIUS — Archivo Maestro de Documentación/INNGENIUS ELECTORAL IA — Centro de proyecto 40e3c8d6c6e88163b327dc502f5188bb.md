# INNGENIUS ELECTORAL IA — Centro de proyecto

# Propósito y alcance

Plataforma de gestión administrativa y análisis electoral orientada a Chiapas, con sección electoral como unidad territorial fundamental. El producto contempla gestión de estructura electoral, organización de responsables, representantes generales y ante casillas, propietarios y suplentes, cobertura, pendientes y preparación/exportación de datos para procedimientos oficiales de acreditación ante el INE.

# Gobierno vigente

- **P01 — Auditoría Arquitectónica:** P0 crítica, en curso y único frente principal activo.
- **P02 — Ingeniería Python:** concluido; conservar evidencia.
- **P03 — Geografía e Inteligencia Electoral (GIS):** diseñada, pendiente de activación.
- **P04 — Inteligencia Electoral:** pendiente de activación.
- **ST09 — Jurídico-Electoral y Cumplimiento Normativo:** diseñado, pendiente de activación.

No activar unidades ni alterar prioridades o repositorios sin autorización explícita.

# Principios no negociables

- Continuidad operativa, integridad de datos y recuperación ante fallos.
- Seguridad y confidencialidad desde el diseño.
- Trazabilidad de datos, cambios, fuentes y decisiones.
- Sección electoral como unidad fundamental.
- Riesgos identificados, medidos, mitigados y probados.
- El Día D electoral es un escenario crítico.

# Frentes y unidades

## P01 — Auditoría Arquitectónica

Frente activo. Asegurar arquitectura, calidad, seguridad, resiliencia, mantenibilidad, disponibilidad, observabilidad y recuperación. Documentar hallazgos y decisiones sin saltarse dependencias.

## P02 — Ingeniería Python

Unidad concluida. Conservar los resultados como evidencia y referencia; no reabrir sin motivo y autorización.

## P03 — Geografía e Inteligencia Electoral (GIS)

Unidad diseñada y pendiente de activación. Alcance: cartografía y geografía electoral oficial, arquitectura y calidad de datos geoespaciales, trazabilidad, vigencias e historia territorial.

## P04 — Inteligencia Electoral

Pendiente de activación. No asumir alcance operativo adicional hasta que se autorice y especifique.

## ST09 — Unidad Jurídico-Electoral y Cumplimiento Normativo

Unidad transversal diseñada y pendiente de activación. Debe trabajar con fuentes oficiales, vigentes y trazables; distinguir normas vinculantes de materiales no vinculantes; documentar análisis y riesgos preliminares; proteger información confidencial.

# Requisitos funcionales capturados

- Gestión administrativa de campañas.
- Gestión de estructura electoral y responsables.
- Registro y asignación de representantes generales y ante casillas.
- Administración de propietarios y suplentes.
- Consulta de cobertura, vacantes y pendientes.
- Preparación y exportación de datos para procedimientos oficiales de acreditación ante el INE.

Estos elementos describen objetivos de producto; su inclusión no autoriza automáticamente implementación ni modifica el frente P01.

# Entorno técnico de referencia

Xiaomi POCO X6 Pro 5G, Android 16, HyperOS 3.0.10.0.WNLMIXM, Termux con Ubuntu Proot-Distro, OpenCode 1.19.5. El usuario ejecuta comandos localmente y comparte resultados para revisión.

# Riesgos y controles

- No usar datos electorales personales o sensibles en modelos externos sin autorización y controles adecuados.
- No confundir datos de prueba con datos oficiales.
- Validar vigencia y procedencia de cartografía y normativa.
- No afirmar cumplimiento legal sin revisión competente.
- Mantener respaldos, recuperación y auditoría de cambios.

# Navegación

Consulta las bases de conocimiento, decisiones, acciones, evidencias y riesgos desde el Archivo Maestro de INNGENIUS.

# Registros relacionados

- [Portafolio de proyectos](01%20%E2%80%94%20Portafolio%20de%20proyectos%2071af58777ff74da3b03b7a628da1cb95.md)
- [Base de conocimiento](02%20%E2%80%94%20Base%20de%20conocimiento%204d9ff2eea0614407aafb8dcfbdeadbd1.md)
- [Registro de decisiones](03%20%E2%80%94%20Registro%20de%20decisiones%202b83b3cd62a640e991d19c36ddf19ac3.md)
- [Acciones y pendientes](05%20%E2%80%94%20Acciones%20y%20pendientes%2035f1c1d9a6ed4c178a2efd1e8eacc0d7.md)
- [Fuentes y evidencias](06%20%E2%80%94%20Fuentes%20y%20evidencias%20507447b295d14e37ae481a8a67ed3cfd.md)
- [Riesgos e incidencias](07%20%E2%80%94%20Riesgos%20e%20incidencias%20e54b4b38d3584be891dad0b295474213.md)

## Expedientes técnicos relacionados

- [CODE CHECKER V2 — Recuperación aislada y auditoría](INNGENIUS%20CODE%20CHECKER%20V2%20%E2%80%94%20Expediente%20t%C3%A9cnico%20y%20a%2040e3c8d6c6e8815e8494f10b3d8323b7.md)
- [Base de conocimiento — documentos P01, P02, P03, P04 y ST09](02%20%E2%80%94%20Base%20de%20conocimiento%204d9ff2eea0614407aafb8dcfbdeadbd1.md)
- [Riesgos e incidencias](07%20%E2%80%94%20Riesgos%20e%20incidencias%20e54b4b38d3584be891dad0b295474213.md)

[INVENTARIO DOCUMENTAL — Biblioteca original INNGENIUS ELECTORAL IA](INNGENIUS%20ELECTORAL%20IA%20%E2%80%94%20Centro%20de%20proyecto/INVENTARIO%20DOCUMENTAL%20%E2%80%94%20Biblioteca%20original%20INNGEN%2040e3c8d6c6e88168a2a2c61e85b7806d.md)

# Continuidad operativa multiagente

- Estándar propuesto (v0.1, En revisión): [PCOM — Protocolo de Continuidad Operativa Multiagente y Estándar INNGENIUS 10/10](https://app.notion.com/p/40e3c8d6c6e881749f05dce9cbe75608).
- Revisión y secuenciación pendiente en P01: [P01 — Revisar, secuenciar y aprobar PCOM + Estándar INNGENIUS 10/10](https://app.notion.com/p/40e3c8d6c6e881d9af41d1bc53fc696c).

La metodología no cambia el gobierno vigente: P01 continúa como único frente principal activo. MODEL LAB conserva su evaluación independiente y no obtiene permisos sobre el repositorio electoral.

# Propuesta corporativa registrada — INNGENIUS EXECUTIVE

Se documentó la especificación conceptual v0.1 de [INNGENIUS EXECUTIVE — Executive Intelligence Assistant](02%20%E2%80%94%20Base%20de%20conocimiento/INNGENIUS%20EXECUTIVE%20%E2%80%94%20Executive%20Intelligence%20Assis%204103c8d6c6e881719cf0cdbd8d4c9e86.md). El concepto se registra como propuesta transversal reutilizable, con primer caso de uso previsto en Electoral IA.

- Portafolio: [INNGENIUS EXECUTIVE](01%20%E2%80%94%20Portafolio%20de%20proyectos/INNGENIUS%20EXECUTIVE%204103c8d6c6e88195afa3ff29367b7e7b.md) — estado Propuesto, prioridad P2.
- Acción: [Revisar y aprobar especificación conceptual v0.1](05%20%E2%80%94%20Acciones%20y%20pendientes/INNGENIUS%20EXECUTIVE%20%E2%80%94%20Revisar%20y%20aprobar%20especifica%204103c8d6c6e88163a9fbf324874368b3.md) — Pendiente, P2.
- Gobierno: no activa implementación ni modifica el repositorio electoral. P01 permanece como único frente principal activo P0.