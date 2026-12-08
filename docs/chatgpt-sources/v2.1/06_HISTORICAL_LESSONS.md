# InstaCleaner — Errores históricos y regresiones de referencia

**Source 06/07 · v2.1 · 8 de diciembre de 2026.**  
**Repositorio dueño:** [michels-lab/IG-Cleaner-Pro](https://github.com/michels-lab/IG-Cleaner-Pro).  
**Corte de referencia:** `f00c1365917d03c602fb2480501198233a6d414e`.  
**Uso:** contexto durable para ChatGPT/Work, no reemplaza instrucciones vigentes, evidencias vivas ni autorización del propietario. Los enlaces fijados sirven para trazabilidad; leer `main` y el HEAD efectivo antes de actuar.

## Regla de uso

Los siguientes casos tienen respaldo en documentación histórica. No afirmar que todos siguen abiertos, ni que se repararon físicamente por estar fusionados. Verificar estado actual y recuperar el PR/run específico. Las reproducciones y pruebas deben ser sintéticas/no destructivas, sin ejecutar acciones sobre cuentas reales.

### Focus 30: lote fantasma (17-nov, v120.77)

Observación del propietario: preview 30, aceptación, ninguna pestaña visible ni Reviewed; disminuía el contador y recargar lo restauraba. El documento identifica que `setActiveFocusBatch()` creaba estado en memoria, escribía `recordRowsHistory('open')` antes de `saveActiveFocusBatch()`, por lo que una excepción de storage abortaba la apertura y el diálogo, dejando contador incoherente. El posible `QuotaExceededError` concreto de su navegador no se confirmó. También había un punto de fallo independiente en la petición de apertura. #366 fusionado en `bc75385c0d1a78e2e64124b698b2aa69b6057341` según auditoría.

**Defensa:** persistir cohorte antes de promover el estado, rollback si falla, mostrar confirmación independiente del éxito de apertura, no asumir que una pestaña abierta equivale a revisión. La liberación de intento no confirmado no debe reintroducir revisiones válidas. Pruebas de quota, excepción, reload y cuentas distintas; comprobar código actual para evitar volver a introducir el orden incorrecto.

### WAL malformado: incertidumbre no equivale a ausencia de clic (21-oct)

El informe documenta que registros presentes pero inválidos se trataban como reutilizables; el status dereferenciaba metadatos malformados. La corrección clasificó evidencia incierta como revisión requerida, rechazó antes de iniciar trabajo y preservó bytes originales. **Defensa:** un journal ausente, inválido, pre-intento probado y terminal confirmado son estados distintos. Nunca permitir repetir automáticamente una operación irreversible con evidencia incierta. Probar que no hay mutación de datos/estado ni efectos externos ante registros malformados. Verificar `tests/test_action_click_wal.py` y gate actual.

### Conteo confirmado después de reinicio (9-nov)

Un WAL terminal con `outcome_recorded=true` aún tenía `possible_click=true`; un orden incorrecto de condiciones pintaba de advertencia acciones confirmadas. El informe describe uso de estados sanitizados, separando confirmado con evidencia de `ok` forjado sin resultado. **Defensa:** verificar precedencia de evidencia, resultado terminal y visualización honesta; fixture con ambas cuentas/reinicio frío, sin abrir Chrome ni reescribir WAL. No inferir éxito de una observación posterior sin acción.

### Paginación de revisiones y frescura (15-nov)

PostgREST puede devolver menos filas que `limit=1000` por límite servidor. Avanzar offset fijo o terminar con página corta omitía historial. La reparación documentada avanza por filas reales y termina con página vacía, contrasta totales de la cuenta, rechaza páginas inválidas/duplicadas y evita sobreescribir revisiones nuevas. Separa total histórico de Following actual. **Defensa:** páginas cortas, duplicadas y fallidas, cuenta cruzada, monotonicidad, snapshots viejos, interrupción sin mutación parcial. La CI histórica no acredita sesión de usuario real.

### About Android vacío pese a build verde (8-oct, v120.35)

El estándar maestro registra un área autor/studio vacía pese a XML, assets, APK y CI correctos. **Defensa:** Home/About reales de artefacto instalado, contenido y bounds en compacto, navegación y temas; no sustituir captura por chequeo de texto/XML. No introducir acceso Advanced tools rechazado. Validar foto y dos logos, enlaces y posición persistente.

### History: test rojo por estado de navegación incorrecto (8-dic)

#423 registró fallo del fixture Playwright porque no seleccionaba History, de modo que Next estaba correctamente oculto. Se corrigió fixture para seleccionar History y exigir visibilidad sin alterar UX; candidato combinado validó 7/7 jobs y se fusionó en `c129eb6bd6172fd18507f800bb840c94f29e84eb` según progreso del corte. **Defensa:** distinguir fallo del test de fallo funcional con evidencia; validar estado inicialmente oculto, navegación explícita y control visible al entrar. No quitar assertion solo para obtener verde.

## Preocupaciones históricas del propietario, no diagnóstico vigente

| Síntoma informado | Primeras preguntas de investigación |
|---|---|
| Abre perfil propio o cuenta incorrecta | ¿Qué identidad de workspace, sesión y objetivo se verificó? ¿El estado se cruzó? |
| Se reabren revisados o lote no respeta tamaño | ¿Qué cohorte, persistencia y decisión terminal existen? ¿Se mantiene epoch? |
| Se cierra Chrome, se atasca o disminuyen números | ¿Hay error real de proceso, UI, storage o transporte? ¿Se preserva intento? |
| Pending diferente móvil/HTML | ¿Qué fuente, instante, cobertura y scope tiene cada dato? ¿Parcial vs completo? |
| Reviewed no aparece | ¿Se guardó cohorte antes de transición? ¿Falló UI o persistencia? |
| Dos cuentas / regreso A→B→A | ¿Se aisló owner + account_key, cache, controlador y datos? |
| Actualización o arranque fallidos | ¿Qué Setup/versión/hash y proceso real? ¿Qué datos se preservaron? |

No tomar la solución histórica como receta universal; verificar qué función y prueba gobierna el SHA actual. Clasificar root cause vs hipótesis; reparar fuente y brecha de test. Mantener bitácora y regresión negativa. No diseñar bypass, reintentos de acciones inciertas ni aumentar volumen de automatización para resolver un indicador visual. Si la incidencia requiere cuenta física, dejar aceptación pendiente y explicar evidencia exacta.

## Referencias de verificación

- [`docs/GRANADA_FOCUS_PHANTOM_BATCH_2026-11-17.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/docs/GRANADA_FOCUS_PHANTOM_BATCH_2026-11-17.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/GRANADA_FOCUS_PHANTOM_BATCH_2026-11-17.md)
- [`docs/GRANADA_20_MALFORMED_JOURNAL_NO_REPLAY_2026-10-21.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/docs/GRANADA_20_MALFORMED_JOURNAL_NO_REPLAY_2026-10-21.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/GRANADA_20_MALFORMED_JOURNAL_NO_REPLAY_2026-10-21.md)
- [`docs/GRANADA_SAVED_WAL_CONFIRMED_COUNTS_2026-11-09.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/docs/GRANADA_SAVED_WAL_CONFIRMED_COUNTS_2026-11-09.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/GRANADA_SAVED_WAL_CONFIRMED_COUNTS_2026-11-09.md)
- [`docs/GRANADA_SYNC_HISTORY_PAGE_CAP_2026-11-15.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/docs/GRANADA_SYNC_HISTORY_PAGE_CAP_2026-11-15.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/GRANADA_SYNC_HISTORY_PAGE_CAP_2026-11-15.md)
- [`docs/PROJECT_PROGRESS.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/docs/PROJECT_PROGRESS.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/PROJECT_PROGRESS.md)

**Autoridad transversal:**

- [`standards/RENDERED_UI_RELEASE_GATE.md`](https://github.com/michels-lab/Michel-Software-Standards/blob/93c6c86f20b4e86e9b0b608083afce095641c5b0/standards/RENDERED_UI_RELEASE_GATE.md) · [versión vigente](https://github.com/michels-lab/Michel-Software-Standards/blob/main/standards/RENDERED_UI_RELEASE_GATE.md)
- [`standards/AGENT_RECURRENCE_PREVENTION_STANDARD.md`](https://github.com/michels-lab/Michel-Software-Standards/blob/93c6c86f20b4e86e9b0b608083afce095641c5b0/standards/AGENT_RECURRENCE_PREVENTION_STANDARD.md) · [versión vigente](https://github.com/michels-lab/Michel-Software-Standards/blob/main/standards/AGENT_RECURRENCE_PREVENTION_STANDARD.md)

## Prevención de contradicciones de autoridad

**Corrección v2.1 (8-dic-2026):** regla 21 de GLOBAL_RULES.md, decisión del 12-nov-2026: todas las Developer Editions/Twins están canceladas. No planificar, implementar, construir, probar, publicar ni mantener una app/flavor Developer separado. No es gate de release ni tarea Granada. QA, diagnóstico y logging normales del producto siguen permitidos. Conservar código, datos e historia; no eliminar nada para imponer la cancelación. [Autoridad vigente](https://github.com/michels-lab/Michel-Software-Standards/blob/main/GLOBAL_RULES.md). El requisito anterior no puede reaparecer por copiar AGENTS antiguo, referencias de CI o una ficha histórica. Verificar fecha, alcance y texto de la decisión más reciente antes de usar instrucciones.
