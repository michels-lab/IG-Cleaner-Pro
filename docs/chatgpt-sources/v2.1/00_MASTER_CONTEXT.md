# InstaCleaner — Contexto maestro del producto


**Corrección v2.1 (8-dic-2026):** regla 21 de GLOBAL_RULES.md, decisión del 12-nov-2026: todas las Developer Editions/Twins están canceladas. No planificar, implementar, construir, probar, publicar ni mantener una app/flavor Developer separado. No es gate de release ni tarea Granada. QA, diagnóstico y logging normales del producto siguen permitidos. Conservar código, datos e historia; no eliminar nada para imponer la cancelación. [Autoridad vigente](https://github.com/michels-lab/Michel-Software-Standards/blob/main/GLOBAL_RULES.md).
**Source 00/07 · v2.1 · 8 de diciembre de 2026.**  
**Repositorio dueño:** [michels-lab/IG-Cleaner-Pro](https://github.com/michels-lab/IG-Cleaner-Pro).  
**Corte de referencia:** `f00c1365917d03c602fb2480501198233a6d414e`.  
**Uso:** contexto durable para ChatGPT/Work, no reemplaza instrucciones vigentes, evidencias vivas ni autorización del propietario. Los enlaces fijados sirven para trazabilidad; leer `main` y el HEAD efectivo antes de actuar.

### Misión del producto
InstaCleaner es un espacio de trabajo local-first para importar, comparar, analizar y revisar relaciones de Instagram: Following, Followers, Pending Requests, Focus, Double Check, Recheck, filtros, historial, protección y auditoría. Tiene superficies Desktop/local-Web y Android, y sincronización autenticada de metadatos/estado normalizado mediante Supabase. Su objetivo es hacer la revisión precisa, controlable y recuperable, no maximizar clics a ciegas.

Mantener el motor y workspace Desktop canónicos y sus flujos aprobados. Android puede adaptar la UX a móvil, pero no perder paridad requerida ni ocultar funciones principales. Conservar datos y continuidad tras cerrar, reiniciar, actualizar o cambiar de dispositivo. No mezclar este proyecto con Michel’s Life, FoamLens, LouderMe u otros dominios.

### Autoridad y flujo de trabajo
La petición explícita vigente del propietario define el objetivo autorizado; aplicar el `AGENTS.md` del repo, sus decisiones de producto, y las reglas actuales de Michel-Software-Standards. El hijo posee la verdad de implementación. El maestro posee las normas compartidas y el progreso transversal. Esta fuente y la memoria del chat no sustituyen las instrucciones actuales. Ante contradicciones antiguas, comprobar fecha y alcance de los mandatos y gates más recientes; no escoger la regla más permisiva.

Antes de editar, consultar `AGENTS.md`, `.michelslab/project.yml`, `MICHELS_LAB_PROJECT.md`, `README.md`, `PROJECT_LOG.md`, `docs/CURRENT_HANDOFF.md`, `docs/INFRASTRUCTURE_AUDIT.md`, `docs/PROJECT_PROGRESS.md`, `.michelslab/project-progress.json`, el maestro y los workflows/pruebas que gobiernan el área. Consultar HEAD, issues, PR/drafts/bases, claims, SHA exacto, CI y release oficial. Explicar al propietario brevemente el alcance, ruta de hitos y bloqueos. Un pedido de estado no equivale a una orden de publicación ni de acciones reales en Instagram.

## Entrada a este proyecto ChatGPT

El producto también aparece como IG Cleaner Pro e Instagram Cleaner Pro; el repositorio dueño es `michels-lab/IG-Cleaner-Pro`. No confundir con el repositorio maestro, ni con otros productos. Este módulo es la entrada al paquete: 01 arquitectura, 02 requisitos del propietario, 03 Granada, 04 coordinación, 05 QA y release, 06 lecciones históricas, 07 navegación. Leer módulos según el trabajo; abrir código y documentación actual antes de modificar. Si el usuario pide consultar estado, no editar ni publicar.

### Objetivo de usuario

El propietario necesita una aplicación diaria fiable, con flujo de revisión manual y asistencia controlable, en la que una cuenta no altere la información de otra y en la que cerrar, recargar o actualizar no implique perder trabajo. Cada indicador debe corresponder a evidencia real: importación, snapshot, intento, revisión confirmada, acción confirmada o estado desconocido. Priorizar integridad de datos y estabilidad sobre número de perfiles procesados.

### Límites de autorización

Un desarrollo de robot, una simulación de UI o un test de aislamiento no autoriza operar cuentas de Instagram reales. No proporcionar ni ejecutar técnicas de evasión de límites, controles de acceso o verificación del servicio. Mantener las pruebas offline/desechables, con datos sintéticos y controles negativos. No guardar secretos, exportaciones personales ni perfiles reales en Sources. Si la acción propuesta es irreversible, exigir alcance y autorización correspondientes, sin usar una orden genérica de desarrollo como aprobación.

La autoridad transversal está en `michels-lab/Michel-Software-Standards`. La implementación y decisiones locales permanecen en el repo de InstaCleaner. Resolver discrepancias de releases consultando decisión vigente y solicitud/hold actuales; no elegir texto histórico más permisivo. Una versión futura o un PR no equivale a release autorizada. No asumir que la fuente se sincroniza automáticamente con GitHub.

## Referencias de verificación

- [`AGENTS.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/AGENTS.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/AGENTS.md)
- [`.michelslab/project.yml`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/.michelslab/project.yml) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/.michelslab/project.yml)
- [`MICHELS_LAB_PROJECT.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/MICHELS_LAB_PROJECT.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/MICHELS_LAB_PROJECT.md)
- [`README.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/README.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/README.md)

**Autoridad transversal:**

- [`AGENTS.md`](https://github.com/michels-lab/Michel-Software-Standards/blob/93c6c86f20b4e86e9b0b608083afce095641c5b0/AGENTS.md) · [versión vigente](https://github.com/michels-lab/Michel-Software-Standards/blob/main/AGENTS.md)
- [`GLOBAL_RULES.md`](https://github.com/michels-lab/Michel-Software-Standards/blob/93c6c86f20b4e86e9b0b608083afce095641c5b0/GLOBAL_RULES.md) · [versión vigente](https://github.com/michels-lab/Michel-Software-Standards/blob/main/GLOBAL_RULES.md)
- [`standards/PRODUCT_DOMAIN_ISOLATION_STANDARD.md`](https://github.com/michels-lab/Michel-Software-Standards/blob/93c6c86f20b4e86e9b0b608083afce095641c5b0/standards/PRODUCT_DOMAIN_ISOLATION_STANDARD.md) · [versión vigente](https://github.com/michels-lab/Michel-Software-Standards/blob/main/standards/PRODUCT_DOMAIN_ISOLATION_STANDARD.md)
