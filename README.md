**Cierre de convergencia (misma Granada, 8-dic-2026):** [#438](https://github.com/michels-lab/IG-Cleaner-Pro/pull/438) integrado `b6b92a3eea86261d489c55135760c5b8cf394915` tras **9/9 jobs seis workflows SUCCESS** en `84a19a5941d8aed959cd14d6438a05729725b373`, [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48195862850) y [Chromium real](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48195862817/job/147935351118) PASS. [#439](https://github.com/michels-lab/IG-Cleaner-Pro/pull/439) reconciliado sin force preservando tres blobs, head `35b13d63c97f1a9092ecc279c9cf200e54c2cd46`, [CI combinada](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48197185640) pendiente. [#440](https://github.com/michels-lab/IG-Cleaner-Pro/pull/440) cinco blobs preservados sobre #438, anterior Android build y RLS PASS; [contrato estático](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48196784613/job/147938554560) falló por expectativa histórica 15 pruebas; nueva suite exige 17, se corrige aserción y se exigen ambos métodos nuevos, sin quitar gate. Head final `2b6a1371ae999f0458388906c616fcb51ce6501d`, exact combined CI pendiente. **2→2 PR, dos integrados, dos nuevos/reconciliados**, 19→19 issues; 7/12 P0, release hold intacto. No aceptación física ni release. Este cierre sustituye los estados pendientes anteriores de #438.

## Granada GRANDE 8-dic-2026 — integración Profile Counts, aislamiento de transferencias y transporte Android

**58% → 58% (7/12 P0).** [#437](https://github.com/michels-lab/IG-Cleaner-Pro/pull/437) integrado `1ed6335f57e304f0c4598d6380971b15295bb2b4` tras **7/7 jobs de cinco workflows SUCCESS** en `1767d7e3265b39fafe7d5b4610a9c667060ecd2b`, incluyendo [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48192565939). Delta previo únicamente documentación/file governance.

[#438](https://github.com/michels-lab/IG-Cleaner-Pro/pull/438) anterior seis workflows SUCCESS, incluida regresión real IndexedDB. Reconciliado con #437, seis blobs preservados sin force, nuevo head `84a19a5941d8aed959cd14d6438a05729725b373`; **5/6 workflows combinados SUCCESS**. [Chromium real](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48195862817/job/147935351118) PASS: aborto atómico ante conflicto, replay idempotente, recarga con historial desconocido; [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48195862850) pendiente. No se acredita combinación por CI anterior.

[#439](https://github.com/michels-lab/IG-Cleaner-Pro/pull/439) `1657c96f80e1baf222cefa0348a6f88c8a1ab11b`: defecto reproducido en método Python aislado: begin_import de B reemplazaba transferencia de A. Staging separado por owner/account exactos, token ASCII válido, consumo exclusivo de scope tras admisión; ocho scopes pendientes máximo sin expulsión de otros, reinicio explícito del mismo scope conserva semántica previa. [122/122 pruebas Python](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48196142912/job/147936327308) PASS, incluidas dos regresiones nuevas; CI general, Desktop render y Android About SUCCESS, Windows pendiente (4/5). Sin cambios a navegación, ritmo, verificación o acciones Instagram; staging sigue efímero. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/1657c96f80e1baf222cefa0348a6f88c8a1ab11b/docs/audits/2026-12-08-profile-counts-staged-scope.md).

[#440](https://github.com/michels-lab/IG-Cleaner-Pro/pull/440) `9021b6e968ccbcaabe30eaf4839e2611f231135f`: ruta REST y bearer antes dependían de estado mutable y 401/403 podía reintentar usando otra identidad. Captura owner/profile/epoch, scope antes de ruta/payload, token congelado, renovación solo mismo contexto, rechazo de respuesta tardía A-B-A y copia de JSON upsert sin mutar caller. Dos pruebas offline Android con transporte inyectado sin red; gate público actualizado de 15 a 17 pruebas obligatorias en ambos tamaños; comprobación estructural PASS, [Android instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48196784660) y CI exacta pendientes. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/9021b6e968ccbcaabe30eaf4839e2611f231135f/docs/audits/2026-12-08-android-request-scope.md). No transacción multi-request ni cancelación de operación ya enviada ni protección entre instancias separadas de SyncApi.

2→3 PR (1 integrado, 1 reconciliado, 2 nuevos), 19→19 issues, sin claims ajenos observados. Máximo tres líneas activas: no abrir cuarto frente. [v120.83 estable](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83) nueve activos; v120.84 retenida, cinco hitos físicos y #416 pendientes. Workflow histórico Developer se dispara automáticamente; no se crea ni publica otra edición. Sin operaciones reales sobre Instagram/Supabase ni release.

---

## Granada GRANDE 8-dic-2026 — auditoría recuperable integrada y protección de evidencia durable

**58% → 58% (7/12 P0).** [#436](https://github.com/michels-lab/IG-Cleaner-Pro/pull/436) integrado `6260e24f13da30ea0d3096264007a631ac540a8a` tras **9/9 jobs, seis workflows SUCCESS** en `20f53157ec4362ef966206d3aff9e227d9301a63`, incluidos [Chromium](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48190293461), [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48190293391), CI general, Android y Profile Counts. Delta previo de main exclusivamente documentación/file governance.

[#437](https://github.com/michels-lab/IG-Cleaner-Pro/pull/437) anterior 7/7 jobs de cinco workflows PASS. Reconciliado con #436 preservando sus tres blobs, sin force; candidato `1767d7e3265b39fafe7d5b4610a9c667060ecd2b`: [Profile Counts](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48192566007), [CI general](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48192565959), Desktop render y Android About SUCCESS; [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48192565939) pendiente (4/5 combinados). No se usa CI anterior para certificar combinación.

[#438](https://github.com/michels-lab/IG-Cleaner-Pro/pull/438) candidato `8662e16a68742c9624151a7117369dfd209463e8`: reproducida admisión de ID contradictorio IndexedDB/fallback en fuente anterior (ready=true). Rechaza contradicciones antes de reconciliar, comprueba ID en transacción IndexedDB, aborta lote completo sin degradar a fallback, replay exacto idempotente; preflight y readback fallback, estado UI desconocido si no hay scope listo. **77+68 aserciones V8 PASS** con adaptadores sintéticos; nueva regresión Chromium del HTML empaquetado/IndexedDB real conectada al workflow, CI exacta pendiente. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/8662e16a68742c9624151a7117369dfd209463e8/docs/audits/2026-12-08-audit-durable-identity-conflicts.md). No lock atómico entre IndexedDB/localStorage de varias ventanas, ni migración Web legacy, ni rework cloud. Ningún dato real modificado.

2→2 PR (1 integrado, 1 reconciliado, 1 nuevo), 19→19 issues, sin claims ajenos observados. [v120.83 estable](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83) nueve assets; v120.84 retenida. #416 y cinco hitos físicos pendientes, sin release ni acciones reales Instagram.

---

**Actualización de evidencia exacta de los candidatos:** [#436 Chromium](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48190293461/job/147916080645) PASS, incluido selector con startup sync, cambio de cuenta y veto tardío; CI general y Profile Counts PASS (3/6 workflows). [#437 Python](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48190344895/job/147916208838) PASS **120/120**, incluyendo las cinco nuevas regresiones; CI general y Desktop render PASS (3/5). Instalación/runtime restantes pendientes. No cambia la certificación física (7/12).

## Granada GRANDE 8-dic-2026 — Historial y actualizador integrados; recuperación audit y admisión Profile Counts

**58% → 58% (7/12 P0).** [#434](https://github.com/michels-lab/IG-Cleaner-Pro/pull/434) integrado `5aa19c165119abac62f8726ce9a9db2096b15bd9` tras **9/9 jobs seis workflows** en `b450e8b04285f2e770706ac935093bde016b22f9`. [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48185570549) PASS, Android público/Developer, render real y CI general [job 147899579381](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48185570607/job/147899579381) con paginación 4017 y persistencia audit PASS. [#435](https://github.com/michels-lab/IG-Cleaner-Pro/pull/435) conservados tres blobs y reconciliado con #434; integrado `1dae462f021593c3cfaa12942f54fb4e7a68a03d` tras **6/6 jobs cuatro workflows** en `c468eeabd9aed1b54611386f63dbdb9c66c496b6`, [23/23 updater Python](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48188512189/job/147909844755) y [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48188512188) PASS. No prueba física del upgrade ni publicación.

[#436](https://github.com/michels-lab/IG-Cleaner-Pro/pull/436) candidato `20f53157ec4362ef966206d3aff9e227d9301a63`: no perder/sustituir tanda activa ante escritura denegada, recuperación corrupta sin reset, serialización start/reopen/complete/cancel, scope A-B-A y readback, intención de apertura no visita verificada, excluye propio perfil conocido, finalización durable con IDs estables y recuperación de recibos legacy parciales, evita sobreescribir IDs históricos contradictorios, selección unconfirmed sin truncar a 1000. **68+53 aserciones V8 PASS**, negativo real en adaptador anterior: cuatro aperturas sintéticas con escritura denegada y aceptación de identidad contradictoria. [CI Node inicial](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48189394525/job/147912925168) PASS. [Render inicial](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48189394561/job/147912924863) falló por sync_busy entre poll y click; mantuvo selector y owner, no alcanzó segundo guard. Fixture corregido para click DOM en misma tarea que readiness, sin desactivar gates; seis blobs reconciliados contra #435, [CI combinada](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48190293384) pendiente. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/20f53157ec4362ef966206d3aff9e227d9301a63/docs/audits/2026-12-08-audit-session-recovery.md). No lock atómico multiventana del mismo origen, migración Web legacy ni rework completo de conflictos DB/fallback/cloud.

[#437](https://github.com/michels-lab/IG-Cleaner-Pro/pull/437) candidato `0ff7acb03f521cd769b8688ed2011c9bebd1eb68`: admission transaccional read-only Profile Counts, validar candidato y leer evidencia antes de mutar owner, recuperar estado/flags e importación staged si falla worker o disco, protección de tanda pausada frente a carga/reanudación ajena, Continue interno con locks, rechazo delimitador NUL ambiguo y offset bool. Cinco métodos de regresión añadidos; [CI offline](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48190344895), [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48190344905) pendientes. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/0ff7acb03f521cd769b8688ed2011c9bebd1eb68/docs/audits/2026-12-08-profile-counts-admission.md). No cambio a pacing, verificación o interacción Instagram; no rediseño de autenticación manual legacy ni staging múltiple.

2→2 PR (dos integrados, dos nuevos), 19→19 issues, claims activos ninguno. Estable [v120.83](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83) nueve activos, v120.84 retenida. Cinco hitos físicos y #416 pendientes. No datos reales, no acciones sobre cuentas y no release.

---

## Granada GRANDE 8-dic-2026 — Android integrado y respaldo Windows consistente

**58% → 58% (7/12 P0).** [#432](https://github.com/michels-lab/IG-Cleaner-Pro/pull/432) integrado `626ba8306c8e327a606fb5800657fd0bb801d192` tras **7/7 jobs de cuatro workflows** en `309bcd4cc719350b4765b70512c8edd9a09668a4`. [Android público instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48184344141/job/147895313544) OK (15 tests) en ambos tamaños (dos pruebas Developer no aplican al público); [Developer instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48184344149/job/147895314412) OK (2 tests), coexistencia public/Developer, WebView real. Maven Central 429 previo superado; CI general y render Desktop SUCCESS. Protecciones de almacenamiento owner/profile, selección legacy explícita, validación par de tokens/owner y callback WebView integradas; datos históricos no borrados.

[#434](https://github.com/michels-lab/IG-Cleaner-Pro/pull/434) anterior `01121cb4e04bc32e37606478b68ccdeb49bf13a2` **6/6 workflows SUCCESS**, incluyendo [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48184278046). Reconciliado conservando seis blobs contra Android integrado, nuevo candidato `b450e8b04285f2e770706ac935093bde016b22f9`. [CI general](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48185570607), Desktop render y Profile Counts SUCCESS; otros 3 workflows en progreso. No contar anterior verde como aceptación del combinado.

[#435](https://github.com/michels-lab/IG-Cleaner-Pro/pull/435) candidato `f57fb1ae745799212a6c5584b52fcad44429c382`: corrige respaldo de actualización que aceptaba inventario incoherente durante copias; fingerprints stat de archivos antes/después y verificación del inventario final, scratch exclusivo, poda de reparse/junctions antes de recorrer, validación de rutas ambiguas Windows y JSON duplicado, flags explícitos de estabilidad y consistencia digest oficial vs SHA256SUMS. Cuatro regresiones nuevas de feed, aliases, cambios durante backup y poda reparse; [auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f57fb1ae745799212a6c5584b52fcad44429c382/docs/audits/2026-12-08-windows-restore-consistency.md) · [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48185922924) aún no concluida. No filesystem snapshot ni defensa contra proceso local hostil, no extracción/restore, sin datos reales ni cookies, no lanzamiento de Setup real.

2→2 PR (uno integrado, uno reconciliado, uno nuevo), 19→19 issues. Estable [v120.83](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83) nueve assets, v120.84 retenida. Cinco hitos físicos y #416 pendientes, sin publicación, sin acciones Instagram.

---

## Granada GRANDE 8-dic-2026 — Focus y Profile Counts integrados, sesiones Android y auditoría durable

**58% → 58% (7/12 P0).** [#429](https://github.com/michels-lab/IG-Cleaner-Pro/pull/429) integrado `d338f26b0cf653d9b426096db5c8e574ca7b8739`, candidato `2af0259664b990f46c9dbad6459b0de14e5d1cb6`, **9/9 jobs de seis workflows**; [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48179984271) 33 pasos. Delta premerge exclusivamente docs/file governance. [#431](https://github.com/michels-lab/IG-Cleaner-Pro/pull/431) reconciliado preservando los tres blobs de historial contra #429, integrado `7beca56006d6e2cfcae698950512f13e75a8e2fb`, candidato `162948b32b5ea4a1000a2795034a0c2819eb7606`, **7/7 jobs en cinco workflows**. [Re-audit](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48182048557/job/147887316350) 17/17 PASS, manifiestos corruptos, cola truncada y offsets extremos; [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48182048589) PASS.

[#432](https://github.com/michels-lab/IG-Cleaner-Pro/pull/432) [CI inicial](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48181044765/job/147883762024) falló en regex obsoleta de prohibición de borrado legacy, el guard reforzado se mantiene, y [emulador inicial](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48181045007/job/147883761958) 14/14 ambos tamaños. Reparación `66980d457b7e3fe585adcf47c6b71025bcf8e5f0`. Nuevas protecciones: `a43380fe1d70a3b510ac784b8b4ea2de595e9d06` exige identidad esperada y par completo antes de modificar sesión nativa (OTP/password/refresh/bridge), no usa refresh de otro owner; `cbe1833c0c1c4f5dcd9e00c3bd48f23c36b6c8f4` descarta callbacks de WebView antigua por origen/época y añade fixture sintético de respuestas incompletas/ajenas. Candidato `570772ac29874ad46402b72ce381b88c02fa5cce` [CI general](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48182820182) y render Desktop PASS, [Android instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48182820173/job/147890036858) OK (15 tests) compacto y amplio; dos pruebas exclusivas Developer no aplican al flavor público. [Developer](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48182820160/job/147890010509) falló ANTES de instrumentación por Maven Central 429 JUnit/Hamcrest. Reconciliado con #431, nueve blobs exactos, candidato `309bcd4cc719350b4765b70512c8edd9a09668a4` [CI nueva](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48184344176) en cola. No se rebaja el gate. Cache vieja sin owner verificable se conserva, puede requerir selección y restore online.

[#434](https://github.com/michels-lab/IG-Cleaner-Pro/pull/434) candidato `01121cb4e04bc32e37606478b68ccdeb49bf13a2`: writer de auditoría persiste antes de contadores/sync, serializa eventos/import/merge, rechaza IDs duplicados/fechas inválidas, no borra fallback malformado, reconcilia DB+fallback sin perder filas, decisión cambiada y Reviewed en una transacción, guard A-B-A de paginación y confirmación durable, exportación solo de scope actual. **45+108 aserciones V8 PASS** sobre blobs exactos con adaptadores sintéticos, no navegador instalado. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/01121cb4e04bc32e37606478b68ccdeb49bf13a2/docs/audits/2026-12-08-audit-durable-history.md) · [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48184278057) en cola. No se migra namespace Web legacy ni se afirma rework completo de sesiones de auditoría. 

PR abiertos 3→2, dos integrados, uno reparado/reconciliado y uno nuevo; #433 Sources v2.1 documental concurrente no es avance funcional de esta campaña. Issues 19→19. Estable [v120.83](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83) nueve activos, v120.84 retenida. Cinco hitos físicos y #416 pendientes, sin publicación, sin datos o cuentas Instagram reales modificados.

---

## Granada GRANDE 8-dic-2026 — convergencia de auditoría y aislamiento nativo Android

**58% → 58% (7/12 P0).** [#428](https://github.com/michels-lab/IG-Cleaner-Pro/pull/428) integrado en `bb96fb060e9d72f39227af841b6d3593aed383fa` tras 6/6 jobs de cuatro workflows exactos del candidato `6c8a0ae8b0b7a34adba9567b1349857a42e22d64`; [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48177574529/job/147871581430) 33 pasos y Android/HTML/RLS SUCCESS. Delta de main previo exclusivamente documentación/file governance.

[#429](https://github.com/michels-lab/IG-Cleaner-Pro/pull/429) anterior 5/6 workflows PASS, [#431](https://github.com/michels-lab/IG-Cleaner-Pro/pull/431) anterior 4/5 PASS, incluidos contratos offline Profile Counts y CI general. Siete blobs candidatos conservados y reconciliados sin force ni solapamiento sobre #428: Focus `2af0259664b990f46c9dbad6459b0de14e5d1cb6` [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48179984281), re-audit `cb3d0ca08ffc9e810b8f0f1c05f9c925aa883a3c` [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48180005665). CI combinado 2/6 y 1/5 workflows PASS respectivamente al corte; no merge aún.

[#432](https://github.com/michels-lab/IG-Cleaner-Pro/pull/432), candidato `1914294d2c4d44ac4cb8c1209f8b4b7542c81aaf`: corregida colisión reproducible de hash Java de 32 bits en selección y caché nativa Android. Namespace SHA-256 del owner + account_key exacto, parse de caché transaccional, confirmación de selección antigua sin atribuir bytes históricos a otro owner, guardas de scope/época para diálogos y resumen. **15/15 escenarios JDK PASS** sobre blob exacto verificado por git hash-object. Nueva prueba Android instalada de dos correos sintéticos con hash antiguo idéntico, A-B-A y bytes históricos intactos; suite 13→14. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/1914294d2c4d44ac4cb8c1209f8b4b7542c81aaf/docs/audits/2026-12-08-android-native-owner-storage.md) · [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48181044765) y [emulador](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48181045007) en cola. Decisión conservadora: la caché antigua sin procedencia queda intacta pero no se muestra automáticamente; puede requerir re-selección y restauración online. No prueba física ni modificación de datos reales.

3→3 PR (1 integrado, 1 nuevo, 2 reconciliados), 19→19 issues. Estable oficial [v120.83](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83) verificada mediante releases/latest, nueve activos; v120.84 retenida. Cinco hitos físicos y #416 pendientes, sin publicación, sin acciones Instagram.

---

## Granada GRANDE 8-dic-2026 — exportación Android integrada y persistencia Focus

**58% → 58% (7/12 P0).** [#427](https://github.com/michels-lab/IG-Cleaner-Pro/pull/427) integrado en `3213b556c13f47bc25fc2e3f36fd6844a37af840` tras **4/4 workflows exactos SUCCESS** del candidato `4ac38cb852be8c64697b451d2b83303a1bf2b581`, CI general 3/3 jobs. [Emulador instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48174884096/job/147862192497) registró **OK (13 tests)** en ambos viewports, incluyendo NativeExportTest (dos nombres duplicados, bytes exactos, IS_PENDING y limpieza de fallos). El fallo previo de nombre idéntico queda reproducido y corregido en el emulador, no en el dispositivo físico del propietario. Respaldos y confirmaciones nativas owner/profile/epoch también integrados.

[#428](https://github.com/michels-lab/IG-Cleaner-Pro/pull/428): [CI previo](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48175232896/job/147863386884) 17/18 auditoría; el decoder admitió JSON profundo y lo clasificó como INVALID_ACTION_RECORD. Se añade límite explícito de profundidad 64, independiente del intérprete; aserción negativa conservada. Se reconcilia con #427 preservando tres blobs exactos de auditoría sin solapamiento. Candidato `6c8a0ae8b0b7a34adba9567b1349857a42e22d64`, CI combinado pendiente.

[#429](https://github.com/michels-lab/IG-Cleaner-Pro/pull/429), P0 #371/#360: Desktop y standalone rechazan formatos futuros desconocidos, filas malformadas, usernames inválidos o duplicados case-insensitive; no sobrescriben evidencia previa. Android empaqueta la fuente Desktop, no el espejo histórico. La capa Desktop audit persistía un ID de tanda en una segunda escritura y emitía batch_opened incluso si la primera fallaba; el ID entra en la primera escritura y solo se emite el evento tras éxito. Confirmación Focus, checkbox y selección múltiple comparan metadata antes/después sin temporizador; una fecha antigua sin cambio no acredita Reviewed, y un cierre fallido no acredita batch_completed aunque se haya guardado la decisión. Tests ampliados del fixture existente: siete formas malformadas, bytes A/B y revisiones previas, fallo de guardado sin evento, exactamente una escritura de identidad, cancelación/cleanup fallido/mismo timestamp/selección repetida/retiro. Candidato `328da49e865c004a360d57fb5c4915231848b0f8`; [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48177425024) pendiente. No se afirma ejecución local de JS ni validación física. El writer de auditoría de bajo nivel requiere revisión separada de su persistencia y scope; no se afirma que toda la auditoría esté resuelta.

PR abiertos 2→2; uno integrado, uno reparado y reconciliado, uno nuevo P0. 19→19 incidencias. Estable [v120.83](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83), nueve activos; v120.84 retenida. No operaciones Instagram reales, borrados, ni publicación.

---

## Granada GRANDE 8-dic-2026 — Focus Android integrado, exportación real y evidencia Windows

**58% → 58% (7/12 P0).** [#426](https://github.com/michels-lab/IG-Cleaner-Pro/pull/426) integrado en `5b764ec3db83ba8fbc11b4f82ca6b6b440b0a818` tras **4/4 workflows exactos SUCCESS** de `0e8334b03fb8b2c127940ac8a33c493928700344`, incluido Android instalado. Delta previo de main exclusivamente documental/file governance. Fechas y procedencia de Focus, cobertura y revisiones no verificables ya convergidas en fuente.

[#427](https://github.com/michels-lab/IG-Cleaner-Pro/pull/427): [fallo real de emulador](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48173556936/job/147857509988) en nombres duplicados; el candidato consultaba DISPLAY_NAME antes de publicar la fila MediaStore. Se mueve la consulta después de IS_PENDING=0 y se exige nombre no vacío y estado publicado; fixture de bytes duplicados y cleanup intacto. CI general anterior 3/3 SUCCESS, Desktop y Developer SUCCESS, About FAIL. Candidato `4ac38cb852be8c64697b451d2b83303a1bf2b581` reconcilia #426 y conserva ambos contratos estáticos (Focus en inglés + 13 tests instalados + guardas de exportación/cuenta). [CI combinado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48174884136) pendiente, Desktop render SUCCESS.

[#428](https://github.com/michels-lab/IG-Cleaner-Pro/pull/428) independiente: auditoría Windows de solo lectura, normalización de identidad y conflicto de mayúsculas, rechazo de claves JSON duplicadas y lectura acotada, alerta de cohortes por scope en vez de global, validación de evidencia histórica y reevaluaciones del lote (identidad, estado, fecha y read_only), degradación segura ante JSON profundo o fechas fuera de rango. Seis regresiones negativas añadidas al suite existente. Candidato `1aa39c5cfa70c637c07a862c926138d4780f0871`; CI exacto pendiente, no se declara ejecución Python local. No se modifican diarios reales, no se amplían acciones ni reintentos de robots.

PR abiertos 2→2 (1 integrado, 1 nuevo, 1 reparado), 19→19 issues. Estable [v120.83](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83) 9 activos. v120.84 retenida; cinco hitos físicos y #416 pendientes. No publicación ni aceptación física.

---

## Granada GRANDE 8-dic-2026 — diagnóstico Windows integrado y protección nativa de cuentas Android

**58% → 58% (7/12 P0).** [#425](https://github.com/michels-lab/IG-Cleaner-Pro/pull/425) fusionado en `52b16d0df708ebb489b8f1182afae03261265a57` tras **4/4 workflows exactos SUCCESS** de `036134421bd1c260ed1ab58ef6897045ac6e1e3a`, incluido [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48171004414). Delta de main previo al merge exclusivamente documentación/file governance.

[#426](https://github.com/michels-lab/IG-Cleaner-Pro/pull/426): [CI fallido](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48171068006/job/147848880521) por aserción obsoleta `Lo seguiste:` en el contrato estático de Focus; las otras tres ejecuciones y build Android PASS. Se actualizaron expectativas de presentación y se reforzaron aserciones de fechas congeladas, evidencia de diferentes snapshots, timestamps no verificables y cobertura desconocida; los cuatro blobs funcionales previos se conservaron. Candidato reconciliado sobre #425 `0e8334b03fb8b2c127940ac8a33c493928700344`; [CI exacto](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48173021949) pendiente.

[#427](https://github.com/michels-lab/IG-Cleaner-Pro/pull/427) ampliado sin nueva rama: prueba instrumentada de exportación real con dos payloads binarios y nombres duplicados, filas MediaStore publicadas y pendientes, rechazo de payload nulo y cleanup de fixtures UUID; suite instalada 12→13 sin quitar pruebas existentes. Corregida además la aserción antigua de Confirm Double Check. Se añadió contexto inmutable de propietario/perfil/época independiente de refresh para respaldos de perfil y globales, confirmaciones y operaciones existentes de borrado; se verifica en cada página, antes de publicar, al mostrar callbacks y antes de mutar. **8/8 escenarios JDK PASS** sobre blobs exactos comparados con git hash-object. Candidato `e27a8f4eac7fd7e1bd78c04155efa3bf7cd5599a`, [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48173557011) y emulador pendientes. No acceso/borrado de datos reales ni acciones Instagram. Próxima integración debe combinar las aserciones compartidas de android-contract.py.

PR abiertos 3→2, 1 integrado, 2 ampliados/corregidos; sin nuevas ramas. Estable oficial [v120.83](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83), 9 assets; v120.84 retenida, cinco hitos físicos P0 y #416 pendientes. No publicación.

---

## Granada 8-dic-2026 — Android: exportaciones transaccionales y continuidad de integración

**58% → 58% (7/12 P0).** [#427](https://github.com/michels-lab/IG-Cleaner-Pro/pull/427) abierto con código candidato `a1f6642ddd87e5dad2b179a905d39e5f4e01305d`: backups de perfil, datos de nube y exportaciones WebView se publican únicamente tras escritura, flush, close y publicación; MediaStore con IS_PENDING en API 29+, temporal hermano en API 26–28, sin reemplazar exportaciones anteriores. Se intenta limpiar fallos sin ocultar la excepción original. Corrección de etiquetas nativas de cuenta, Double Check, auditoría y exportación, sin reescribir los códigos ni etiquetas históricas guardadas. **9/9 escenarios JDK PASS** ejecutados localmente con los dos blobs exactos del commit, comprobados con git hash-object. [Auditoría del candidato](https://github.com/michels-lab/IG-Cleaner-Pro/blob/a1f6642ddd87e5dad2b179a905d39e5f4e01305d/docs/audits/2026-12-08-native-export-transaction.md) · [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48171788500) pendiente. No se probó almacenamiento MediaStore físico ni cuenta real.

[#423](https://github.com/michels-lab/IG-Cleaner-Pro/pull/423) integrado previamente en `c129eb6bd6172fd18507f800bb840c94f29e84eb`, cinco workflows exactos SUCCESS. [#425](https://github.com/michels-lab/IG-Cleaner-Pro/pull/425) y [#426](https://github.com/michels-lab/IG-Cleaner-Pro/pull/426) siguen abiertos; Desktop render exacto SUCCESS en ambos, demás CI pendiente. 2 → 3 PR abiertos; tercer frente independiente sin tocar HTML/FocusInsights/Windows. Convergencia antes de más ramas. Estable oficial [v120.83](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83), 9 assets; v120.84 retenida y aceptación física no certificada. No acciones Instagram ni publicación.

---

## Granada GRANDE 8-dic-2026 — History integrado, diagnóstico Windows y Focus nativo Android

**58% → 58% (7/12 P0).** [#423](https://github.com/michels-lab/IG-Cleaner-Pro/pull/423) fusionado en `c129eb6bd6172fd18507f800bb840c94f29e84eb` tras 7/7 jobs del SHA `f5dbec7ab1c4d49eea7b65f85f97bbee9988c4ee`; [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48169390618/job/147842945164) PASS. Delta frente a main exclusivamente documental. [#425](https://github.com/michels-lab/IG-Cleaner-Pro/pull/425) candidato original `959667628bea1de8efc769fb93a5ef4ab1bcdda2` 6/6 SUCCESS y [33/33 pasos instalador](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48168803788/job/147840841452); seis blobs reconciliados sin force ni solapamiento sobre #423/main, candidato combinado `036134421bd1c260ed1ab58ef6897045ac6e1e3a`, CI exacto nuevo pendiente. [#426](https://github.com/michels-lab/IG-Cleaner-Pro/pull/426) corrige Focus nativo Android: fechas congeladas de Pending, fechas de distintos snapshots, identidad de fila congelada, cobertura desconocida y decisión ligada a revisión válida más reciente; localiza etiquetas generadas y amplía tres pruebas instrumentadas existentes. Dos commits funcionales y reconciliación de cuatro blobs sobre #423/main; candidato `9a8559bc9b60cf4783bf86d260c5f63898617494`, CI exacto/emulador pendiente. No alteración de estado persistido ni acciones Instagram. PR abiertos 2 → 2, 1 integrado, 1 nuevo, 0 cierres históricos; issues abiertos 19 → 19. Estable v120.83; v120.84 retenida. #416 y cinco hitos físicos pendientes. No publicación.

---

## Current status — December 8, 2026: counters integrated, standalone startup diagnostics candidate

Official stable remains [v120.83](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83). [#424](https://github.com/michels-lab/IG-Cleaner-Pro/pull/424) integrated at `8c2fe4e3ead6a5ad7e90b036bf003690f9325c72` after 9/9 jobs, including installed Windows. [#423](https://github.com/michels-lab/IG-Cleaner-Pro/pull/423) corrected the History visible-tab test; [#425](https://github.com/michels-lab/IG-Cleaner-Pro/pull/425) introduces standalone Startup diagnostics, disposable controller isolation and guarded thread construction. [Audit](https://github.com/michels-lab/IG-Cleaner-Pro/blob/959667628bea1de8efc769fb93a5ef4ab1bcdda2/docs/audits/2026-12-08-windows-startup-diagnostics.md). Exact candidate CI pending; 58% (7/12), physical acceptance pending. No new release.

**Último corte de CI:** [#425 contrato Desktop](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48168803754/job/147840841514) SUCCESS, incluida la prueba AST corregida y aislamiento de sesiones/WAL; Desktop render y Android build PASS. Ejecución de diagnóstico nuevo en instalador aún pendiente. #423 candidato combinado [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48169390671) y [Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48169390618) en ejecución/cola. No nuevo merge o publicación.

**Validación posterior #423:** [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48167493741/job/147836188926) SUCCESS 33/33 pasos; los cinco workflows y siete jobs de `3485bbe336bf980a4500627e29c1569c0dcc27c9` PASS. Main incorporó #424 en archivos distintos; verificado delta sin solapamiento y reconciliados los siete blobs sin force, [candidato combinado](https://github.com/michels-lab/IG-Cleaner-Pro/commit/f5dbec7ab1c4d49eea7b65f85f97bbee9988c4ee) sobre `df52a005a7179ef2f3600c6f762f4ad06fddb8a1`. CI combinado exacto pendiente; no merge ni release de #423.

**Validación posterior #425:** [CI inicial](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48167872859/job/147837546044) falló por contar textualmente dos llamadas a window_collector; el diagnóstico desechable añade una tercera. Se sustituyó por comprobaciones AST de main, smoke y raíces temporales del diagnóstico, preservando pruebas de sesiones/WAL reales. [Candidato corregido](https://github.com/michels-lab/IG-Cleaner-Pro/commit/959667628bea1de8efc769fb93a5ef4ab1bcdda2), CI exacto reiniciado, pendiente. #423 sigue sin merge.

## Current status — December 8, 2026: updater integrated; History and manual activity candidates

Official stable remains [v120.83](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83). [#422](https://github.com/michels-lab/IG-Cleaner-Pro/pull/422) merged at `2a8446d37b526f7729c233a189bbfc08c9ed8f6f` after 9/9 exact-head jobs including installed Windows and 19/19 updater tests. [#423](https://github.com/michels-lab/IG-Cleaner-Pro/pull/423) improves native History exploration and read-only evidence, [#424](https://github.com/michels-lab/IG-Cleaner-Pro/pull/424) fixes shared manual activity request counts. Exact candidate V8 validations passed; full CI/installed gates remain pending. No new release. P0 58% (7/12); owner physical acceptance pending.

**Validación posterior #424:** [Desktop local-app contract](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48165674030/job/147829805746) SUCCESS, regresiones Node reales de los tres HTML y no-repeat PASS, contrato inglés PASS. Android build job 147829806242 SUCCESS y Desktop rendered run 48165674008 SUCCESS. #423 y #424 aún requieren sus restantes jobs/Windows instalado; no se declara merge ni publicación.

## Current status — December 8, 2026: Windows/Focus integration and transactional updates

Official stable remains [v120.83](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83). [#421](https://github.com/michels-lab/IG-Cleaner-Pro/pull/421) merged at `3d62a968d519e4160266300338142ff7819ca72b` after 9/9 exact-head jobs including the installed Windows package. Workspace parity, History, Focus recovery and staged startup diagnostics are in source, not the stable binary. [#422](https://github.com/michels-lab/IG-Cleaner-Pro/pull/422) is a separate Windows updater candidate, reconciled on #421, with download isolation, backup of both UI origins and installer integrity/lifecycle. [Audit](https://github.com/michels-lab/IG-Cleaner-Pro/blob/d9564e912d5e45e3d53d65c7874c8a8b2784fc7a/docs/audits/2026-12-08-windows-update-transaction.md). Its exact-head CI is pending; no new release. P0 58% (7/12), physical acceptance pending.

**Validación posterior del mismo SHA:** [Desktop local-app contract](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48160074416/job/147809975988) SUCCESS; **19/19 pruebas del actualizador** incluidas (concurrencia, EOF, fallo de disco/hilo, metadatos, respaldo, doble hash y salida del lanzador). Windows instalado y resto de CI de #422 todavía pendientes; no se declara merge ni publicación.

## Current status — December 8, 2026: Focus CI recovery and Windows startup diagnostics

Official stable remains [v120.83](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83). [#421](https://github.com/michels-lab/IG-Cleaner-Pro/pull/421) exact candidate [1226d439dc0e](https://github.com/michels-lab/IG-Cleaner-Pro/commit/1226d439dc0efb6abfda82c0af61b67122c58dbd) adds staged, redacted Windows launch errors and fails on nonzero Chrome exit, in addition to the scope-bound Focus changes. Quota/security regression now protects the physical storage key; direct Desktop/Web V8 diagnostics passed. Exact-head CI pending, not merged or released. [Audit](https://github.com/michels-lab/IG-Cleaner-Pro/blob/1226d439dc0efb6abfda82c0af61b67122c58dbd/docs/audits/2026-12-08-english-workspace-parity.md). P0 58% (7/12); physical #416 and five acceptance milestones remain open.

## Current status — December 8, 2026: verified Windows integration and workspace parity candidate

Official stable: [v120.83](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83), nine assets. [#143](https://github.com/michels-lab/IG-Cleaner-Pro/pull/143) merged after 9/9 exact-head jobs. [#421](https://github.com/michels-lab/IG-Cleaner-Pro/pull/421) adds Web/Android/Desktop English parity, native History and scope-bound Focus retry/redacted local diagnostics; candidate not released or merged. [Source audit](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f0c72456af1d1b56aa1af8f7ed902f6c6815a48a/docs/audits/2026-12-08-english-workspace-parity.md). P0 58% (7/12); real owner acceptance and v120.84 gates remain pending.

## Current status — History integration, December 8, 2026

[History #413](https://github.com/michels-lab/IG-Cleaner-Pro/pull/413) merged after 6/6 exact-head jobs; [account isolation audit](docs/audits/2026-11-24-history-pinned-identity.md). Stable [v120.83](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83) predates this change. English runtime #143 awaiting combined CI. Physical acceptance pending.

## Current verified status — December 8, 2026

Official stable: [v120.83](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83), nine assets, publisher 4/4. Post-release source: [#420](https://github.com/michels-lab/IG-Cleaner-Pro/pull/420) merged with 7/7 jobs; [Chrome lane isolation audit](docs/audits/2026-12-08-chrome-lane-collector-live-isolation.md). #413 and #418 remain pending; physical owner acceptance not verified. No new release.

## Granada 25-nov-2026 — v120.83 FINAL publicada: reparación de arranque

[Release oficial](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83), exact tagged source `23a4759b0aae444e876f54017050f59a252720e3`, [publicador #45568444602](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/45568444602) **4/4 SUCCESS**, nueve activos SHA-256. Instalador Windows y selector nativo instalado (dos botones y Cancel), actualización y conservación de datos, render visual y Android firmado en emulador aprobados. [Recibo](docs/GRANADA_V12083_FINAL_RECEIPT_2026-11-25.md). #416 aceptación física pendiente; #413 desarrollo independiente excluido. Ruta P0 **58% (7/12)**; v120.84 reservada sin autorización. No RC/beta.

---

**v120.83 — official stable GitHub release, published November 25, 2026 (UTC).** [Download](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83) · [Receipt](docs/GRANADA_V12083_FINAL_RECEIPT_2026-11-25.md).

## Granada 25-nov-2026 — v120.83: reparación de arranque normal Windows

P0 [#416](https://github.com/michels-lab/IG-Cleaner-Pro/issues/416): v120.82 falla en el selector nativo en el equipo del propietario. [#414](https://github.com/michels-lab/IG-Cleaner-Pro/pull/414) MERGED `940e657ca465580f5bcf02da01b24fefcb147dfa`, 6/6 exact-head SUCCESS; [Windows installed runtime/upgrade/data preservation PASS](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/45540032613/job/138956033580), incluye prueba de ambos botones reales y Cancel. ABI packed, fallback, ventanas disponibles, mismos directorios. v120.83 FINAL solicitada bajo autorización Granada para hotfix, no publicada todavía. v120.82 sigue estable publicada pero con fallo físico de arranque. #413 independiente excluido. Ruta histórica P0 58% (7/12); aceptación física pendiente. No RC/beta.

---

## Granada v120.82 FINAL publicada — 24-nov-2026

[Release oficial](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.82), exact tagged source `84b84e7a5dec057a869b72fe149dfde3f037cf00`, [publicador #45358286199](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/45358286199) **4/4 SUCCESS**, 9 activos con SHA-256, Windows Setup instalado/iniciado/desinstalado, Android firmado instalado/iniciado en emulador y capturas Home/About verificadas. [Recibo](docs/GRANADA_V12082_FINAL_RECEIPT_2026-11-24.md). #409/#410/#411 incluidos. #413 y #414 son desarrollo posterior independiente; no incluidos. Avance **58% (7/12)**, aceptación física sigue pendiente #371/#377/#360/#164/#172. Autorización única consumida; v120.83 reservada no autorizada. No RC ni beta.

---

**v120.82 — official stable GitHub release, published November 24, 2026 (UTC).** [Download](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.82) · [Receipt](docs/GRANADA_V12082_FINAL_RECEIPT_2026-11-24.md).

## v120.82 — FINAL release requested (24-Nov-2026)

Owner explicitly authorized official stable distribution for subsequent physical testing. Source #409, #410 and #411 integrated; #411 6/6 exact-head SUCCESS. Latest published remains v120.81 until governed publisher succeeds. All exact-source installer, signed APK, rendered UI and checksum gates remain mandatory. P0 58% (7/12), five real-account/device milestones pending. No RC, beta or Developer publication.

- [#409](https://github.com/michels-lab/IG-Cleaner-Pro/pull/409): account-bound cloud DELETE and export, preserve local history on registry refresh.
- [#410](https://github.com/michels-lab/IG-Cleaner-Pro/pull/410): reject hidden/offscreen/transparent identity controls.
- [#411](https://github.com/michels-lab/IG-Cleaner-Pro/pull/411): independent Automations batch status and 8-second local journal deadline, partial/unknown counts and retry.

---

## GRANADA 24-nov-2026 — #410 integrado; #411 Automations responsive

**58% (7/12) → 58% (7/12).** [#410](https://github.com/michels-lab/IG-Cleaner-Pro/pull/410) integrado `7e3dd5420362c9e235b9966da5e5bffc8955da5f`, 8/8 SUCCESS exact-head `5e6e84f035974b02b920f39fa344b995b4295065`. [Auditoría](docs/audits/2026-11-24-visible-owner-controls-viewport.md). [#411](https://github.com/michels-lab/IG-Cleaner-Pro/pull/411) abierto HEAD `16f4f7f30a385471ceb0f0ca7fc02b66a4d7a196`: tiempo máximo de lectura local 8 s incluso JSON, estado de tanda independiente del historial, reintento tras fallo, supervisor no verificable no equivale a detenido. Regresión Chromium de timeout parcial, total y recuperación en revisión; CI pendiente. No modificación de datos ni acciones Instagram reales. Cinco hitos físicos #371/#377/#360/#164/#172 pendientes. FINAL v120.81 publicada; #409/#410 no distribuidos y #411 no integrado; v120.82 retenida.

---

# Instagram Cleaner Pro

## GRANADA 24 Nov — owner identity: exclude offscreen/transparent controls (source PR #410; NOT released)

[PR #410](https://github.com/michels-lab/IG-Cleaner-Pro/pull/410) adds real-code checks so the Chrome robot does not identify the logged-in owner from offscreen navigation links or an invisible/transparent Edit profile control. Includes [offline Chromium regressions and cause analysis](docs/audits/2026-11-24-visible-owner-controls-viewport.md). **Await exact-head CI/merge; not included in v120.81.** Physical live Instagram owner/navigation acceptance remains open, as do five P0 gates. This work does **not** authorize v120.82 or claim successful Unfollow/Cancel Pending.

## Historical v120.81 stable and P0 acceptance — 23 Nov 2026 Saltillo

[v120.81 FINAL](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.81) has **nine SHA256-verified assets**, signed Android public APK, integrated installed Windows Setup and offline Desktop HTML, with [official 4/4 publisher SUCCESS](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/45319438358). This published milestone moves the **12-item P0 owner acceptance path from 6/12 (50%) to 7/12 (58%)**. Live Focus no-counter-rebound, two independent Windows Instagram logins, Unfollow, Cancel Pending, and physical Android/Windows backup upgrade remain owner-pending. Do not claim real account acceptance. **v120.82 is only reserved, not authorized.**

## GRANADA — Atomic Focus history writes (included in v120.81; owner QA pending)

The Focus bulk opening/reopening history writer now restores **all affected in-memory profile counters and events** when the persistent history write is rejected. Failed operations cannot be silently saved later or disappear only upon reload. The production-function quota/retry/reload regression is CI-wired. [Detailed audit](docs/audits/2026-11-18-focus-history-transaction.md) · [Owner counter issue #360](https://github.com/michels-lab/IG-Cleaner-Pro/issues/360) · [storage #371](https://github.com/michels-lab/IG-Cleaner-Pro/issues/371). This does not increase browser storage limits. Official stable v120.81 is now publicly released (9 SHA256 assets; 4/4 publisher SUCCESS). Owner physical Focus/storage acceptance is still open.

## GRANADA Focus — exact failed-storage diagnostics (included in v120.81; owner QA pending)

When a Focus cohort is refused by browser storage, the recovery panel now identifies whether the actual rejected write was the normal v2 or smaller v3 attempt, the fixed Focus key, the attempted UTF-16 byte estimate and estimated storage usage, without exposing profile names or stored values. A successful retry clears stale warnings. This **does not free an exhausted quota or prove Focus opened on the owner's browser**. [Root cause and regression audit](docs/audits/2026-11-18-focus-write-diagnostics.md) · [open owner #371](https://github.com/michels-lab/IG-Cleaner-Pro/issues/371). Published stable v120.81 includes this source fix; browser quota and Focus real-owner acceptance are still pending.

## GRANADA P0 — prevent stale Instagram cloud responses (shipped v120.81, physical QA pending)

A cloud REST request is tied to its exact app owner, Instagram account and switch generation, so late A→B and A→B→A responses cannot hydrate the wrong workspace or refresh an obsolete request. This source update preserves the already merged atomic Reviewed confirmations ([#383](https://github.com/michels-lab/IG-Cleaner-Pro/pull/383)) and includes negative race regressions. See the [race-condition audit](docs/audits/2026-11-18-inflight-instagram-rest-guard.md). **Now included in official stable v120.81** after 4/4 guarded publisher jobs; real signed-in owner A/B verification remains separate.

## Published FINAL stable v120.80 — November 18, 2026 UTC

**Normal FINAL v120.80 is published** with [9 SHA-256-verified assets](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.80). The [governed publisher run #44235048175](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/44235048175) finished **4/4 jobs SUCCESS**, exact tagged source `e5396cf2710cbd6d9f9ac7f03e5e6eeef948560b`: installed Windows Setup, signed production Android APK installed and launched, exact-source Desktop/Android Home/About screenshots, checksums and public artifact verification. No RC or Developer Edition.

**Granada corrections shipped in v120.80:** Android and HTML Pending freshness reconciliation (including explicit verified empty), paginated review restoration and unique-user counts; native Focus A→B→A owner/session isolation, WebView-login preservation and bounded Windows Setup QA. Previously shipped v120.79 Focus storage/review protections remain. See [release notes](release/RELEASE_NOTES.md) and [official v120.80 release receipt](docs/GRANADA_V12080_FINAL_RECEIPT_2026-11-17.md).

**Owner acceptance remains open:** real Instagram Focus 30/Chrome storage, two accounts A→B→A, profile counters after reload, live Unfollow/Cancel, and physical cross-device acceptance are not established by CI. Export Vault backup before changing standalone HTML path or browser; never clear browser site data.

**v120.81 FINAL has published, one-time authorization consumed. Next reserved v120.82 is not authorized.**

## Granada — installed Windows account slots and clearer Automations (source shipped v120.81, owner QA pending)

After merging [#376](https://github.com/michels-lab/IG-Cleaner-Pro/pull/376), source work now checks that the **installed** Windows app initializes both the original and second account slot without sharing a Chrome profile or HTML file origin. Installer upgrade and uninstall must preserve saved data for both. Automations uses the clearly labeled tabs **Analizar / Acciones / Revisar / Historial**, with arrow-key, Home/End and screen-reader tab controls. See the [implementation and acceptance audit](docs/audits/2026-11-18-two-windows-installer-ux.md) and [owner issue #377](https://github.com/michels-lab/IG-Cleaner-Pro/issues/377). **Included in published v120.81.** Physical simultaneously open Windows and signed-in Instagram A/B account acceptance remain open; publication is for owner device review, not owner feature acceptance.

## Focus near-quota write fallback (shipped v120.81, real-browser QA pending)

When the normal lossless compact Focus batch cannot fit in browser storage, InstaCleaner now attempts a smaller, lossless representation of the same 30 targets before showing its existing storage warning. It preserves every user/relationship field, historical reviewed and Pending ledgers, custom URLs and old v2-format data; it never claims a review occurred unless the batch was durably saved and the owner confirmed it. In the sample regression: **4,091 to 2,510 characters (−38.6%)**. A completely exhausted browser still fails safely. [Audit and open physical acceptance](docs/audits/2026-11-18-focus-quota-fallback.md) · [owner #371](https://github.com/michels-lab/IG-Cleaner-Pro/issues/371). Stable v120.81 published after all official publisher checks; next reserved v120.82 unauthorized.

## Post-v120.80 GRANADA work (included in v120.81; physical tests pending)

The Windows Automations activity panel now has a source-branch **robot-confirmed versus unknown legacy-origin filter**. It applies the same period tiles and journal view while preserving contradictory same-time records as unresolved instead of inventing successes. [Implementation audit](docs/audits/2026-11-18-automations-origin-integrity.md) · [Owner issue #298](https://github.com/michels-lab/IG-Cleaner-Pro/issues/298). **Included in official stable v120.81; still no real-owner Windows account proof.** Manual+robot combined totals are not claimed.

## Next-source Granada: independent Windows account windows (not in v120.80)

The owner rejected the duplicated **Cuenta 1/Cuenta 2** in-window panels. In [source PR #376](https://github.com/michels-lab/IG-Cleaner-Pro/pull/376), the Windows launcher asks **Cuenta principal / Segunda cuenta**, retaining the original login/browser/file origin for the first and allocating a separate Chrome profile and UI document for the second. The in-app dual-account sidebar, tab-cloning and huge double-robot panel have been removed at source. Automations is organized as **Analyze / Actions / Review / History**; single-account History shows compact verified counters and details on demand. This code is **NOT** in the official v120.80 binaries. [Owner issue #377](https://github.com/michels-lab/IG-Cleaner-Pro/issues/377) · [root-cause and test boundaries](docs/audits/2026-11-18-automations-origin-integrity.md). Installed two-window physical acceptance is open.

## Pending Android vs HTML (shipped source fix; physical owner verification pending)

Owner report: Android can show a cached/cloud Pending snapshot (e.g., **52**) while a standalone HTML displays **0** locally. Neither surface proves live Instagram status. The shipped v120.81 fix now retains a newer **verified empty** HTML import instead of restoring an older cloud snapshot, loads **complete paginated Android review history** instead of treating a server-capped page as the full history, and labels Android Pending numbers by cache/cloud provenance and import age. **Shipped in v120.80; physical Instagram data reconciliation still unverified.** No historical data is deleted. [Root cause, negative fixtures and acceptance](docs/audits/2026-11-17-pending-android-html-52-vs-zero.md).

## Operación Granada — auditoría de aplicación y plugins (2026-10-21)

[Ver auditoría y bitácora propias de este producto](docs/GRANADA_APP_PLUGIN_AUDIT_2026-10-21.md): evidencia de GitHub Actions, conectores ChatGPT aplicables, servicios existentes, costo cero adicional por defecto, pendientes reales y separación estricta de los demás productos. La documentación no prueba QA físico ni publica una versión.

Local-first Instagram export analyzer by **Michel's Lab**. Review Following/Followers, manage cleanup batches, track decisions, and optionally sync supported workspace state between Desktop and Android. **No Instagram credentials, Instagram API access, or automatic follow/unfollow actions are required.**

## Current release

**v120.81 — official stable GitHub release, published November 24, 2026 (UTC).** [Download 9 verified assets](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.81) · [governed publisher 4/4 SUCCESS](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/45319438358) · tagged source `fc1cd03a476dc4c5797e90e89e18d22733c34175`. Windows Setup installation/launch/uninstall and production-signed Android APK emulator installation/launch passed; Home/About screenshot evidence and checksums verified. [Official receipt](docs/GRANADA_V12081_FINAL_RECEIPT_2026-11-23.md). Owner live Instagram/physical Samsung checks remain open.

**New in v120.71:** Windows/Desktop has **two independently pinned InstaCleaner account tabs/windows** (open in tab / detach to window) and can request **two isolated persistent Chrome windows** for manual login to different Instagram accounts. Each owner/account Chrome login uses a different user-data folder, separate from exported robot data. The read-only Followers/Following bulk scanner offers owner-bound Recomendado/Más pausado/Personalizado safety controls and mandatory cooldown. **This is NOT two concurrent automated Unfollow/Cancel robots**: relationship-changing workers remain serial, and complete results with the owner's actual Instagram logins still need physical acceptance.

**Current published stable: v120.83. Next reserved version: v120.84, not published.**

v120.81 is published and its one-time owner authorization is consumed. v120.82 is reserved without authorization. Real Instagram acceptance remains open; no RC, beta or Developer editions.

**Previous official release:** [v120.80](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.80), published November 18, 2026 (UTC), official publisher 44235048175.

**New in v120.70 (Windows):** **Automations → Verify live Followers and Following** reads both lists using bulk same-origin authenticated Instagram JSON pages, **not individual target profile visits**, without a ZIP. Compared account identities use numeric Instagram IDs to handle username renames. Corrects the **real user's v120.69 250-page failure** with up to 200 requested members per JSON page, a 1500-page/100k-member bound, and fail-closed incomplete results. No automatic Unfollow, no cookie export, and no overwriting prior complete historical snapshots.

**Instagram safety controls (conservative app settings, not official Instagram limits):** wait 2.5 s between pages, 12 s after five pages and 90 s after 25; stop immediately upon 429/403/503 or `feedback_required`; honor a longer server `Retry-After` and impose at least 30 minutes of persistent shared-Chrome cooldown, including across workspaces, with 15 minutes between completed scans. Stop interrupts waits. These precautions do **not** guarantee freedom from restrictions.

The Instagram private list endpoint may reject reads; owner signed-in **real Instagram acceptance remains OPEN**. **Publication does not prove live Instagram Unfollow** or Cancel Pending succeeded on the owner's account. [Quickstart](docs/INSTACLEANER_V12070_LIVE_SCAN_QUICKSTART.md) · [v120.70 official receipt](docs/GRANADA_V12070_FINAL_RECEIPT_2026-10-27.md).

### Historical v120.66 publication and source notes

**v120.66 — official stable GitHub release, published October 26, 2026 (local; October 27 UTC).** [Governed FINAL publisher](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/40423739934) finished **SUCCESS** on exact tagged commit `af291cc6687f527a36fe1d64f31c08615fe216c0` with 12 SHA-256-verified assets, installed Windows public/Developer, production-signed Android public/Developer co-install, rendered Desktop/Android Home/About and verified official update feed.

[**Download v120.66**](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.66) · Windows Setup `IG-Cleaner-Pro-Windows-Setup-v120.66.exe` · Android `IG-Cleaner-Pro-Android-v120.66.apk` · Desktop `IG-Cleaner-Pro-Desktop-v120.66.html`. Independent Windows/Android Developer editions and ZIPs are included in the same normal stable release.

**What changed:** [source PR #253](https://github.com/michels-lab/IG-Cleaner-Pro/pull/253) provides green confirmed OK, yellow Review and grey untouched profile rows in the end-of-batch dialog; **Open Review profiles · robot checks** safely inspects unresolved/untouched exact saved-cohort targets in read-only Chrome. A separate user-approved `Retry verified no-click` acts only on named accounts with a recent positive Following/Requested observation and *durable evidence of no earlier click*, never a possibly clicked/uncertain WAL result. [Governed release PR #254](https://github.com/michels-lab/IG-Cleaner-Pro/pull/254) passed all seven exact-head checks before merging.

**Publication does not prove live Instagram Unfollow or Cancel Pending succeeded on the owner's account.** Real installed v120.65 Unfollow was reported working, but the owner saw the final target left unchecked when Chrome closed. Owner-installed v120.66 Review recovery and actual Cancel Pending need physical validation; see [#164](https://github.com/michels-lab/IG-Cleaner-Pro/issues/164), [#172](https://github.com/michels-lab/IG-Cleaner-Pro/issues/172) and [#230](https://github.com/michels-lab/IG-Cleaner-Pro/issues/230). No live relationship action or Instagram account login occurred in CI. Windows Setup has SHA-256 integrity but no Authenticode signature.

**Historical status at the time of the v120.66 receipt (superseded by the current release above).**

The next reserved development version **v120.67 is authorized ONLY for normal FINAL publication after exact-source installed Windows, production-signed Android public/Developer, rendered visual, SHA-256 and updater-feed gates pass**; it is NOT published yet. The owner tests only officially published installers; source tests cannot replace actual account acceptance. No RC/beta, silent installation or Google Play deployment.

[Official v120.66 publication receipt](docs/GRANADA_V12066_FINAL_RECEIPT_2026-10-26.md). Historical receipts: [v120.65](docs/GRANADA_V12065_FINAL_RECEIPT_2026-10-26.md), [v120.64](docs/GRANADA_V12064_FINAL_RECEIPT_2026-10-26.md), [v120.59](docs/GRANADA_45_V12059_STABLE_RECEIPT_2026-10-23.md), [v120.60](docs/GRANADA_46_V12060_STABLE_RECEIPT_2026-10-23.md), [v120.62](docs/GRANADA_V12062_FINAL_RECEIPT_2026-10-24.md), [v120.63](docs/GRANADA_V12063_FINAL_RECEIPT_2026-10-26.md).

## Features

- **Switch IG Cleaner accounts** with a separate Desktop **Cambiar usuario** / Android **Switch account** action beside Sign out; switching app logins does not delete the account's Instagram profiles or local reviews. Desktop also displays full @handles and has **Actualizar perfiles** to refresh the cloud registry.
- Manage **multiple independent Instagram profiles under one IG Cleaner login** on Desktop and Android. Switch between @profiles without mixing Following, Followers, Pending, Focus, Double Check or review history; existing v120.38 data stays in the original `legacy` workspace.

- Import Instagram Following, Followers and Pending Requests in supported export ZIP / JSON / HTML formats, with evidence safeguards for ambiguous exports.
- Review Queue, Mutuals, Followers-you-don't-follow and Pending workspaces, with 20/30/40-profile Focus batches.
- Recheck 30, Double Check 30, review/protection history, active batch recovery, filters, live activity and local backup/export.
- Optional authenticated **Supabase sync of supported normalized lists, review/Focus states and audit data** across Desktop and Android.
- Cloud data export and deletion controls, separate from local export files.

## Data boundary

The **original Instagram export is processed locally**, and raw Instagram ZIP/JSON/HTML files are **not uploaded to the sync backend**. If cloud sync is enabled, supported derived list and review records are transmitted to Supabase for cross-device continuity. It is therefore inaccurate to describe the entire product as having no backend. Local operation and import do not require Instagram login. Review state may exist both locally and, if synchronized, in the user's cloud account. See [Privacy](docs/PRIVACY.md) and [Sync notes](README_SYNC.md).

## Run or develop

For Desktop, download the standalone `.html` asset from the latest GitHub release and open it locally. Developers can also use `index.html`; check the distribution manifest for the supported release artifact. For Android, install the signed APK supplied with the release. Keep app signing identity, browser state keys and Focus history compatible across upgrades.

On December 8, 2026, GitHub lists **v120.83** as the latest stable release with nine assets, including Windows Setup, standalone Desktop HTML, and the signed Android APK. The Windows Recheck safeguards merged after eight successful checks, including installed Windows validation. [Stable downloads](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83) · [Windows robot audit](docs/audits/2026-12-08-windows-robot-recheck-isolation.md).

Before changing product behavior, read [PROJECT_LOG.md](PROJECT_LOG.md), [Current Handoff](docs/CURRENT_HANDOFF.md), and [AGENTS.md](AGENTS.md). Preserve independent workspaces, Focus 20/30/40, Recheck/Double Check, history, protection, backup and user data. 

## Identity and licensing

Created by **Michel Armando Duarte Flores** · **Michel's Lab** · **TOOLS WITH IDENTITY.**  
[Developer GitHub](https://github.com/realmichelduarte) · [Michel's Lab repositories](https://github.com/michels-lab)

This project is **source-available, not open source**. All rights reserved; see [LICENSE.txt](LICENSE.txt). Independent product, not affiliated with or endorsed by Instagram or Meta Platforms, Inc.

## GRANADA — Cross-page A→B→A cloud review sync (shipped v120.81; owner QA pending)

The review/pending cloud sync now ties a **complete multi-page download and a multi-POST upload** to one app owner, Instagram slot and slot generation. Switching A→B→A between requests rejects the original operation, rather than combining rows or sending old account records under the new active slot. The four-second cache is generation-scoped too. The CI-wired regression tests actual production read/push JS, including a delayed second GET and a delayed first of two POSTs. [Root cause and test evidence](docs/audits/2026-11-18-cloud-multipage-aba.md) · [owner counter issue #360](https://github.com/michels-lab/IG-Cleaner-Pro/issues/360). Physical owner accounts still need validation; official stable v120.81 is now published; owner live Instagram acceptance remains pending.

## GRANADA — Pending Focus two-ledger recovery and Double Check (shipped v120.81; owner QA pending)

Fixed two real Focus partial-write paths: when an active Pending cohort was saved but the separate opened-ledger write failed, RAM counters used to drop although no tabs were requested; that failure now rolls back Pending RAM and leaves the cohort recoverable with a visible warning. Pending Double Check now saves its **second-pass mode in the first cohort write**, persists the attempt ledger before changing selection, shows Reviewed before tab requests, and isolates popup exceptions. Both paths defer `open` history until required ledgers are durable. CI-wired negative tests reproduce quota denial, manual retry, a broken dialog and a thrown popup. [Root-cause audit](docs/audits/2026-11-18-pending-focus-two-ledger-durability.md) · [#360](https://github.com/michels-lab/IG-Cleaner-Pro/issues/360) · [#371](https://github.com/michels-lab/IG-Cleaner-Pro/issues/371). Owner physical verification remains open; latest published stable is v120.81, owner physical QA still pending.

## GRANADA — Unified Focus reopen (shipped v120.81; owner QA pending)

Both Active Batch Reopen and Reviewed Reopen now use the same recovery-first implementation: already-resolved profiles are excluded, owner Reviewed and direct links appear **before** Chrome requests, one rejected popup does not suppress the remaining profiles, and failed secondary history/audit writes cannot erase a saved cohort. The unused timer-based launcher that incorrectly claimed profiles were opened was removed from source. Production-function negative cases are wired to CI. [Audit](docs/audits/2026-11-19-focus-reopen-single-path.md) · [Owner storage issue #371](https://github.com/michels-lab/IG-Cleaner-Pro/issues/371). Requires real owner-browser acceptance. Published stable is v120.81 after 4/4 governed publisher checks; owner acceptance remains pending.
