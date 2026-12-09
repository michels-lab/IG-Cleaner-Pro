## Granada Windows-first — 9-dic-2026: #457 integrado y #458 exportación de evidencia actual

**58% → 58% (7/12 P0).** [#457](https://github.com/michels-lab/IG-Cleaner-Pro/pull/457) integrado en [94b05330](https://github.com/michels-lab/IG-Cleaner-Pro/commit/94b05330898f691f93cc8c4d8dbd3d3e95139237), head exacto 615e9ac53d03ad0a24678eea57688b815b496a93, **5/5 workflows, 7/7 jobs SUCCESS**; delta de merge solo reportes. [Windows 148471383394](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48351047318/job/148471383394) **49/49 updater tests PASS**, Chromium real intent bloqueado y exportación histórica/abandono explícito sin tocar originales, recuperación interrumpida sin duplicados, migración desde Setup publicado v120.83, runtime, reinstalación y desinstalación PASS (53.8 s). Android compatibilidad SUCCESS, ninguna aceptación física.

**[#458](https://github.com/michels-lab/IG-Cleaner-Pro/pull/458)** head [8f8f6254](https://github.com/michels-lab/IG-Cleaner-Pro/commit/8f8f6254877bf7f0f8164e3923004df838581bcb), ocho archivos +247/−24. Resuelve la carencia de exportación portátil normalizada de evidencia actual divergente sin rotación/adopción del respaldo nativo. Reusa formato existente schema 1, scope, checksum, cap, exclusión de secretos y loopback token/origin; no nuevo store. Botón explícito Export current evidence y comparación de bytes serializados por ledger (matching/current-only/saved-only/different), mantiene selección/intent. Export válido aun ante conflicto, corrupto o intent pendiente, no hereda Focus archivado de otra generación, activo permanece export-only. Lectura durable compartida con captura y guardas scope/epoch/bytes/cohorte/fingerprints/audit cache; rechaza recibos de export distintos y respuestas tardías. Exponente overflow no finito rechazado; originales inválidos intactos. Nuevos fixtures nativos/token/origin, Node y Chromium real de conflicto Counts con descarga separada e inspección en slot vacío; **135/135 aserciones** JS ejecutadas vía V8/adaptadores simulados (no Node/Chromium). CI exacta al corte 2/6 SUCCESS: [Android About rendered UI 48354176721](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48354176721) in_progress/pending; [Desktop rendered UI 48354176529](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48354176529) in_progress/pending; [Insta Cleaner integrated Windows app preview 48354176712](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48354176712) in_progress/pending; [Profile Counts feature tests 48354176334](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48354176334) completed/success; [IG Cleaner release documentation contract 48354176244](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48354176244) completed/success; [IG Cleaner Pro CI 48354176629](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48354176629) in_progress/pending.

Límites: #458 requiere CI exacta antes de integración. Comparación de serialización no prueba semántica ni hace merge, no ACID entre stores, 32 MiB, Focus archivado no runnable. #448 abierto y cinco gates físicos pendientes. v120.83 estable (9 assets), v120.84 retenida. Nuevo intento git ls-remote local bloqueado por DNS github.com; connector/Actions sí funcionan. No acciones reales Instagram, borrado de datos, nuevo Android funcional o publicación. Reentrada: verificar #458 exacto, resolver fallos, integrar si todos los gates aplicables pasan; conservar evidencia y no duplicar almacenes.

---

## Granada Windows-first — 9-dic-2026: integración #456 y reentrada segura #457

**58% → 58% (7/12 P0).** [#456](https://github.com/michels-lab/IG-Cleaner-Pro/pull/456) integrado en [7c3c5ac1](https://github.com/michels-lab/IG-Cleaner-Pro/commit/7c3c5ac1c76ff89dd77a3a5e45093f41b509a537); head probado b489c982f33e5615abcd422fc28f3697ca516e46, **6/6 workflows, 8/8 jobs SUCCESS**, delta de integración solo reportes. [Windows job 148430127530](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48339623650/job/148430127530) **46/46 updater tests PASS**, exportación histórica exacta en Chromium, recuperación después de interrupción sin duplicados, IndexedDB por cuenta, migración desde Setup publicado, runtime instalado, reinstalación y desinstalación PASS (58.4 s). [Android 48339623042](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48339623042) segundo intento SUCCESS; primer fallo compositor no ocultado. Ninguna aceptación física ni nueva release.

**[#457](https://github.com/michels-lab/IG-Cleaner-Pro/pull/457)** head [615e9ac5](https://github.com/michels-lab/IG-Cleaner-Pro/commit/615e9ac53d03ad0a24678eea57688b815b496a93), dos commits, siete archivos +234/−20. Intent válido con generación exacta ausente/corrupta/desplazada ahora devuelve estado bloqueado sin documento restaurable; no sustituye generación, mantiene bloqueados capture/import/begin/finish/update. Permite exportar otra generación verificada y abandonar explícitamente solo el intent exacto con automatizaciones detenidas; originales y browser intactos. Intent ilegible continúa fail-closed, lectura real acotada a 4097 bytes, máximo 32 nombres de generación en todas las operaciones. Selección/preview/cooldown del Vault se invalidan por epoch A→B→A, incluyendo fallo manual previo al primer poll; nuevo scope puede capturar independientemente. Nuevos tests Python de missing/corrupt/newer, límite y lectura; fixture Chromium real de intent bloqueado con export y abandono explícito, recuperación de archivo sintético desplazado. **109/109 aserciones** en fixture JS exacto mediante V8/adaptadores simulados, no Node o Chromium. CI exacta al corte 1/5 SUCCESS: [Insta Cleaner integrated Windows app preview 48351047318](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48351047318) queued/pending; [IG Cleaner Pro CI 48351047308](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48351047308) queued/pending; [Android About rendered UI 48351047334](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48351047334) in_progress/pending; [IG Cleaner release documentation contract 48351047629](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48351047629) completed/success; [Desktop rendered UI 48351047373](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48351047373) in_progress/pending.

Límites: #457 no integrado hasta gates exactos; no certificar tests Python/Chromium añadidos antes de su ejecución. Contenedor sin DNS github.com. #448 sigue abierto, Focus archivado no runnable, sin ACID entre stores, 32 MiB y cinco hitos físicos pendientes. v120.83 estable, v120.84 retenida. No acciones reales Instagram, borrado de datos del propietario, nuevas funciones Android o publicación. Reentrada: verificar #457 exacto, reparar fallos si existen e integrar únicamente con gates aplicables.


**Seguimiento exacto:** 4/5 workflows SUCCESS. [Desktop contract 148471391674](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48351047308/job/148471391674) SUCCESS, 49/49 updater tests incluidos los tres nuevos tests de intent bloqueado, inventario acotado y lectura acotada; Node Vault PASS. [Windows job 148471383394](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48351047318/job/148471383394) paso Vault recuperación real Chromium SUCCESS; instalador completo in_progress/pending. [Android compatibilidad](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48351047334) SUCCESS. [Master PR #172](https://github.com/michels-lab/Michel-Software-Standards/pull/172) merge b7f10d435bb92d0bc27a4cac3499ab987a936d84, [governance 48351470753](https://github.com/michels-lab/Michel-Software-Standards/actions/runs/48351470753) SUCCESS, main cambió durante primer intento y se reconcilió sin tocar reportes ajenos. #457 todavía requiere completar CI exacta antes de integración, no publicar ni atribuir aceptación física.


---

## Granada Windows-first — 9-dic-2026: #456 convergencia de validación

**58% → 58% (7/12 P0).** [#456](https://github.com/michels-lab/IG-Cleaner-Pro/pull/456) head [b489c982](https://github.com/michels-lab/IG-Cleaner-Pro/commit/b489c982f33e5615abcd422fc28f3697ca516e46), no integrado al corte. Head previo a4b5b624: 4/6 workflows SUCCESS; CI y Windows fallaron el mismo test Counts (44/45 updater tests), expectativa de error obsoleta frente al rechazo de procedencia, sin atribuir PASS a Chromium/instalación. Corrección: comprobar por separado procedencia inconsistente y contenido alterado internamente consistente; preservar intención pendiente en ambos. Validación de primera generación de action log incluso si anterior ausente/vacío, IDs no blancos/únicos, timestamps válidos, orden y máximo 500, historial legado idéntico preservado. Export histórico exige schema y cantidad/tipos serializados concordantes; nuevos fixtures negativos. 88/88 aserciones de fixture JavaScript ejecutado en V8 con adaptadores simulados y 31/31 casos Python aislados de helpers cotejados con fuente exacta; no equivalen a suite instalada. CI exacta: Insta Cleaner integrated Windows app preview: [48339623650](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48339623650) in_progress/pending; Desktop rendered UI: [48339623782](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48339623782) completed/success; IG Cleaner Pro CI: [48339623154](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48339623154) queued/pending; Profile Counts feature tests: [48339623126](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48339623126) in_progress/pending; Android About rendered UI: [48339623042](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48339623042) in_progress/pending; IG Cleaner release documentation contract: [48339623000](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48339623000) completed/success (2/6 SUCCESS al corte).

**Límites:** #448 abierto; Focus evidencia export-only, límite 32 MiB, no ACID entre stores, no aceptación física; datos previos inválidos o reloj regresivo pueden detener captura sin borrar evidencia. Checkout local bloqueado por DNS github.com. v120.83 estable, v120.84 retenida. Reanudar por CI exacta #456, confirmar Windows instalado y Chromium real, integrar solo con gates verdes; completar Windows antes de Android. Sin acciones reales Instagram ni release.


**Seguimiento exacto posterior:** 4/6 workflows SUCCESS. CI general [48339623154](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48339623154) PASS; [Desktop job 148430125841](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48339623154/job/148430125841) 46/46 updater tests PASS incluido el test Counts que fallaba, y Node recovery PASS. [Windows 148430127530](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48339623650/job/148430127530) paso de recuperación Vault en Chromium real SUCCESS; instalador completo al corte in_progress/pending. Android About primer intento 17 pruebas, 1 fallo: emulador no rindió píxeles Home distintos tras 12 capturas, job 148430125621; se solicitó reintento de jobs fallidos del mismo SHA, sin alterar prueba ni gates; [48339623042](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48339623042) in_progress/pending. Master checkpoint sincronizado por [PR #169](https://github.com/michels-lab/Michel-Software-Standards/pull/169), merge 97069a50870f354898635f54802774697ab1b806, governance run 48340750949 SUCCESS. No nueva integración de fuente, no release. No duplicar trabajo ni resetear CI con otro cambio mientras gates pendientes.


---

## Granada Windows-first — 9-dic-2026: #455 integrado, #456 respaldos históricos

**58% → 58% (7/12 P0).** Reconciliación del cierre anterior: [#455](https://github.com/michels-lab/IG-Cleaner-Pro/pull/455) head exacto `ad8d967c674d22209c259a2d205e1374479fe095` **7/7 workflows, 9/9 jobs SUCCESS**, merge [8ef14171](https://github.com/michels-lab/IG-Cleaner-Pro/commit/8ef14171f5b4f198915ab3e8ff040cb6b8d4e733). [Windows job 148394970889](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48329848620/job/148394970889) **43 updater tests PASS**, Chromium real conflicto y restauración interrumpida/reintento sin duplicados, migración real desde Setup publicado v120.83, runtime instalado, reinstalación y desinstalación PASS (71.7 s); [Android compat](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48329848689) SUCCESS. Delta de main solo reportes. No aceptación física.

**Nuevo [#456](https://github.com/michels-lab/IG-Cleaner-Pro/pull/456)**: reutiliza rama y commit histórico 87987720; abre PR, agrega dos commits esta Granada (`491a98ff`, `a4b5b624`), total 3 commits/8 archivos +333/−11. Inventario de generaciones verificadas por cuenta/slot, export exacto digest, metadatos de archivos ilegibles retenidos; no restauración histórica directa ni cambio de selección latest. Protección del historial de acciones newest-first de 500 registros contra truncado parcial, reordenación, cambio de evidencia e IDs duplicados; permite rollover canónico y append probado. Profile Counts latest exitoso debe coincidir con fuente y aproximación del history. Importador soporta exactamente un BOM UTF-8 que el exportador Desktop real añade, conserva checksum/scope, rechaza doble BOM. Nuevas pruebas nativas, loopback, Node y Chromium real de download de generación anterior, rechazo de reemplazo del latest, inspección en slot sintético vacío y restore interrumpido del latest de dos perfiles. No se acredita ejecución de nuevas pruebas hasta CI exacta. Head `a4b5b62463fdb52a22cb26f0af50359d60710f1b`. CI al corte: [IG Cleaner release documentation contract](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48335422744) queued/pending; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48335422791) queued/pending; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48335422697) queued/pending; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48335422838) queued/pending; [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48335422836) in_progress/pending; [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48335422707) in_progress/pending.

Límites: #456 pendiente de gates, generaciones históricas export-only, contradicción preexistente de procedencia Counts o cambio de log legado malformado puede bloquear rotación; originales conservados. Sin ACID entre stores ni atestación nativa independiente, capacidad 32 MiB acotada; #448 sigue abierto. Contenedor sin DNS GitHub confirmado. v120.83 estable (9 assets), v120.84 retenida, cinco gates físicos pendientes; no acciones reales Instagram, borrados, release ni nuevas funciones Android. Reentrada: CI exacta #456, descargar/inspeccionar/restore en Chromium y migración instalada, converger únicamente con gates aplicables.

---

## Granada Windows-first — 9-dic-2026, convergencia #455 y verificación de contenido durable

**58% → 58% (7/12 P0).** [#455](https://github.com/michels-lab/IG-Cleaner-Pro/pull/455) continúa en la misma rama; sin nuevo merge. Source integrado sigue [59812036](https://github.com/michels-lab/IG-Cleaner-Pro/commit/59812036217f1f69a213f2bf81af34660fea4c22). Head anterior `bee41447`: [Windows job 148386211008](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48327411148/job/148386211008) native Chromium roundtrip, Node Vault, **41 updater tests PASS** incl. >8 MiB transporte loopback real; build Setup, wizard y checksum Setup publicado PASS. Step 27 FAIL: llamada watchdog 1200 segundos supera ValidateRange(1,900), por lo que NO arrancó migración. Corregido a 900 sin relajar guardia, regresión estática compara parámetros literales con rango real; comprobación directa de 5 call sites dentro de rango y 1200 rechazado. [CI general anterior](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48327411293/job/148386211826) SUCCESS. [Android About](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48327411259) intento 1 fallo píxeles Home compositor; retry solicitado y cancelado por concurrencia del nuevo head, no demuestra defecto de producto. Sin cambios funcionales Android.

**Nuevo código y QA:** preflight durable de contenido antes de intent/escrituras, fence scope/automatización por await, relectura final de filas reales audit/snapshot/counts, recibo nativo verifica contenido exacto y no solo IDs; protege savedAt original, lastImportedAt/importCount monotónicos de snapshots. Fixture Chromium real adicional: conflicto same-ID antes de intent, interrupción controlada después de commit audit, rollback solo escrituras propias y retry sin evento duplicado. Fixture offline Node se ejecuta además en CI general existente. [Commit intermedio 95d9bcc7](https://github.com/michels-lab/IG-Cleaner-Pro/commit/95d9bcc7da1952f2e87033362b485826de116570) [CI exacto general](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48329230076/job/148392743126) **43 updater tests PASS**, incluyendo negativas de contenido y snapshot monotonicity. Nuevo head `ad8d967c674d22209c259a2d205e1374479fe095`: tres commits esta Granada, PR acumulado 5 commits / 13 archivos +679/−64. CI exacta al corte: [IG Cleaner release documentation contract](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48329848673) completed/success; [File Steward - tracked-tree audit](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48329848753) completed/success; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48329848593) in_progress/pending; [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48329848620) in_progress/pending; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48329848689) in_progress/pending; [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48329848586) completed/success; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48329848658) completed/success.

Límites: CI exacta nueva incompleta, no merge ni publicación; fixture nuevo Chromium y migración desde Setup oficial no acreditados. Recibo browser-reported, no acceso nativo independiente a IndexedDB, no ACID entre stores, Focus export-only, 32 MiB acotados full document, importaciones no canónicas pueden requerir reconciliación. DNS GitHub no disponible en contenedor. Segunda opinión read-only recomendada para fixture instalador/restore y compositor; no invocada. #448 abierto, v120.83 estable, v120.84 retenida, cinco gates físicos pendientes. Sin acciones reales Instagram, borrado de datos o nuevas funciones Android. Reentrada: exact CI #455, especialmente Windows stage 27 y nuevos readbacks, corregir fallos y converger sin saltar gates.

---

## Granada Windows-first — 9-dic-2026, integración #454 y capacidad/migración #455

**58% → 58% (7/12 P0).** [#454](https://github.com/michels-lab/IG-Cleaner-Pro/pull/454) integrado [59812036](https://github.com/michels-lab/IG-Cleaner-Pro/commit/59812036217f1f69a213f2bf81af34660fea4c22), head exacto `be226f21060acc5c12e15c47b14f2d27bdfd1856`: **4/4 workflows, 6/6 jobs SUCCESS**. [Windows job 148370012053](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48322899529/job/148370012053) confirma native Chromium recovery PASS, 39 updater tests PASS incluidos ambos nuevos casos same-identity/rolling history. Delta de integración solo documentación/reportes. [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48322899515), [Desktop](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48322899635), [Android compatibilidad](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48322899495) SUCCESS. No release ni trabajo funcional Android.

**Nuevo código #455:** [PR](https://github.com/michels-lab/IG-Cleaner-Pro/pull/455) `bee414472b222cc09d62b17147a5edff79ccd582`, dos commits, 10 archivos +380/−38. Amplía 8→32 MiB canónicos normalizados conservando schema-1, límites separados de documento/transporte escapado, lectura acotada y gate por slot; status compacto verificado evita descargar respaldo completo en captura automática; export compacto, backoff de reintento, fencing cuenta/automatización entre stores. Fixtures >8 MiB con transporte loopback real, rechazo de exceso, concurrencia, Focus archivado/Counts, A-B-A entre stores. Nueva QA en instalador existente: descarga Setup publicado v120.83 pin SHA256 12647b29a8d9f44e6233e661d919916f04df57b5016e15704f463b132353f5a2, arranque de ambos orígenes reales, siembra sintética localStorage/IndexedDB audit en perfiles Chrome persistentes, reopen, cambio de binario, comprobación en candidato/reinstalación/desinstalación. **No se acredita ejecución de estas nuevas pruebas hasta CI exacta.** CI al corte: [IG Cleaner release documentation contract](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48327411247) queued/pending; [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48327411148) queued/pending; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48327411259) queued/pending; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48327411293) queued/pending; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48327411352) in_progress/pending; [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48327411130) in_progress/pending; [File Steward - tracked-tree audit](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48327411169) in_progress/pending.

Límites: presupuesto acotado, no streaming/chunking completo, no aumento cuota Chromium, no ACID entre stores, Focus export-only. Migración de artefacto publicado a candidato con misma etiqueta v120.83, no nueva versión estable. Contenedor sin DNS GitHub; no suite completa local. Segunda opinión read-only recomendada para memoria/transportes, interrupción entre stores y fixture de migración. #448 sigue abierto, v120.84 retenida, cinco gates físicos pendientes. Ninguna cuenta real, borrado, release o nueva función Android. Reentrada: examinar exact CI #455, reproducir fallos y converger únicamente con gates aplicables; completar recuperación/aceptación Windows antes de Android.

---

## Granada Windows-first — 9-dic-2026, integración #452 y protección monotónica #454

**58% → 58% (7/12 P0).** [#452](https://github.com/michels-lab/IG-Cleaner-Pro/pull/452) fusionado en [b60347af](https://github.com/michels-lab/IG-Cleaner-Pro/commit/b60347af93419b58699266f2ad3fab98efcbb1d6), head exacto `942801c129935b6d374553418f8fdefb2c662071`: **8/8 workflows, 11/11 jobs SUCCESS**. Diferencia postmerge solo reportes/documentación. [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720495/job/148347999770): 37 updater tests PASS, prueba Chromium, fixture Node y etapa Setup/reinstalación/desinstalación SUCCESS. [Android compatibilidad](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720294) SUCCESS; no se abrió trabajo funcional Android. [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720469), [Desktop](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720261), [Profile Counts](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720471), [File Steward](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720384), [docs](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720220), [workflow histórico](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720319) SUCCESS. No nueva edición ni release.

**Nuevo código #454:** [PR](https://github.com/michels-lab/IG-Cleaner-Pro/pull/454) `be226f21060acc5c12e15c47b14f2d27bdfd1856`, 2 commits, 3 archivos. Guardia nativa previa protegía el conjunto de usuarios pero no el timestamp Reviewed/Pending, contadores/fechas, última decisión ni eventos del mismo usuario. Protege esos datos y permite ventana canónica de 25 eventos con solapamiento verificable o rollover completamente nuevo y ordenado. Dos métodos de regresión de integración y **16 checks Python aislados PASS** sobre helpers reconstruidos con huella coincidente (4127 caracteres, FNV1a c5996676), no suite completa Windows. CI exacta: [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48322899529) in_progress/pending; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48322899515) completed/success; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48322899495) in_progress/pending; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48322899635) completed/success. No fusionar sin gates. #448 sigue abierto. v120.83 estable, v120.84 retenida; sin aceptación física. Límite de 8 MiB, restauración no ACID, Focus export-only, migración real desde versión anterior y reconciliación de historiales ambiguos pendientes. Contenedor sin DNS GitHub; BITACORA_CLAUDE_ES.md no encontrada (404, árbol recursivo sin ruta de analista). Segunda opinión read-only recomendada para diseño de recuperación de cuentas grandes/restore interrumpido, sin alterar claims ni gates. Ninguna acción real sobre Instagram ni datos del propietario. Reentrada: exact CI #454, logs de fallos si existen, integrar solo si corresponde y completar #448 antes de Android.

---

## Granada Windows-first — 9-dic-2026, corrección y convergencia #448/#452/#453

**58% → 58% (7/12 P0).** Reapertura tras liberación del claim maestro. [#453](https://github.com/michels-lab/IG-Cleaner-Pro/pull/453) integrado `1c2735483700cb7e0de66ef9b34246406e26f08c`: dos bloques gestionados exactos 2026-12-09.3, texto no gestionado intacto, [File Steward exacto SUCCESS](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48315539116), se añadieron rutas y comprobación de paridad al workflow existente. Un PR abierto (#452), sin release.

**Corrección raíz #452:** el head previo 0f49ea67 tenía 6/7 workflows SUCCESS; [job 148335273123](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48313121499/job/148335273123) confirma que Vault sí guardaba, selector genérico [data-status] coincidía también con igcInstagramCloudStatus. [Job 148340919589](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48314714464/job/148340919589) avanzó a restore pero la recarga destruyó contexto de lectura; se espera navegación real. [Job 148342188854](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48315077448/job/148342188854), head 20595a17: **prueba Chromium real PASS** (artefacto nativo, puente loopback, captura, fresh context, restauración de revisiones/auditoría/snapshots/Profile Counts, recarga, Focus no activado, recibo nativo); **37 Python updater tests PASS**. Falló luego nuevo fixture Node por comparación estricta entre realms vm; se normaliza payload sin relajar reload/receipt. Android compacto compositor volvió a fallar en 20595a17; reintento cancelado al avanzar head. File Steward anterior cancelado por grupo global, reintento 403; se separa grupo por PR.

**Nuevos entregables:** decodificación estricta de historial plano/v2/v3 y guardas contra pérdida de identidad; recuperación Profile Counts latest + mediciones históricas usando stores originales, no overwrite de conflictos ni degradación; respaldo manual v13 owner/account/generation + baseline antes FileReader, protección ante A-B-A y reemplazo de revisiones, confirmación explícita para viejo respaldo nominal sin owner; recaptura periódica durable aunque RAM no cambie; guardas contra contenedores vacíos; selector Vault único y gate Chromium adelantado; fixture instalador real con seis generaciones sintéticas verificadas (tres por slot) al instalar/reinstalar/desinstalar. Candidato combinado `942801c129935b6d374553418f8fdefb2c662071` incluye main `cf4544847a4c5736c88edb95e2b35a0eb5d6f8d2`. Seis commits de recuperación en esta Granada, uno adicional de gobierno integrado. **42+30 aserciones PASS** en adaptadores V8 exact source, no sustituye Node/Chromium. CI exacta al corte: 4/8 workflows SUCCESS; [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720495) in_progress; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720261) in_progress; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720294) in_progress; [IG Cleaner release documentation contract](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720220) success; [File Steward - tracked-tree audit](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720384) success; [Android Developer Edition runtime](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720319) in_progress; [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720471) success; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48316720469) success. Vault step final: [{"job":148347999770,"status":"completed","conclusion":"success"}]. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/942801c129935b6d374553418f8fdefb2c662071/docs/audits/2026-12-09-windows-local-recovery-generations.md).

Límites: Exact final combined CI and installed recovery fixture pending; preceding Chromium round-trip and 37 tests not transferable. Previous Android emulator compact screenshot failed again, exact retry was cancelled by newer candidate; final compatibility mandatory, no Android feature work. Recovery 8 MiB aggregate normalized payload cap blocks very large accounts (no silent truncation), no cross-store ACID, Focus export-only, browser readback client-reported; old manual backup still existing sequential writers (scope/preflight hardened), named unbound older backup requires matching handle + explicit confirmation; existing local owner fingerprint not independent authentication. Same-version installer fixture not previous-version actual migration, no actual CCleaner or physical owner accounts, no release. #448 sigue abierto, v120.83 estable y v120.84 retenida. Reentrada: revisar SHA combinado completo, logs de fallos y seis generaciones en instalador; converger #452 solo con gates aplicables; resolver capacidad/reinstalación previa y aceptación física Windows antes de funciones Android.

---

## Granada Windows-first — 9-dic-2026, continuación #448/#452

**58% → 58% (7/12 P0).** [#452](https://github.com/michels-lab/IG-Cleaner-Pro/pull/452) continúa, no merge ni release. Head previo `18489e49501d5f31f522751705c5c3a85a5f2e07`: 6/7 workflows SUCCESS, [Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48299944357/job/148289241828) 29 tests del actualizador y fixture Node PASS; [Android](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48299944701) compact 17/1 fallo: no frame Home enfocado/distinto tras 12 capturas; [reintento exacto](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48299944701/job/148307116842) mismo fallo, build/install OK. No relajar gate ni abrir Android funcional. Intermedio `c8a4fc1bfd93db9a777adb7fa8eb88c1bf0ebe17`: [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48305710868/job/148309460646) workflow SUCCESS, 31 tests actualizador y fixture Node PASS, incluidas nuevas regresiones de importación JSON y Focus/audit; no acreditar al head final.

Candidato final `0f49ea67077b2c7f62f7256378e178f3d710432a`: cinco commits de esta sesión, 9 archivos, +756/−46. Importación validada JSON con SHA-256/schema/scope/duplicados y adopción nativa previa a restaurar; archivo Focus export-only; auditoría y snapshots históricos mediante stores IndexedDB existentes y guardas de identidad; intención de restauración durable, reentrada explícita, bloqueo de rotación/actualizador hasta readback o abandono explícito; pérdida de respuesta final no deshace escrituras; requests acotadas; prueba real Chromium con artefacto nativo y puente local, sin red externa. **34 aserciones PASS** en adaptador V8 sobre script exacto y sintaxis de dos hooks PASS. CI exacta al corte: 2/7 workflows SUCCESS; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48307310920) in_progress; [IG Cleaner release documentation contract](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48307310793) success; [File Steward - tracked-tree audit](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48307310834) success; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48307310878) in_progress; [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48307310812) in_progress; [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48307310753) in_progress; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48307310717) in_progress. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/0f49ea67077b2c7f62f7256378e178f3d710432a/docs/audits/2026-12-09-windows-local-recovery-generations.md).

Límites: No cross-store ACID transaction: durable restore intent supports explicit retry; browser readback is client-reported, not native independent attestation. Focus evidence export-only (not runnable cohort restore). Audit and relationship snapshot IndexedDB covered in candidate, counts/measurement DB and complete workspace coverage pending. 8 MiB payload cap can block very large histories; no partial silent capture. Signed-in legacy restricted, existing local identity not independent authentication; no actual cache cleaner/reinstall or physical owner evidence. Repeated Android compositor compatibility failure not waived; no Android feature work, real account actions, release or actual data cleanup. #448 abierto; v120.83 estable y v120.84 retenida. Un PR abierto (mismo #452), no nuevas ramas funcionales. Reentrada: validar head exacto, leer fallos y reparar causa sin saltar a Android; completar Profile Counts y gates de recuperación/reinstalación/owner. No confundir anterior CI con final.

---

## Granada Windows-first — 9-dic-2026

**58% → 58% (7/12 P0).** [#450](https://github.com/michels-lab/IG-Cleaner-Pro/pull/450) + [#451](https://github.com/michels-lab/IG-Cleaner-Pro/pull/451) integrados mediante `c944f6e5575f9bc1ccaa9723b2e40d676bfa38d9`, candidato combinado `51700cc4293550c9515cefd26b205562e8ffe4de` **6/6 workflows SUCCESS**, incluido [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48292334422); #451 figura merged por ancestría. Windows-first según mandato maestro 2026-12-09; ninguna función Android nueva.

[#452](https://github.com/michels-lab/IG-Cleaner-Pro/pull/452) para #448, head `18489e49501d5f31f522751705c5c3a85a5f2e07`, 8 archivos, +543/−8. Extiende Vault y respaldo del actualizador: tres generaciones validadas por slot/owner/account, staging exclusivo, checksum y lectura posterior, guardas de datos vacíos/parciales, identidades faltantes, revisión obsoleta y claves sensibles; vista previa/exportación, restauración explícita solo de ledgers vacíos/idénticos con rollback verificable best-effort. **15/15 aserciones del script exacto en entorno V8 simulado PASS**, seis métodos Python y fixture UI Node agregados, ejecución completa pendiente. Exact CI al corte: **5/7 workflows SUCCESS**; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48299950139) success; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48299944701) in_progress; [File Steward - tracked-tree audit](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48299944383) success; [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48299944357) in_progress; [IG Cleaner release documentation contract](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48299944320) success; [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48299944351) success; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48299944396) success. No fusionar hasta pasar todos los gates. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/18489e49501d5f31f522751705c5c3a85a5f2e07/docs/audits/2026-12-09-windows-local-recovery-generations.md).

Límites: Polling 10s not synchronous durability; signed-in legacy intentionally blocked; known allowlist/credential-key guards, not independent auth or encrypted backup; refuses intentional reduction pending reconciliation; restore best-effort rollback, no full transaction or import of exported recovery, no active Focus/IndexedDB backup or installed cleanup/reinstall acceptance. No Android feature work, release, owner data cleanup or live Instagram actions. #448 sigue abierto. v120.83 estable, v120.84 retenida. #416 y cinco gates físicos pendientes. 2→1 PR abiertos. Reentrada: exact CI #452; resolver fallos si aparecen; completar protección del estado Focus/IndexedDB, restauración transaccional y round-trip del export, aceptación instalada, preservar claims. No saltar a Android.

---

## Granada GRANDE 9-dic-2026 — convergencia #449/#450/#451 y auditoría de recuperación

**58% → 58% (7/12 P0).** [#449](https://github.com/michels-lab/IG-Cleaner-Pro/pull/449) integrado `a934a456dacb83bda7e75468feb1945f69fb8514`; exact head `0da3ba7f150d40ea52ce6b6d678f1be166d4d976`, **7/7 jobs, 5/5 workflows SUCCESS**, [Profile Counts](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48289820142/job/148254022821), [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48289819781), [Android render](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48289819785). Delta previo solo reportes/documentación; protección de visitas y pausas, no cambio de límites.

[#450](https://github.com/michels-lab/IG-Cleaner-Pro/pull/450) y [#451](https://github.com/michels-lab/IG-Cleaner-Pro/pull/451) reconciliados en candidato combinado `51700cc4293550c9515cefd26b205562e8ffe4de` sobre merge #449. Se verificaron 11 blobs exactos disjuntos, ambos heads originales como padres, sin force-push. **1/6 workflows SUCCESS** al corte; [IG Cleaner Pro CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48292334481) queued; [Android About rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48292334390) queued; [Android Developer Edition runtime](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48292334483) queued; [Insta Cleaner integrated Windows app preview](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48292334422) in_progress; [Profile Counts feature tests](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48292334389) in_progress; [Desktop rendered UI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48292334541) success. No fusionar ni cerrar #451 hasta validar combinación y ancestría. La ejecución histórica Developer es un workflow existente, no nueva edición ni publicación.

[#448 auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/issues/448#issuecomment-7549641493): backup del actualizador excluye localStorage; backup HTML manual no cubre todas las bases IndexedDB y la restauración escribe ledgers secuencialmente; exportación cloud Android excluye datos locales no sincronizados. Reutilizar contratos existentes y recuperación local por owner/account_key; no se implementó #448 ni se ejecutó limpieza real. 3→2 PR abiertos; 20 issues observados al inicio (sin cierres). v120.83 estable, v120.84 retenida; #416 y cinco gates físicos siguen pendientes. Sin acción real, borrado ni nueva release. Reentrada: verificar los seis workflows del candidato exacto; si todos pasan, integrar y confirmar #451 por ancestría; después #448.

---

## Granada GRANDE 9-dic-2026 — CSV integrado, pausas durables, Focus y aislamiento Windows

**58% → 58% (7/12 P0).** [#446](https://github.com/michels-lab/IG-Cleaner-Pro/pull/446) exact head `df386f34ce5c96bd7a04ecec501df5477ca174a2`, **7/7 jobs cinco workflows SUCCESS**, [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48288139829), [Android instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48288139990), [Profile Counts](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48288139863). Integrado `2c16183644fd57429a7336d6069e102e39e21c62`; delta previo solo documentación/file governance. Protege CSV restaurado, no atribuye aceptación física.

[#449](https://github.com/michels-lab/IG-Cleaner-Pro/pull/449): protección de visitas/pausas persistidas contra JSON duplicado, mapa obsoleto y staging fijo; compara estado previo y token al publicar, mantiene límites/ritmo del propietario. Inicial [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48289142458/job/148251681866) 10/11 pacing tests, un NameError por import faltante de finish_visit; corregido y reconciliado con #446. [CI combinada](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48289820142/job/148254022821) **cinco regresiones nuevas PASS**, 350 ejecuciones de tests en job. Head `0da3ba7f150d40ea52ce6b6d678f1be166d4d976`: 2/5 workflows SUCCESS observed. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/0da3ba7f150d40ea52ce6b6d678f1be166d4d976/docs/audits/2026-12-09-pacing-journal-preservation.md).

[#450](https://github.com/michels-lab/IG-Cleaner-Pro/pull/450): ambas fuentes HTML activas ligan versión raw observada a clave/owner/profile/generation antes de guardar, eliminar, confirmar, snooze y reabrir; confirmación explícita relee bytes y scope. Import rechaza baseline obsoleto antes de alterar otras decisiones; reset explícito actualiza baseline. CI inicial [Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48289636499/job/148253383737) detectó fixture que reasignaba A→B sin leer B; corregida para exigir rechazo y carga explícita. [Segundo CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48290165901/job/148255242196) prueba diccionario y regresiones nuevas de cohortes PASS en ambos HTML; luego falla fixture standalone que inyectaba identidad después de leer. Carga explícita de scope y protección adicional de modales legacy y reapertura directa. Head `edfce181af3c7439a88f9c7064fc13a0d91969cc`: 0/6 workflows SUCCESS observed; exact-head CI pendiente, no acreditar resultados de c73b73e. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/edfce181af3c7439a88f9c7064fc13a0d91969cc/docs/audits/2026-12-09-focus-observed-cohort-fence.md).

[#451](https://github.com/michels-lab/IG-Cleaner-Pro/pull/451): diagnóstico, arranque normal y smoke comparten comprobación read-only de seis rutas UI/browser/robot, alias y hardlinks, nesting, tipo inválido; staging UI exclusivo. Cuatro regresiones nuevas, hardlink sintético y resolución simulada; no se abren cuentas reales. Head `83b98ad76cddf4145bd6a5edf5bd8932cbe82cdf`: 1/4 workflows SUCCESS observed. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/83b98ad76cddf4145bd6a5edf5bd8932cbe82cdf/docs/audits/2026-12-09-windows-isolated-path-admission.md).

1→3 PR abiertos (uno integrado, tres nuevos); 19 issues, tres líneas funcionales activas: no abrir más sin convergencia. v120.83 estable nueve activos, v120.84 retenida; #416 y cinco gates físicos siguen pendientes. Las guardas detectan cambios observables, no CAS atómico multiproceso; Focus no transacciona todos los ledgers independientes. No acción Instagram/Supabase real, nueva edición, release, migración ni borrado.

---

**Cierre de convergencia, 9-dic-2026:** [#447](https://github.com/michels-lab/IG-Cleaner-Pro/pull/447) integrado `841084db5b99b23e1a660d4d5b758fae8f574466` tras **6/6 jobs tres workflows SUCCESS** en `3f7c370662d8a28d0b7b55cd56ed4af41070f414`; [Android instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48287075516/job/148244543276) 17/17 ambos tamaños, prueba mismatchCannotActivateDifferentAccount ampliada ejecutada, cuatro capturas reales, [CI general](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48287075460) PASS. El delta previo era solo documentación/file governance; el merge no crea una nueva edición. [#446](https://github.com/michels-lab/IG-Cleaner-Pro/pull/446) conserva cinco blobs, reconciliado sin force con #447, head `df386f34ce5c96bd7a04ecec501df5477ca174a2`, exact combined CI pendiente al registro; anterior cinco regresiones PASS, frame Android fallido con reintento lanzado, Windows pendiente. No atribuir pruebas previas al nuevo head. 1→1 PR abierto (3 integrados, 3 nuevos), 19 issues; 7/12 P0 (58%), v120.83 estable/v120.84 retenida. Sin operación real, publicación ni aceptación física. Este cierre reemplaza el estado pendiente previo de #447.

## Granada GRANDE 9-dic-2026 — diarios integrados, evidencia Android, restauración CSV y preservación de sesión cifrada

**58% → 58% (7/12 P0).** [#444](https://github.com/michels-lab/IG-Cleaner-Pro/pull/444), exact head `77d1f0a9f0f7b940d6f1a02e9aeccc3dc33c4f61`: Android falló por captura Home idéntica a otra superficie; único reintento exacto [48283080797](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48283080797) PASS; todos los **7/7 jobs cinco workflows SUCCESS**, [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48283080716). Integrado `fe5c9196dd40bb3ebbe972403c79a615bb21bb6c`; delta previo exclusivamente documentación/file governance.

[#445](https://github.com/michels-lab/IG-Cleaner-Pro/pull/445): defecto de captura confirmado por duplicado, causa exacta del compositor no comprobada. Nueva transición Home→About en misma actividad, focus y frame commit, diferenciación de contenido, verificador de píxeles RGB decodificados; prueba de diferencia de metadata. CI inicial detectó literal estático antiguo en android-contract.py, corregido sin bajar gates. Exact head `a5175cbd7ffd314ea4ea048afbcea450f7d99b3c`, **7/7 jobs cuatro workflows SUCCESS**; [Android instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48285996074/job/148240699751) 17/17 ambos tamaños, cuatro capturas y nueve tests del verificador; integrado `fb1fedb7fc40ad145e77609e913f7735aba492c4`. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/fb1fedb7fc40ad145e77609e913f7735aba492c4/docs/audits/2026-12-09-android-focused-frame-evidence.md).

[#446](https://github.com/michels-lab/IG-Cleaner-Pro/pull/446): reproducido sobrescrito de CSV restaurado por diccionario obsoleto y staging fijo/clave perfil discordante. Validación de índice previo y token durante staging, temp exclusivo, commit antes de promover mapa, rechazo de schema/clave erróneos; Collector comprueba también antes de archivar/confirmar y finalizar. **8/8 Python local** (2 reproducciones anteriores + 6 regresiones), fragmentos exactos por FNV1a 43e4834b / 362e5d5b. [Cinco nuevas pruebas en CI combinada](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48287018386/job/148244319718) PASS (incluida restauración durante observación simulada). Head `829bd401933f731b93442c798199d44b2b1b91e8`, 3/5 workflows SUCCESS al registro; [auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/829bd401933f731b93442c798199d44b2b1b91e8/docs/audits/2026-12-09-profile-counts-index-drift.md). No CAS ni transacción interarchivo.

[#447](https://github.com/michels-lab/IG-Cleaner-Pro/pull/447): vault rechazaba propietario ajeno solo al leer después de sobrescribir, guardado fallido podía abandonar sesión activa. Validación antes de escritura y tras descifrado; commit comprobado y rollback best-effort, lock dentro del proceso; Add/Switch rechaza abandonar sesión si respaldo falla, Sign out conserva semántica explícita separada. Prueba instalada existente ampliada con tokens sintéticos y commit=false, verifica conservación y cero red. Head `3f7c370662d8a28d0b7b55cd56ed4af41070f414`, 1/3 workflows SUCCESS al registro; [auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/3f7c370662d8a28d0b7b55cd56ed4af41070f414/docs/audits/2026-12-09-android-vault-preserve-session.md). No afirmar runtime nuevo hasta CI exacta.

1→2 PR (dos integrados, tres nuevos, dos reconciliados pendientes); 19 issues, v120.83 estable nueve activos, v120.84 retenida, #416 y cinco P0 físicos pendientes. Sin nueva edición publicada, release, operación real Instagram/Supabase, borrado ni migración. El workflow legacy de QA Android aislado se ejecutó por triggers existentes; no constituye nueva edición. No aceptación física.

---

## Granada GRANDE 9-dic-2026 — instantáneas, re-audit Windows e integridad de diarios

**58% → 58% (7/12 P0).** [#442](https://github.com/michels-lab/IG-Cleaner-Pro/pull/442) integrado `86a54b32218004c2556af4e0e1e20d973ad93def`, exact head `82b349bbd84403332fd511c56e97ce8969b7aa49`, **7/7 jobs cinco workflows SUCCESS**, [Profile Counts](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48202445871), [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48202445666). Instantáneas validadas por cuenta, evidencia histórica no actual, rollback de admisión y Stop.

[#443](https://github.com/michels-lab/IG-Cleaner-Pro/pull/443) anterior `33a7ec0` falló [Windows re-audit](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48203007651/job/147959831155), 10 errores/23 tests por comparación mixta de metadatos de descriptor y ruta. Reparación: tokens de ruta completos, descriptor compatible con Windows, verificación de identidad/longitud tras cerrar, staging único, rechazo de cola CR incompleta. 8/8 Python local (prefijo exacto 11685 caracteres, FNV1a 86e42d29), tres regresiones repo. **7/7 jobs cinco workflows SUCCESS** en `3c11adc8a926e48b00869a87a41addcaf44449f7`, [Windows instalado y re-audit](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48281640256), [Profile Counts](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48281639999). Integrado `dcb665d8fa551d376acea1afb7229abbdb24f5c0`.

[#444](https://github.com/michels-lab/IG-Cleaner-Pro/pull/444): reproducidos JSON last-wins ocultando click_intent y staging fijo sobrescrito. Rechazo de claves duplicadas/valores no finitos/lectura inválida; staging exclusivo fsync, preservación de bytes ante fallo. 8/8 Python local (dos reproducciones previas y seis comprobaciones; fragmento 2041 caracteres FNV1a d88ca0c8); tres nuevas regresiones repo (incluida admisión ActionRobot sin iniciar worker real). Head inicial `040b223744ac1e2e040819ecce6aa2b02a9401c3`, tres blobs reconciliados sin force con #443, nuevo head `77d1f0a9f0f7b940d6f1a02e9aeccc3dc33c4f61`; CI combinada pendiente, no acreditar mezcla por runs anteriores. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/77d1f0a9f0f7b940d6f1a02e9aeccc3dc33c4f61/docs/audits/2026-12-09-action-json-evidence.md).

2→1 PR, 19 issues observados; v120.83 estable (nueve assets verificados), v120.84 retenida; #416 y cinco P0 físicos siguen pendientes. Sin nueva edición, release, acción real Instagram/Supabase, borrado ni migración. Tokens y staging no son CAS atómico multiproceso. QA física del propietario no acreditada.

---

## 2026-11-17 — Official FINAL v120.78 publication receipt and release authorization consumption

- Current stable **[v120.78](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.78)**, 2026-11-17T21:06:55Z, tag/source `1c75831c59b457171c113978a6acb282d915d71c`. Exact [governed publisher 44174641647](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/44174641647) 4/4 SUCCESS; nine public assets with GitHub SHA-256 digests and SHA256SUMS. Production-signed Android with installed/launch proof, Windows Setup installed/uninstalled, Desktop+Android Home/About screenshot checks. No RC, Developer or Authenticode claim.
- Prior owner request "op granada y release" authorized only v120.78 for subsequent physical evaluation; that authorization **consumed** in release request. Manifest moved currentStableRelease to v120.78, nextRelease v120.79 reserved **unauthorized**, full product release_hold=true and final acceptance false. [Exact published asset hashes](GRANADA_V12078_FINAL_RECEIPT_2026-11-17.md).
- The live user browser and actual Instagram APIs/actions have not been verified. [P0 #360](https://github.com/michels-lab/IG-Cleaner-Pro/issues/360) remains open for post-confirmation rebounding and A→B→A state, alongside dual-session Unfollow/Cancel real-account acceptance. Safeguard existing site origin and reviewed data via Vault backup.

## 2026-11-17 — Final stable v120.78 staged (owner-directed, exact-tag)

- Owner explicitly requested **"op granada y release"** for InstaCleaner Pro. Existing v120.77 one-time permission consumed; new release readiness exception records exact v120.78 only, while release_hold=true, owner acceptance false, open #360 and unverified real two-account Instagram actions remain unchanged.
- Version alignment: Desktop UI/About, Android stable versionCode 12078/versionName 120.78 with persistent production certificate fingerprint, release metadata and immutable published-artifact templates. Official generic governed publisher remains the only publisher. No Developer/RC.
- Publish gate: verified exact SHA CI/visual installed Android and Desktop, signed stable Android install/start, Windows integrated setup installed start/Chromium flows, SHA-256, feed. The repo's CI evidence does **not** prove the owner's real Instagram environment. Latest published remains v120.77 until official release occurs.

## 2026-11-17 — Focus 30 ghost/open-intent cohort: localStorage and visible Reviewed fail-closed

- Reported v120.77 standalone HTML: Focus 30 preview with 30 verifiable candidates; acceptance reduced the *available* counter without Chrome tabs or Reviewed dialog, then a reload restored the count. Separate Instagram account in a different browser functioned. Underlying v120.77 code set `activeFocusBatch` before durable history/storage writes; synchronous storage failure could leave an ephemeral 30-profile reservation and prevent the remaining UI. Exact client error unverified.
- PR [#366](https://github.com/michels-lab/IG-Cleaner-Pro/pull/366) merged into main as `bc75385c0d1a78e2e64124b698b2aa69b6057341`: batch persistence before secondary history; no opening/cycle progress when persistence fails; Reviewed direct links render before individual browser tab attempts; historical `unconfirmed` correctly releases only not-reviewed profiles with rollback on storage errors. Source head `91a5a8bc31577ba6de6375baf9211be50dd54dbb` passed 9/9 PR checks, including exact-head desktop/Windows/Android verification and added negative tests.
- **Release/owner boundary:** v120.77 is still official stable, v120.78 remains unshipped. No proof of user-browser localStorage quota or live Instagram success. Cross-account/review rebound P0 [#360](https://github.com/michels-lab/IG-Cleaner-Pro/issues/360) remains open. [Product incident receipt](GRANADA_FOCUS_PHANTOM_BATCH_2026-11-17.md). No external providers, migrations or secrets.

## 2026-10-20 — Release channel stable v120.54 reconciled with official publication

- [Official v120.54 stable](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.54), governed [successful publisher #39394417960](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/39394417960); release tag target `4d8962743b83bcad178c3e8cde9c057483361300`. Exact-commit Android/desktop installed/emulated visual evidence, Windows Setup install/launch/uninstall, signed production Android keystore and APK identity verification, SHA256SUMS and nine uploaded assets. User real Instagram acceptance remains unverified.
- Release request authorization consumed (`authorized:false,status:published`) with definitive run/url/source SHA. Distribution manifest current stable v120.54, next v120.55 **reserved, unpublished and unauthorized**; no automatic release on main. No new secrets/services/provider bypass or user-data migration.

## 2026-10-20 — Local Windows robot archive protocol for protected cohorts

[PR #170](https://github.com/michels-lab/IG-Cleaner-Pro/pull/170) merges local-only `/api/actions/defer-protected-batch` (explicit owner task ID + confirmation) and `/api/actions/deferred-batches` read-only scoped summaries. Saved account/task review cohorts are marked `deferred_at`, never as `approved_at`. The original journal, protected guard, Chrome session, pacing and privacy boundaries remain unchanged. No external provider, Meta API, credentials, new secrets, production migration, remote database writes or release version changes. Exact candidate-head integrated Windows installer + offline action fixture, Desktop and Android CI passed; real Instagram owner acceptance remains unverified, stable public v120.53 unaffected.

## 2026-10-20 — Windows loopback protected-batch rejection and no auto-retry

The installed Windows local-only robot HTTP bridge now uses a scoped HTTP 409 `stale_protected_batch` response, with normalized usernames/count/task, when a proposed owner-confirmed Unfollow/Cancel cohort collides with saved or UI-staged protected profiles. Browser UI mirrors only positive protections for the matching account and requires a completely new foreground approval; no automatic relationship actions, new service, cloud/provider access, cookie export, credentials, bypass or remote write were introduced. Back-end validation occurs under the existing per-robot and shared Chrome-admission locks before creating a durable review cohort or changing active worker identity. [PR #168](https://github.com/michels-lab/IG-Cleaner-Pro/pull/168) merged as `c9edb195562b1a98a6f4a865635b548a0f08b940`; five exact-head active CI workflows passed including integrated Windows Setup/installed launch; current user-installed Instagram session acceptance remains open. Stable GitHub release v120.53 is unchanged.

## 2026-10-19 — Developer twin isolation boundaries (source merged)

Windows and Android Developer Editions ship separate data/browser/storage identity rather than sharing public local sessions. Developer UI/native gates deny cloud writes while preserving real authentication, annotations remain local and owner-exported diagnostics redact credentials. Validated by PR #134 CI installed Windows/Android emulator and offline tests; live provider auth, physical phone, official signed Developer APK distribution and owner acceptance remain unverified. Stable public v120.53 unchanged.

## 2026-10-15 — Opt-in verified native Windows Setup updater

- The native updater uses GitHub public stable release metadata at a product-specific URL and checks official release SHA256SUMS. No new API tokens/secrets, Instagram access, cloud services, Supabase data mutations, update signing keys or remote privileged system changes. GET availability checks are automatic but optional downloads and Setup launch require foreground owner actions and session-only localhost capability.
- Installer checksum is checked while streaming and immediately before invocation. App UI and robot CSV/JSON/done journal snapshots are archived locally before launch; Chromium browser workspace, original Instagram ZIP, cookies and passwords are **not** included in the backup. Native Inno Setup is already designed to preserve old user data and can be cancelled. The updater reports `installer_started` rather than falsely claiming update success.
- Authenticode certificate/signature are **not configured** and the updater does not promise Windows publisher signature; SHA-256 guards integrity relative to official GitHub publication but is not a signature substitute. Owner real-machine update and physical Instagram sessions remain unvalidated.
- Work is source-level v120.47 development, no GitHub release was published.

## 2026-10-15 — Windows robot distribution: installable Setup candidate

- Declared per-user Inno Setup as the primary Windows robot distribution (existing Chrome/Playwright integrated EXE remains private installer payload, portable ZIP optional); no MS Store packaging, new external service, provider permissions or new signing secrets.
- Installer uses official product icon, complete `LICENSE.txt` (acceptance gate), user-controlled desktop shortcut, final taskbar pin guidance, Start menu/uninstaller. Persistent user workspaces under `%LOCALAPPDATA%\Michels Lab\Insta Cleaner Pro\` and original `%USERPROFILE%\.ig-cleaner-pro\` remain untouched on uninstall/upgrade.
- CI candidates perform static contract and actual signed-in-free silent installation, launch installed binary via `--healthcheck` and `--smoke-startup`, then uninstall and confirm persistent sentinel; separate rendered wizard testing, Authenticode, auto-updater and live Instagram remain **pending**. No release authorized.
- Future official Windows asset name `IG-Cleaner-Pro-Windows-Setup-v{version}.exe` must exist on same unified product release as Desktop HTML and Android APK; legacy ZIP is secondary. Update Michel's Lab master installer/distribution registries.

## 2026-10-11 — Auth email template/SMTP configuration gap (production blocker)

- Owner-reported Gmail **Confirm your email address** with link instead of expected OTP: redirect `localhost:3000` refused and `otp_expired`; Brevo fallback sender `realmichelduarte@12366255.brevosend.com` landed in Spam. Repo native/Desktop code calls `/auth/v1/otp` and expects six-digit `/verify` token, so hosted email templates must switch `{{ .ConfirmationURL }}` to `{{ .Token }}` for BOTH signup and magic-link flows.
- Prepared reproducible canonical templates, guarded management API helper (requires private token and exact project confirmation), offline CI contract and dashboard implementation guide. Sender branding **requires validated sender account/domain**; do not claim `@michelslab.dev` unless actual DNS/domain ownership and SPF/DKIM/DMARC exist.
- **Current provider status:** Supabase project `ilmztedebwdzgnlrvwxy` healthy; Auth template/SMTP settings NOT changed by our currently connected tools; no production user/data mutation. Manual provider settings or secure Management API access remains necessary, followed by two-account email OTP and deliverability acceptance. Existing release v120.41 remains published, no v120.42 authorization.

## 2026-10-11 — RLS runner setup failure and deterministic CLI pin

- Documentation/manifest closeout PR #71 encountered an upstream GitHub API rate-limit error in `supabase/setup-cli@v1` while resolving `version: latest` before database initialization or tests. To avoid the unversioned endpoint, pin to verified official stable CLI `2.120.0` (released 2026-10-06). No production Supabase auth, RLS data or schema changed. Full PR validation must rerun on updated commit before merge.

## 2026-10-11 — v120.41 stable publishing evidence

- Release `v120.41` published as a normal stable GitHub release at `1f711badcbc902e61beb7e382a49fe55f87fe9a1` via workflow 38125964658 (SUCCESS). Existing owner/RLS and export privacy boundaries unchanged; no live database migrations or user-data transformations. Signed Android APK verified with original long-lived certificate; self-contained Desktop HTML and optional ZIP uploaded alongside SHA256 checksums. Main-commit Android emulator and Chromium screenshot evidence verified by shared gate; physical Samsung/real credentials not tested.
- Consumed authorization and advanced manifest current stable v120.41 / next v120.42. This is release governance reconciliation, not an additional publication.

## 2026-10-11 — Candidate upgrade of cross-app UI evidence gate

- Public stable is v120.40; no new release is authorized by this QA work. The platform-specific emulator/Chromium Home+About evidence is retained and is now additionally checked by Michel's Lab's canonical `visual_release_gate.py` using source/real artifact SHA-256 and two viewports.
- Desktop screenshots will be taken from the self-contained distributable HTML (not the unbundled source). Android emulator screenshots remain bound to its installed debug APK; production signed APK, real Samsung and post-release owner review are distinct evidence levels.
- This is implementation in a branch pending exact-head CI; new tests and release workflow checks are designed to fail closed without image/manifest evidence.

## Updated production state — v120.39 (2026-10-10 Mexico)

- Current published stable: **v120.39**, signed Android APK and Desktop standalone HTML + ZIP. Next authorized target in the governed manifest: **v120.40** (not authorized yet).
- Existing source v120.38 data remains at `legacy` (unchanged tables); the additive seven-table owner+Instagram scoped RLS migration is live in project `ig-cleaner-sync`. Exact-candidate CI passed **60** behavioral RLS tests, and governed release run `38112617481` verified the real production signing certificate and normal stable assets. Original export ZIP/JSON/HTML stays local.
- Release request consumed after verified publication, with no manual prepublication approval gate; user's actual Samsung and two-account authenticated cloud roundtrip are tracked separately in issue #24. The below audit captures historical 2026-10-07 and prepublication findings (including old version labels) and is retained for evidence.

# IG Cleaner Pro — Infrastructure & Privacy Audit

Last reviewed: **2026-10-07**

## Current architecture

- Local-first Instagram export processing.
- Optional authenticated Supabase synchronization for normalized app state.
- Desktop + Android share the same synchronized relationship/review domain.
- Stable v120.34 is published with persistent Android production signing.
- v120.35 is the active development target.

The original Instagram ZIP/JSON/HTML export is not uploaded as a cloud backup.

## Synchronized Supabase domain

Project: `ig-cleaner-sync`

Tables:
- `devices`
- `audit_events`
- `focus_batches`
- `focus_batch_items`
- `profile_state`
- `list_snapshots`
- `workspace_state`

All seven public tables have Row Level Security enabled.

The live policies constrain CRUD operations to the authenticated owner with `(select auth.uid()) = user_id`. Policies are explicitly scoped `TO authenticated`. The repository schema remains the declarative source used by local CI.

## Automated RLS evidence

v120.35 adds:
- `supabase/tests/rls_isolation.sql`
- `tests/rls-contract.py`
- CI job **Supabase RLS isolation**

The pgTAP suite contains 35 behavioral assertions across all seven tables:
- RLS enabled;
- cross-user SELECT isolation;
- cross-user UPDATE denial;
- cross-user DELETE denial;
- own-user INSERT allowed.

CI boots a local Supabase stack, applies `supabase/schema.sql`, then runs the suite with `supabase test db`.

A separate rollback-only transactional test against the live project seeded two users across all seven synchronized tables. Under user 2's authenticated JWT subject, each seeded table exposed only user 2's row; attempts to UPDATE or DELETE user 1's rows affected 0 rows on all seven tables; an own-user INSERT succeeded. The entire test transaction was rolled back.

Current Supabase advisor state on 2026-10-07:
- no RLS exposure finding was returned;
- the prior **28 Auth RLS Initialization Plan** performance warnings were eliminated by the v120.35 policy migration;
- one informational unused-index notice remains for `audit_events_user_device_idx`;
- one unrelated security warning remains: **Leaked Password Protection Disabled** in Supabase Auth. This is an Auth-hardening setting, not an RLS failure.

## Privacy controls

v120.35 adds centralized synchronized-data controls to both clients.

Desktop:
- Exportar datos de nube
- Borrar datos de nube

Android:
- Export synchronized cloud data
- Delete synchronized cloud data

Export reads all RLS-visible rows from the seven synchronized tables and writes `ig-cleaner-cloud-export-v1` JSON.

Delete removes the current authenticated user's synchronized rows in foreign-key-safe order and then signs out. It does not remove the original Instagram export or independent local Vault/file backups.

## Android production signing

Stable package:
- `com.michelslab.igcleaner`

Persistent signer:
- alias `ig-cleaner-pro`
- SHA-256 `99C1DD7B0ED32B758AFAD253A774D85DC7A4481990342B5D09B54B9DCCA84F33`
- valid through 9999-12-31

Private keystore/password material is never committed. GitHub Actions secrets supply signing material to ephemeral release runners.

v120.35 Android identity:
- versionCode 12035
- versionName 120.35

## Release infrastructure

Current published stable: **v120.34**  
Next target: **v120.35**

v120.34's version-specific publisher is a retired non-publishing stub.

Future stable releases use:
- `.github/workflows/release.yml`
- dynamic version/tag authorization from `.michelslab/release-request.json`
- artifact templates from `release/distribution-manifest.json`
- the same persistent Android signing identity.

The generic publisher still requires explicit release authorization and never treats a normal merge to `main` as permission to publish.

## Remaining evidence / work

Repository-side items from the prior audit are implemented in the v120.35 candidate:
- generic stable publisher — implemented;
- automated cross-user RLS tests — implemented;
- centralized cloud export/delete controls — implemented.

Still outstanding:
1. Full CI must pass on the v120.35 PR before merge.
2. Real-device validation of the new Android privacy controls and normal v120.35 app behavior.
3. The Supabase Auth warning for leaked-password protection may be hardened separately if desired.
4. v120.35 must not be published until explicit user release authorization.

Canonical privacy reference: `docs/PRIVACY.md`.

## 2026-10-09 — Planned multi-Instagram data isolation (PR #50, unreleased)

The former synced dataset is keyed only to IG Cleaner Auth user, so multiple Instagram exports could overwrite `list_snapshots(user_id,list_name)`, `profile_state(user_id,username,module)` and Focus/audit histories. An **additive** schema defines a registry `instagram_accounts(user_id,account_key,username)` plus separately keyed scoped tables for six user-data domains. Original seven tables remain fully intact and accessible to stable v120.38. `legacy` maps to that previous dataset without copying it. New profile rows have unique `(user_id,account_key,...)` keys, registered-owner FK and RLS. All-account privacy export/delete must include the new tables.

Implementation is in PR #50 and `supabase/migrations/20261009_multi_instagram_workspaces.sql`; tests define 60 pgTAP behavioral assertions plus Desktop and Android namespace checks. **This is not evidence of production deploy, user ZIP or real account synchronization.** Do not apply to live Supabase or publish until the candidate passes all tests. Detailed migration contract: [MULTI_INSTAGRAM_WORKSPACES.md](MULTI_INSTAGRAM_WORKSPACES.md).

## 2026-10-10 — Production multi-Instagram migration applied, legacy rows preserved

- Migration `supabase/migrations/20261009_multi_instagram_workspaces.sql` deployed to project `ig-cleaner-sync` as `multi_instagram_workspace_isolation_v1` after green exact-head CI (60 pgTAP assertions), Android emulator and Desktop browser tests.
- Live post-deployment read-only verification: `public.list_snapshots` still has **3 rows** (3 before), `instagram_accounts` and new scoped `instagram_list_snapshots` empty until user adds profiles, all **7 new tables** RLS enabled and **7 composite primary keys** exist.
- Database changes additive only; no legacy table mutation. Application code merged via PR #50; not yet delivered in a stable release. Preserve currently installed v120.38 behavior and user data; next release requires explicit consent.
