# InstaCleaner — Navegación GitHub, estado actualizable y mantenimiento

**Source 07/07 · v2.1 · 8 de diciembre de 2026.**  
**Repositorio dueño:** [michels-lab/IG-Cleaner-Pro](https://github.com/michels-lab/IG-Cleaner-Pro).  
**Corte de referencia:** `f00c1365917d03c602fb2480501198233a6d414e`.  
**Uso:** contexto durable para ChatGPT/Work, no reemplaza instrucciones vigentes, evidencias vivas ni autorización del propietario. Los enlaces fijados sirven para trazabilidad; leer `main` y el HEAD efectivo antes de actuar.

### Índice canónico de consulta viva
- [Repositorio](https://github.com/michels-lab/IG-Cleaner-Pro), [AGENTS](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/AGENTS.md), [README](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/README.md), [declaración](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/.michelslab/project.yml), [gobierno local](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/MICHELS_LAB_PROJECT.md).
- [Bitácora](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/PROJECT_LOG.md), [handoff](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/CURRENT_HANDOFF.md), [progreso](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/PROJECT_PROGRESS.md), [JSON](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/.michelslab/project-progress.json), [auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/INFRASTRUCTURE_AUDIT.md).
- [Automations](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/AUTOMATIONS.md), [multi-cuenta](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/MULTI_INSTAGRAM_WORKSPACES.md), [Profile Counts](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/PROFILE_COUNTS_ROBOT.md), [Developer: histórico cancelado](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/DEVELOPER_EDITION.md), [privacidad](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/PRIVACY.md), [actualización y migración](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/UPDATE_AND_STATE_MIGRATION.md).
- [Solicitud de release](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/.michelslab/release-request.json), [releases](https://github.com/michels-lab/IG-Cleaner-Pro/releases), [issues](https://github.com/michels-lab/IG-Cleaner-Pro/issues), [PR](https://github.com/michels-lab/IG-Cleaner-Pro/pulls), [Actions](https://github.com/michels-lab/IG-Cleaner-Pro/actions).
- Maestro: [AGENTS](https://github.com/michels-lab/Michel-Software-Standards/blob/main/AGENTS.md), [Granada](https://github.com/michels-lab/Michel-Software-Standards/blob/main/.michelslab/GRANADA.md), [estándares](https://github.com/michels-lab/Michel-Software-Standards/tree/main/standards), [progreso central](https://github.com/michels-lab/Michel-Software-Standards/blob/main/reports/PROJECT_PROGRESS.md), [cola](https://github.com/michels-lab/Michel-Software-Standards/blob/main/reports/ACTION_QUEUE.md).

**Mantenimiento:** conservar esta fuente como mapa durable de contexto. Actualizarla si el propietario cambia una regla, una arquitectura o el alcance; los datos volátiles se consultan en GitHub. Si falta acceso, declarar el límite sin inventar resultados. No adjuntar exportaciones privadas, tokens, cuentas reales ni volcados de base de datos a Sources.

## Consultas vivas al comenzar

| Qué se necesita | Dónde verificar |
|---|---|
| Autoridad de cambios | AGENTS, maestro, release request y holds, decisión más reciente |
| Último trabajo | PROJECT_LOG, CURRENT_HANDOFF, PR abiertos, head/base SHA, issues |
| Progreso global | `.michelslab/project-progress.json`, `docs/PROJECT_PROGRESS.md` y maestro |
| Fuente efectiva | Git tree del SHA, entrypoint, build workflow y artifact manifest |
| Prueba exacta | Actions run/job, conclusión, head SHA, assets/capturas cuando proceda |
| Release real | releases/latest, tag y assets, publicador, notas y checksums |
| Riesgos de datos | privacidad, migraciones, RLS, test de aislamiento y backup/restore |

Usar GitHub autenticado; no buscar fuentes privadas en web pública. Consultar árboles y contenido por SHA si se necesita snapshot estable; revalidar HEAD antes de escribir. Enumerar PR/issue con paginación y separar PR del conteo de issues. Leer logs reales cuando rojo. No repetir un run verde previo como prueba de una reconciliación nueva. Los informes pueden estar desactualizados aunque `main` esté activo.

## Snapshot de orientación — corte 8-dic-2026, NO estado permanente

- HEAD del inventario de referencia: `f00c1365917d03c602fb2480501198233a6d414e`. La ruta P0 se documentaba en 7/12 (58%); verificar local y maestro antes de usarla.
- Release latest consultada: [v120.83](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83), publicada 25-nov-2026 a las 07:38:40 UTC. Nueve activos: APK, ZIP Windows robot, standalone HTML, ZIP Desktop, Setup Windows, checksum Setup, logo, privacidad y SHA256SUMS. No se descargaron ni reinstalaron assets en esta creación de fuentes.
- #424 contadores manuales se integró; #423 History se integró. Progreso local documenta 9/9 y 7/7 jobs respectivamente; no sustituye validación física.
- PR abiertos en consulta: [#425](https://github.com/michels-lab/IG-Cleaner-Pro/pull/425) diagnóstico arranque Windows (`036134421bd1c260ed1ab58ef6897045ac6e1e3a`); [#426](https://github.com/michels-lab/IG-Cleaner-Pro/pull/426) Focus nativo y provenance (`9a8559bc9b60cf4783bf86d260c5f63898617494`); [#427](https://github.com/michels-lab/IG-Cleaner-Pro/pull/427) backup transaccional Android e integridad UI cuenta (`a1f6642ddd87e5dad2b179a905d39e5f4e01305d`). No se verificaron conclusiones finales de estos heads durante este corte; no asumir merge ni publicar.
- #416 y cinco hitos físicos figuraban pendientes; v120.84 retenida según reporte. No usar información histórica como hold perpetuo ni como autorización; reconsultar orden actual y release request.

## Mantenimiento de estas fuentes

Los módulos 00–06 contienen reglas, mapa y lecciones durables. Actualizar si cambia arquitectura, política, UI aprobada o requisitos; no replicar bitácoras completas. El 07 contiene puntos de consulta y un corte orientativo, que se verifica en vivo. Registrar versión, fecha y SHA de cualquier revisión; comprobar links y coherencia entre módulos. Sustituir las fuentes anteriores en ChatGPT en vez de tener dos versiones activas. No cargar el paquete maestro completo en este proyecto: basta con los enlaces de autoridad transversal, evitando duplicar políticas desactualizadas. No subir exportaciones de Instagram, cookies, tokens ni datos privados como Sources.

## Referencias de verificación

- [`README.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/README.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/README.md)
- [`AGENTS.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/AGENTS.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/AGENTS.md)
- [`docs/PROJECT_PROGRESS.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/docs/PROJECT_PROGRESS.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/PROJECT_PROGRESS.md)
- [`.michelslab/project-progress.json`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/.michelslab/project-progress.json) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/.michelslab/project-progress.json)
- [`docs/CURRENT_HANDOFF.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/docs/CURRENT_HANDOFF.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/CURRENT_HANDOFF.md)
- [`release/distribution-manifest.json`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/release/distribution-manifest.json) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/release/distribution-manifest.json)
- [`docs/GRANADA_V12083_FINAL_RECEIPT_2026-11-25.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/docs/GRANADA_V12083_FINAL_RECEIPT_2026-11-25.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/GRANADA_V12083_FINAL_RECEIPT_2026-11-25.md)

**Autoridad transversal:**

- [`reports/PROJECT_PROGRESS.md`](https://github.com/michels-lab/Michel-Software-Standards/blob/93c6c86f20b4e86e9b0b608083afce095641c5b0/reports/PROJECT_PROGRESS.md) · [versión vigente](https://github.com/michels-lab/Michel-Software-Standards/blob/main/reports/PROJECT_PROGRESS.md)
- [`reports/project-progress.json`](https://github.com/michels-lab/Michel-Software-Standards/blob/93c6c86f20b4e86e9b0b608083afce095641c5b0/reports/project-progress.json) · [versión vigente](https://github.com/michels-lab/Michel-Software-Standards/blob/main/reports/project-progress.json)
- [`AGENTS.md`](https://github.com/michels-lab/Michel-Software-Standards/blob/93c6c86f20b4e86e9b0b608083afce095641c5b0/AGENTS.md) · [versión vigente](https://github.com/michels-lab/Michel-Software-Standards/blob/main/AGENTS.md)

## Archivo versionado

La versión v2.0 se conserva intacta como historia; esta v2.1 corrige el mandato cancelado. Usar los ocho Markdown juntos. No mezclar versiones ni confundir Sources con releases de software. Consultar el índice y manifiesto en `docs/chatgpt-sources/` cuando existan. La ruta en GitHub se confirma por el PR o main real, no por el nombre de este archivo.
