## Granada GRANDE 8-dic-2026 — History integrado, diagnóstico Windows y Focus nativo Android

**58% → 58% (7/12 P0).** [#423](https://github.com/michels-lab/IG-Cleaner-Pro/pull/423) fusionado en `c129eb6bd6172fd18507f800bb840c94f29e84eb` tras 7/7 jobs del SHA `f5dbec7ab1c4d49eea7b65f85f97bbee9988c4ee`; [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48169390618/job/147842945164) PASS. Delta frente a main exclusivamente documental. [#425](https://github.com/michels-lab/IG-Cleaner-Pro/pull/425) candidato original `959667628bea1de8efc769fb93a5ef4ab1bcdda2` 6/6 SUCCESS y [33/33 pasos instalador](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48168803788/job/147840841452); seis blobs reconciliados sin force ni solapamiento sobre #423/main, candidato combinado `036134421bd1c260ed1ab58ef6897045ac6e1e3a`, CI exacto nuevo pendiente. [#426](https://github.com/michels-lab/IG-Cleaner-Pro/pull/426) corrige Focus nativo Android: fechas congeladas de Pending, fechas de distintos snapshots, identidad de fila congelada, cobertura desconocida y decisión ligada a revisión válida más reciente; localiza etiquetas generadas y amplía tres pruebas instrumentadas existentes. Dos commits funcionales y reconciliación de cuatro blobs sobre #423/main; candidato `9a8559bc9b60cf4783bf86d260c5f63898617494`, CI exacto/emulador pendiente. No alteración de estado persistido ni acciones Instagram. PR abiertos 2 → 2, 1 integrado, 1 nuevo, 0 cierres históricos; issues abiertos 19 → 19. Estable v120.83; v120.84 retenida. #416 y cinco hitos físicos pendientes. No publicación.

---

## Granada GRANDE 8-dic-2026 — contadores integrados, History corregido y diagnóstico Windows independiente

**58% → 58% (7/12 P0).** [#424](https://github.com/michels-lab/IG-Cleaner-Pro/pull/424) integrado `8c2fe4e3ead6a5ad7e90b036bf003690f9325c72` tras **9/9 jobs SUCCESS** en seis workflows de `f12138a99594ada8d6459a3567c13704e12aab59`; [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48165674081/job/147829807359) 33/33 pasos y [pruebas reales de tres HTML](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48165674030/job/147829805746) PASS; delta solo documental. Contadores manuales Web/Android/Desktop, seis periodos, dedup, cero/fechas futuras/conflictos y cobertura del log integrados.

[#423](https://github.com/michels-lab/IG-Cleaner-Pro/pull/423) candidato `3485bbe336bf980a4500627e29c1569c0dcc27c9`. [CI anterior](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48165432575/job/147828921398) falló porque fixture Playwright no seleccionaba History y Next estaba correctamente oculto. Backend de case variants, periodos/warnings y A-B-A anteriores sí PASS. Corregido fixture con panel inicialmente oculto, selección explícita y assertion de visibilidad; sin alterar UX ni debilitar test. Nuevo CI pendiente.

[#425](https://github.com/michels-lab/IG-Cleaner-Pro/pull/425) candidato `ee3f9ccaff4bf376dbb2edaf5a5899274006c1eb`: diagnóstico independiente desde Inicio para #416/#377, reporte redactado de versión, UI, Chrome, rutas separadas y disponibilidad de slots; dos controladores locales desechables, puertos distintos, autenticación correcta, rechazo de token cruzado/vacío y origen externo; socket cerrado ante fallo de construcción/start del hilo. No Chrome, Instagram, updater o lectura/escritura de diarios reales. Smoke instalado invoca implementación; regresiones Python añadidas, ejecución exacta pendiente. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/959667628bea1de8efc769fb93a5ef4ab1bcdda2/docs/audits/2026-12-08-windows-startup-diagnostics.md).

PR abiertos 2 → 2: uno integrado, uno nuevo independiente. Estable v120.83, v120.84 retenida. Cinco hitos físicos y #416 pendientes; no se afirma Chrome/login/upgrade real ni acciones Instagram.

**Validación posterior #425:** [CI inicial](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48167872859/job/147837546044) falló por contar textualmente dos llamadas a window_collector; el diagnóstico desechable añade una tercera. Se sustituyó por comprobaciones AST de main, smoke y raíces temporales del diagnóstico, preservando pruebas de sesiones/WAL reales. [Candidato corregido](https://github.com/michels-lab/IG-Cleaner-Pro/commit/959667628bea1de8efc769fb93a5ef4ab1bcdda2), CI exacto reiniciado, pendiente. #423 sigue sin merge.

**Validación posterior #423:** [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48167493741/job/147836188926) SUCCESS 33/33 pasos; los cinco workflows y siete jobs de `3485bbe336bf980a4500627e29c1569c0dcc27c9` PASS. Main incorporó #424 en archivos distintos; verificado delta sin solapamiento y reconciliados los siete blobs sin force, [candidato combinado](https://github.com/michels-lab/IG-Cleaner-Pro/commit/f5dbec7ab1c4d49eea7b65f85f97bbee9988c4ee) sobre `df52a005a7179ef2f3600c6f762f4ad06fddb8a1`. CI combinado exacto pendiente; no merge ni release de #423.

**Último corte de CI:** [#425 contrato Desktop](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48168803754/job/147840841514) SUCCESS, incluida la prueba AST corregida y aislamiento de sesiones/WAL; Desktop render y Android build PASS. Ejecución de diagnóstico nuevo en instalador aún pendiente. #423 candidato combinado [CI](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48169390671) y [Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48169390618) en ejecución/cola. No nuevo merge o publicación.

---

## Granada GRANDE 8-dic-2026 — actualización integrada, History navegable y actividad manual fiable

**58% → 58% (7/12 P0).** [#422](https://github.com/michels-lab/IG-Cleaner-Pro/pull/422) integrado en `2a8446d37b526f7729c233a189bbfc08c9ed8f6f` después de **9/9 jobs SUCCESS**, seis workflows, candidato `d9564e912d5e45e3d53d65c7874c8a8b2784fc7a`; [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48160074469/job/147809941569) 33/33 pasos y [19/19 pruebas updater](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48160074416/job/147809975988). Delta de merge solo documentación/file governance.

- [#423 History](https://github.com/michels-lab/IG-Cleaner-Pro/pull/423), candidato `e2484ec89f32fa2f1302b978fe1a9890d70dd99c`: paginación completa, búsqueda de perfil y estado, CSV local filtrado y bloqueado en historial parcial/cambio de cuenta, fechas UTC estrictas, conflictos y fechas no verificables visibles, deduplicación de warnings, proyección read-only de claves legacy con mayúsculas y detección de claves dañadas. V8 exacto PASS: 42 filas, 36 confirmadas, 1 conflicto, 2 sin fecha verificable y búsqueda/scope. [CI anterior falló](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48164837670/job/147826782632) por expectativa estática del listener anterior; corregida prueba con reset de paginación y nuevos asserts. Candidato actual Profile Counts PASS al último corte; CI/Windows restantes pendientes. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/e2484ec89f32fa2f1302b978fe1a9890d70dd99c/docs/audits/2026-12-08-history-explorer.md).
- [#424 Manual](https://github.com/michels-lab/IG-Cleaner-Pro/pull/424), candidato `f12138a99594ada8d6459a3567c13704e12aab59`: Web/Android/Desktop distinguen solicitudes de abrir perfiles de apertura/revisión real; cero, cantidad inválida, fecha futura y eventos contradictorios no inflan las cifras; deduplicación, seis periodos y cobertura limitada por log retenido. V8 de los tres blobs exactos PASS (37 solicitudes actuales, 43 semana, 4 no cuantificables en fixture). CI completo pendiente. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f12138a99594ada8d6459a3567c13704e12aab59/docs/audits/2026-12-08-manual-activity-integrity.md).

PR abiertos 1 → 2: uno fusionado, dos nuevos independientes, no drafts ni cierres históricos. Sin cambios de datos, operaciones de cuenta, reglas de mutación o publicación. v120.83 estable; v120.84 reservada retenida. Cinco hitos físicos y #416 permanecen abiertos; no atribuir acciones manuales a robot ni sumar sin prueba.

**Validación posterior #424:** [Desktop local-app contract](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48165674030/job/147829805746) SUCCESS, regresiones Node reales de los tres HTML y no-repeat PASS, contrato inglés PASS. Android build job 147829806242 SUCCESS y Desktop rendered run 48165674008 SUCCESS. #423 y #424 aún requieren sus restantes jobs/Windows instalado; no se declara merge ni publicación.

---

## Granada GRANDE 8-dic-2026 — integración #421 y actualizador transaccional Windows

**58% → 58% (7/12 P0).** [#421](https://github.com/michels-lab/IG-Cleaner-Pro/pull/421) integrado en `3d62a968d519e4160266300338142ff7819ca72b` tras **9/9 jobs SUCCESS** en seis workflows del SHA `1226d439dc0efb6abfda82c0af61b67122c58dbd`; [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48158100961/job/147802902408) 33/33 pasos completados. Delta del merge frente al candidato limitado a documentación/file governance. [#422](https://github.com/michels-lab/IG-Cleaner-Pro/pull/422), nuevo frente independiente #110, incorpora temporales exclusivos y rutas verificadas por digest, veto a cancelación en EOF, estados recuperables de disco/hilo, rechazo de feeds ambiguos y borrado de metadatos obsoletos, respaldo de ambas interfaces sin cookies, reserva de instalación y doble SHA256, SetupMutex y salida neutral del lanzador. Reconciliado sin force sobre #421, candidato `d9564e912d5e45e3d53d65c7874c8a8b2784fc7a`, cinco archivos respecto de main. V8 función real de render Windows Updates PASS en cuatro estados; pruebas Python de fallos añadidas, CI exacto combinado pendiente. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/d9564e912d5e45e3d53d65c7874c8a8b2784fc7a/docs/audits/2026-12-08-windows-update-transaction.md). v120.83 sigue publicada; v120.84 no publicada. #416 y cinco hitos físicos siguen abiertos. No cambio de cuenta Instagram ni eliminación de datos.

**Validación posterior del mismo SHA:** [Desktop local-app contract](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48160074416/job/147809975988) SUCCESS; **19/19 pruebas del actualizador** incluidas (concurrencia, EOF, fallo de disco/hilo, metadatos, respaldo, doble hash y salida del lanzador). Windows instalado y resto de CI de #422 todavía pendientes; no se declara merge ni publicación.

---

## Granada 8-dic-2026 — Focus CI y diagnóstico de arranque Windows

**58% → 58% (7/12 P0).** [#421](https://github.com/michels-lab/IG-Cleaner-Pro/pull/421) conserva el mismo PR. CI general anterior [48155260872](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48155260872/job/147792785081) falló por expectativa obsoleta de clave física en `focus-quota-alternative.test.cjs:67`; se conserva redacción con nombre lógico y se verifica cuota/denegación. [Corrección](https://github.com/michels-lab/IG-Cleaner-Pro/commit/8e736479e824c3f196a6d2ae10969e0dbc1965c6); funciones reales Web y Desktop ejecutadas en V8 PASS (v4/v2, bytes y ausencia de claves/valores privados). Nuevo código [1226d439dc0e](https://github.com/michels-lab/IG-Cleaner-Pro/commit/1226d439dc0efb6abfda82c0af61b67122c58dbd): el lanzador Windows devuelve fallo ante cierre no cero de Chrome, presenta etapa/versión/códigos numéricos redactados y conserva cierre del controlador y mutex. Regresiones de ambas ventanas, error de selector sin arranque y versión inaccesible. [Auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/1226d439dc0efb6abfda82c0af61b67122c58dbd/docs/audits/2026-12-08-english-workspace-parity.md). Seis workflows del candidato actual iniciados; no PASS de Windows ni merge/publicación de este SHA todavía. v120.83 estable, v120.84 retenida, #416 y cinco hitos físicos pendientes. Ningún cambio en datos o cuenta Instagram.

---

## Granada GRANDE 8-dic-2026 — convergencia, paridad y recuperación Focus

**58% → 58% (7/12 P0).** [#143](https://github.com/michels-lab/IG-Cleaner-Pro/pull/143) integrado `51efc9e64650956b06ab35e87f3cc158d88a7635` con 9/9 trabajos exact-head `ace02915caf0c3ad25dd1073bea501d116d1026f`; quedaron cero PR anteriores. [#421](https://github.com/michels-lab/IG-Cleaner-Pro/pull/421) concentra 11 archivos: Web, Android, Desktop, History nativo (limpieza de indicador parcial y mensajes), guardas de reintento Focus por propietario/generación y descarga local de diagnóstico redactado. Primer candidato `6ffc7d32c5465f544a000a6b7528c7f8edc0f870`: contrato Desktop y Profile Counts PASS; Chromium detectó expectativa antigua de nombres españoles; corregida preservando geometría/navegación/aislamiento. Candidato `f0c72456af1d1b56aa1af8f7ed902f6c6815a48a`: ejecución directa de funciones exactas en V8 Desktop/Web PASS (redacción, exportación local, A→B→A y cambio de propietario); sintaxis JS History PASS; CI completo pendiente. [Auditoría del candidato](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f0c72456af1d1b56aa1af8f7ed902f6c6815a48a/docs/audits/2026-12-08-english-workspace-parity.md). No release, datos borrados ni acciones reales Instagram. Cinco hitos físicos más #416 siguen abiertos. Estable v120.83, v120.84 retenida.

---

## Granada 8-dic-2026 — integración verificada y preflight v120.84

**58% → 58% (7/12 P0).** #413 integrado por esta operación `a6c16cd5452cb6d87470b7e179e2f3f10127d6af`; 6/6 exact-head jobs y delta de documentación solamente. #143 anterior 9/9, nuevo candidato concurrente `ace02915caf0c3ad25dd1073bea501d116d1026f` conserva las dos regresiones de auth; 4/9 jobs SUCCESS y 5 pendientes al corte. [Preflight de distribución](audits/2026-12-08-v12084-integration-preflight.md) registra fuente desde v120.83 y gates reales. No nueva rama, versión, publicación ni acciones Instagram.

---

## Granada 8-dic-2026 — History integrado y convergencia de idioma

**58% → 58% (7/12 P0).** [#413](https://github.com/michels-lab/IG-Cleaner-Pro/pull/413) integrado `a6c16cd5452cb6d87470b7e179e2f3f10127d6af`, candidato `11390cce8adfae8b00c995ddba95cc5c612df6e9`, 6/6 jobs en cuatro workflows. [Desktop Chromium](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48138008071) y [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48138008097) PASS. Delta tras merge limitado a bitácoras y métrica; History, filtros y cuenta canónica protegidos. [#143](https://github.com/michels-lab/IG-Cleaner-Pro/pull/143) candidato anterior `d18b1660660cb1cc4c307512191e929e1ee77e3e` con 6/6 workflows SUCCESS; reconciliado sobre History en `ace02915caf0c3ad25dd1073bea501d116d1026f`, conserva prueba de veto tardío y añade diagnóstico de cambio de cuenta; CI combinado pendiente. v120.83 confirmada estable, v120.84 reservada; autorización previa consumida y gates físicos pendientes. No nueva publicación ni acciones reales.

---

## Granada 8-dic-2026 — #143 segundo candidato

**58% → 58% (7/12).** Primer candidato `a2d5369413d51c4df74d0771c56bfcbd6550526f`: Desktop visual y Profile Counts PASS; [CI general](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48137943854) falló en `review-current-vs-historical.test.cjs` por etiqueta española antigua, no por el valor del contador. [Segundo candidato](https://github.com/michels-lab/IG-Cleaner-Pro/commit/d18b1660660cb1cc4c307512191e929e1ee77e3e) conserva cantidades exactas, adapta únicamente sus etiquetas, incorpora main con #418 y suma ocho archivos respecto de main. CI exact-head nuevo pendiente; no merge ni release.

---

## Granada 8-dic-2026 — recuperación de traducción Windows #143

**58% → 58% (7/12 P0).** [#143](https://github.com/michels-lab/IG-Cleaner-Pro/pull/143) recuperado sin force ni rama nueva: candidato `a2d5369413d51c4df74d0771c56bfcbd6550526f` sobre main `d462140715e2ab02ab0f9ce4a61be327e46adf7c`, siete archivos, 66 grupos de traducción Desktop recuperados y dos adaptados, cuatro grupos del launcher recuperados más tres mensajes adicionales, UI de dos ventanas y Double Check conservadas. Invariantes de texto y claves históricas comprobadas; seis workflows exact-head iniciados, pendientes al corte. No merge de #143 ni release. [#418](https://github.com/michels-lab/IG-Cleaner-Pro/pull/418) integrado concurrentemente `43246271fd507b6fe8f14ba82d8d875b0b069c9f` con 9/9 jobs; #413 sigue siendo trabajo concurrente. Estable v120.83; cinco hitos reales y #416 pendientes. Ninguna acción real Instagram.

---

## Granada 8-dic-2026 — recibo oficial y protección History

**58% → 58% (7/12 P0).** [#418](https://github.com/michels-lab/IG-Cleaner-Pro/pull/418) integrado `43246271fd507b6fe8f14ba82d8d875b0b069c9f`, candidato `9a73d63ccc1730c1fc23d17b1bae1eef4470b9aa`, 9/9 jobs en seis workflows; delta posterior al candidato limitado a documentación. [Windows](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48136294883) y [contrato de distribución](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48136294903) PASS. En main, v120.83 es estable y su autorización consumida; v120.84 reservada sin autorización. [#413](https://github.com/michels-lab/IG-Cleaner-Pro/pull/413) candidato `53dab1596ad384d0612a5aaf561ed65aeed0e5b3`: fixture de veto tardío armado en clic tras sync inicial, render History valida identidad antes de repintar filtros y prueba negativa cambio+filtro en una misma tarea. CI pendiente; no merge ni release nuevo. Cinco gates físicos y #416 pendientes.

---

## Granada 8-dic-2026 — convergencia Chrome y History

**58% → 58% (7/12 P0)**. [#420](https://github.com/michels-lab/IG-Cleaner-Pro/pull/420) integrado en `fd187883f5c384f8f9bf5a99cb692cf3ba586494`, candidato `d7b6638d05de8e58f38a7b48ebdd0ad5903d98a8`: 7/7 jobs en cinco workflows exitosos, árbol integrado idéntico al probado. [Windows instalado](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48106130281), [CI general](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48106130297), [Profile Counts](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48106130396), [auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/audits/2026-12-08-chrome-lane-collector-live-isolation.md). Exclusión de perfil Chrome entre procesos, Collector, LiveRelationships y probe. [#413](https://github.com/michels-lab/IG-Cleaner-Pro/pull/413) actualizado sin force y con tres archivos originales sobre main `0242607afae386fccbc592d776828f740ed5bba1`, candidato `52f73192b3404ed0ac61a456fc1178abdd92b963`, CI pendiente. [v120.83](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83) confirmada en Releases API, nueve activos y 4/4 jobs del publicador; no nueva distribución. #418 recibo sigue pendiente; #416 y cinco hitos reales sin validar. Ninguna acción real en Instagram.

---

## Granada 25-nov-2026 — v120.83 FINAL publicada: reparación de arranque

[Release oficial](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83), exact tagged source `23a4759b0aae444e876f54017050f59a252720e3`, [publicador #45568444602](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/45568444602) **4/4 SUCCESS**, nueve activos SHA-256. Instalador Windows y selector nativo instalado (dos botones y Cancel), actualización y conservación de datos, render visual y Android firmado en emulador aprobados. [Recibo](docs/GRANADA_V12083_FINAL_RECEIPT_2026-11-25.md). #416 aceptación física pendiente; #413 desarrollo independiente excluido. Ruta P0 **58% (7/12)**; v120.84 reservada sin autorización. No RC/beta.

---

## Granada 25-nov-2026 — v120.83: reparación de arranque normal Windows

P0 [#416](https://github.com/michels-lab/IG-Cleaner-Pro/issues/416): v120.82 falla en el selector nativo en el equipo del propietario. [#414](https://github.com/michels-lab/IG-Cleaner-Pro/pull/414) MERGED `940e657ca465580f5bcf02da01b24fefcb147dfa`, 6/6 exact-head SUCCESS; [Windows installed runtime/upgrade/data preservation PASS](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/45540032613/job/138956033580), incluye prueba de ambos botones reales y Cancel. ABI packed, fallback, ventanas disponibles, mismos directorios. v120.83 FINAL solicitada bajo autorización Granada para hotfix, no publicada todavía. v120.82 sigue estable publicada pero con fallo físico de arranque. #413 independiente excluido. Ruta histórica P0 58% (7/12); aceptación física pendiente. No RC/beta.

---

## Granada 8-dic-2026 (continuación) — aislamiento ChromeLaneLease en Profile Counts, LiveRelationships y DeveloperLiveProbe

**58% → 58% (7/12 hitos P0).** En rama `granada/chrome-lane-collector-live-20261208` (base `077a0034`), `Collector._run`, `LiveRelationships._run_with_lease` y `DeveloperLiveProbe._run` adquieren `ChromeLaneLease` antes de abrir Playwright, cierran `browser` dentro del lease y fallan cerrado si el perfil Chrome ya está reservado por otro proceso. [Auditoría](audits/2026-12-08-chrome-lane-collector-live-isolation.md). Validado localmente con 4 pruebas negativas nuevas (`test_chrome_lane_collector_live_isolation.py`, 4/4) y 47 pruebas de regresión relacionadas (bridge 19/19, live snapshot 9/9, developer probe 5/5, interlock 6/6, recheck 8/8), sin Instagram real ni publicación; CI de rama y merge pendientes.

---

## Granada 8-dic-2026 — aislamiento de Recheck en Windows

**58% → 58% (7/12 hitos P0).** Los guardas Windows de Recheck y la contabilidad de visitas del mismo instante se integraron en `main`, merge `c0b5e00439de0c99bf5a2116f16d1ca67f203e86`. El SHA `13ff214ccfd874ef25822a40e4e88e23ba3d7c9b` del [PR #419](https://github.com/michels-lab/IG-Cleaner-Pro/pull/419/checks) pasó 8/8 controles y el árbol integrado coincidió con el probado. [Windows Setup](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48092484780/job/147569569366) confirmó instalación, arranque, actualización, desinstalación y conservación de datos de prueba. [Auditoría y regresiones](audits/2026-12-08-windows-robot-recheck-isolation.md).

GitHub confirma [v120.83 estable](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83) publicada el 25-nov-2026, con 9 activos y [4/4 jobs del publicador](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/45568444602). Este corte usa esa fuente por encima de las entradas históricas. El recibo y los metadatos de distribución siguen en [#418](https://github.com/michels-lab/IG-Cleaner-Pro/pull/418). El History fijado al perfil sigue en [#413](https://github.com/michels-lab/IG-Cleaner-Pro/pull/413).

El SHA del merge de #419 pasó **6/6 workflows en `main`**. La ejecución posterior a la integración repitió las regresiones de Recheck y las pruebas instaladas de Windows. [Ejecución en `main`](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/48101303444).

Quedan cinco hitos en condiciones reales, cuota [#371](https://github.com/michels-lab/IG-Cleaner-Pro/issues/371), dos ventanas y sesiones [#377](https://github.com/michels-lab/IG-Cleaner-Pro/issues/377), contador Focus al recargar [#360](https://github.com/michels-lab/IG-Cleaner-Pro/issues/360), Unfollow [#164](https://github.com/michels-lab/IG-Cleaner-Pro/issues/164) y Cancel Pending [#172](https://github.com/michels-lab/IG-Cleaner-Pro/issues/172). El arranque del hotfix en el equipo del propietario [#416](https://github.com/michels-lab/IG-Cleaner-Pro/issues/416) sigue pendiente por separado.

---

## Granada v120.82 FINAL publicada — 24-nov-2026

[Release oficial](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.82), exact tagged source `84b84e7a5dec057a869b72fe149dfde3f037cf00`, [publicador #45358286199](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/45358286199) **4/4 SUCCESS**, 9 activos con SHA-256, Windows Setup instalado/iniciado/desinstalado, Android firmado instalado/iniciado en emulador y capturas Home/About verificadas. [Recibo](docs/GRANADA_V12082_FINAL_RECEIPT_2026-11-24.md). #409/#410/#411 incluidos. #413 y #414 son desarrollo posterior independiente; no incluidos. Avance **58% (7/12)**, aceptación física sigue pendiente #371/#377/#360/#164/#172. Autorización única consumida; v120.83 reservada no autorizada. No RC ni beta.

---

## v120.82 — FINAL release requested (24-Nov-2026)

Owner explicitly authorized official stable distribution for subsequent physical testing. Source #409, #410 and #411 integrated; #411 6/6 exact-head SUCCESS. Latest published remains v120.81 until governed publisher succeeds. All exact-source installer, signed APK, rendered UI and checksum gates remain mandatory. P0 58% (7/12), five real-account/device milestones pending. No RC, beta or Developer publication.

- [#409](https://github.com/michels-lab/IG-Cleaner-Pro/pull/409): account-bound cloud DELETE and export, preserve local history on registry refresh.
- [#410](https://github.com/michels-lab/IG-Cleaner-Pro/pull/410): reject hidden/offscreen/transparent identity controls.
- [#411](https://github.com/michels-lab/IG-Cleaner-Pro/pull/411): independent Automations batch status and 8-second local journal deadline, partial/unknown counts and retry.

---

## GRANADA 24-nov-2026 — #410 integrado; #411 Automations responsive

**58% (7/12) → 58% (7/12).** [#410](https://github.com/michels-lab/IG-Cleaner-Pro/pull/410) integrado `7e3dd5420362c9e235b9966da5e5bffc8955da5f`, 8/8 SUCCESS exact-head `5e6e84f035974b02b920f39fa344b995b4295065`. [Auditoría](docs/audits/2026-11-24-visible-owner-controls-viewport.md). [#411](https://github.com/michels-lab/IG-Cleaner-Pro/pull/411) abierto HEAD `16f4f7f30a385471ceb0f0ca7fc02b66a4d7a196`: tiempo máximo de lectura local 8 s incluso JSON, estado de tanda independiente del historial, reintento tras fallo, supervisor no verificable no equivale a detenido. Regresión Chromium de timeout parcial, total y recuperación en revisión; CI pendiente. No modificación de datos ni acciones Instagram reales. Cinco hitos físicos #371/#377/#360/#164/#172 pendientes. FINAL v120.81 publicada; #409/#410 no distribuidos y #411 no integrado; v120.82 retenida.

---

## GRANADA 24-nov-2026 — PR #410 abierto, owner identity viewport; avance 58% (7/12)

**Código propuesto** [PR #410](https://github.com/michels-lab/IG-Cleaner-Pro/pull/410): la navegación de perfil y Edit profile deben estar realmente visibles en pantalla para servir como prueba de identidad de la sesión Chrome, sin confiar en controles desplazados o transparentes. [Regresiones Chromium y auditoría](audits/2026-11-24-visible-owner-controls-viewport.md). **Pendiente verificación CI exact-head y merge**; sin actividad sobre cuenta real.

**Porcentaje 58% → 58% (7/12)**; no se suman hitos por reforzar código. Pendientes P0 #371, #377, #360, #164, #172, y verificación física #230. Última FINAL oficial v120.81, código #409 aún no publicado; PR #410 tampoco. v120.82 reservada, `release_hold=true` y `owner_physical_acceptance=false`.

---

## GRANADA 24-nov-2026 — PR #409 integrado · CI 9/9 · avance 58% (7/12)

**Cambio real de código:** [PR #409](https://github.com/michels-lab/IG-Cleaner-Pro/pull/409) **MERGED** `61e18ef212815c0939cfcc720e78692c0d9acb2b` tras **9/9 controles SUCCESS exact-head** `12f519bb40bc8c8efe2a6e4d91418d9a4bd5e1c8` (Desktop real/contratos, Windows Setup instalado, Android WebView/render, firma de CI, Supabase). [Auditoría de causa raíz](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/audits/2026-11-24-global-operations-account-aba-fence.md).

- Captura dueño/cuenta/generación **al iniciar** export y DELETE CLOUD, respaldo y eliminación individual; revalida después de cada await, página, confirmación, borrado y antes de completar o cerrar sesión. Una confirmación de A **no puede continuar bajo B**, incluso al regresar a A (A→B→A).
- `refreshInstagramAccounts` descarta respuestas obsoletas por epoch de solicitud y cambio de perfil/propietario; ya **no** llama `purgeLocalWorkspace` durante una simple actualización. Un perfil ausente de la nube puede salir del selector, pero sus historiales originales locales/IndexedDB quedan preservados. El borrado local exige eliminación individual explícitamente confirmada y guardas posteriores a esperas de IndexedDB.
- Timer de Double Check congelado a su propietario desde que se programa; exportación con múltiples páginas falla íntegramente ante cambio de cuenta en vez de producir archivos cruzados. [Nueva prueba negativa de funciones reales](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/tests/cloud-owner-global-lifecycle-aba.test.cjs), con cuentas ficticias, sin clics reales ni conexión Instagram.

**Métrica global:** **58% (7/12) → 58% (7/12)**. No sumar hitos por compilar o fusionar. Cinco hitos P0 reales aún abiertos: #371 cuota real Focus, #377 dos sesiones Windows, #360 contador tras recargar y A→B→A, #164 Unfollow real, #172 Cancel Pending real. El usuario aún debe probar en navegador/cuentas/dispositivos físicos; **no** se declararon robots exitosos sobre Instagram.

**Distribución:** [v120.81 FINAL](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.81) es la última **publicada**, anterior a #409; **este cambio NO está en v120.81**. v120.82 está reservada **sin autorización**; `release_hold=true`, `owner_final_acceptance=false`. No RC ni publicación automática.


---

## Granada v120.81 FINAL publicado — 23-nov-2026 Saltillo (24-nov UTC)

**Evidencia oficial:** [GitHub FINAL v120.81](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.81), tag fuente exacta `fc1cd03a476dc4c5797e90e89e18d22733c34175`; [publicador gobernado #45319438358](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/45319438358) **4/4 SUCCESS**, **9 activos SHA-256 verificados**, instalada/iniciada APK Android firmada de producción en emulador, Setup Windows integrado instalado/iniciado/desinstalado y capturas reales de Home/About en Android y Desktop. [Recibo de nueve activos](GRANADA_V12081_FINAL_RECEIPT_2026-11-23.md) . PR de publicación [#407](https://github.com/michels-lab/IG-Cleaner-Pro/pull/407) **10/10 SUCCESS exact-head**; código fuente #404/#405/#406 previamente integrado.

**Avance P0 anterior → actual: 50% (6/12) → 58% (7/12)** por el hito nuevo y real `stable_publish`. Cinco hitos restantes **NO** validados con cuentas/dispositivos reales: Focus 30 cuota/contador al recargar, dos ventanas Windows con distintas sesiones IG al mismo tiempo, confirmación Unfollow de objetivo exacto, Cancel Pending real, y otros escenarios de aceptación física/estado. La ruta 12/12 mide este P0, no todo el código histórico.

**Gobierno:** v120.81 ya es la última pública estable, la autorización única fue consumida; próxima v120.82 **reservada, no autorizada**. `release_hold=true`, `owner_final_acceptance=false` permanecen: una entrega para que el dueño la evalúe NO equivale a aceptar funcionalidades en Instagram real. Datos locales/historial intactos en pruebas simuladas; exportar backup antes de actualizar. No RC ni Developer release. Bitácora maestra y Main Repo deben concordar con el SHA real.

### Historial anterior a la publicación FINAL v120.81

**GRANADA 23-nov-2026 — v120.81 solicitud oficial activada; todavía NO publicada**

- **Código fusionado:** #404 (`c0fa2b61`, 10/10 CI), #405 (`c6d3ec41`, 7/7 CI), #406 (`57d596f1`, 9/9 CI): evita descargas y subidas atrasadas A→B→A, cambio de dueño entre fases del Sync, falso contador/history Windows y recarga de estados. Son pruebas de producción simuladas, no acciones reales sobre Instagram.
- **Publicación solicitada:** [PR #407](https://github.com/michels-lab/IG-Cleaner-Pro/pull/407) **MERGED** `fc1cd03a476dc4c5797e90e89e18d22733c34175`; `.michelslab/release-request.json` solicita sólo **v120.81 FINAL estable** para que el dueño la pruebe físicamente después. Reconciliados Gradle `12081`, Android signing `120.81` con certificado permanente sin cambiar, Desktop About `v120.81` y manifest de nueve activos. La revisión PR cerró con 9/10 CI SUCCESS y el visual Desktop aún ejecutándose, sin failures; el **publicador independiente** revalida visual/instalación/firma exact-SHA.
- **Workflow oficial:** [run #45319438358](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/45319438358) creado para el SHA del merge. Al cierre está **queued, release v120.81 aún NO disponible**. Última [v120.80](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.80) verificada con nueve assets. No declarar publicación hasta cuatro jobs oficiales SUCCESS, tag real, activos y SHA256SUMS.
- **Avance anterior → actual 50% → 50% = 6/12 hitos.** Publicación, cuando se verifique, podrá completar el hito 7; no se finge real Focus30/counter no rebound, ventanas A/B independientes con login, Unfollow real, Cancel Pending, teléfono Samsung/upgrade y export privada. `release_hold=true`, `owner_final_acceptance=false` significa producto pendiente aunque el usuario pidió distribución única para pruebas físicas posteriores. No RC/beta/Developer.


**GRANADA 23-nov-2026 — estado actual: 50% (6/12 hitos físicos P0).** [PR #405](https://github.com/michels-lab/IG-Cleaner-Pro/pull/405) **MERGED** como `c6d3ec4144a5d682589af98f39f4ddc0badbbfc2`, **7/7 checks SUCCESS exact-head** `32a78d9be624d79e0407726b285b30862841d456`; el historial nativo Windows rechaza respuestas atrasadas A→B→A. [PR #406](https://github.com/michels-lab/IG-Cleaner-Pro/pull/406) **OPEN en CI**, HEAD `711ace0054be8376b78b5cbd76b4c490b4e0b247`: barreras de owner/cuenta/generación **antes** de `ensureAuth()`, en la sincronización multi-etapa y en subidas por tandas de listas, eventos y Focus. La prueba nueva detectó que su fixture asumía ejecución sincronía de microtasks de otro contexto VM; se corrigió el tiempo y se registra diagnóstico. **No certificar CI, merge ni release de #406 sin resultado exact-head.** Real Chrome Focus30, dos ventanas físicas y Unfollow/Cancel real siguen pendientes. Estable publicada **v120.80**, v120.81 no publicada.

**CORTE VALIDADO — 23-nov-2026 · GRANADA P0: 6/12 = 50% (sin cambio).** [PR #404](https://github.com/michels-lab/IG-Cleaner-Pro/pull/404) **MERGED** como `c0fa2b61f56127d92fd60f57181b59ed8e301d88` tras **10/10 checks SUCCESS exact-head** `739b93c4f69abe116584d5091341453fa48713d0`: los resultados de nube Reviewed/Pending, Following/Followers y Double Check que llegan tarde tras A→B→A quedan rechazados antes de mutación. [PR #405](https://github.com/michels-lab/IG-Cleaner-Pro/pull/405) **ABIERTO en CI**, HEAD `a75f06b544fa4a9f4d645ff3ae4883a16c9a7c39`: también protege el historial y contadores read-only del panel nativo de Windows frente a respuestas A→B→A con generación por cuenta, y añade prueba de Chromium real sin Instagram, más CI instalado. **No hay QA física** de #371/#377/#360/#164/#172; estable pública [v120.80](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.80), v120.81 retenida; no cerrar issues por código ni falsificar 100%.

**ESTADO VIGENTE — 23-nov-2026 · GRANADA InstaCleaner P0: 6/12 (50%) criterios físicos.** [PR #403](https://github.com/michels-lab/IG-Cleaner-Pro/pull/403) **MERGED** como `c39942be25b6528eb386c8dd3ca0f4e44735b654` tras **10/10 checks exact-head SUCCESS**: un lote ilegible de Focus no se reemplaza sin aprobación; el borrado confirmado requiere eliminación real del navegador. [PR #404](https://github.com/michels-lab/IG-Cleaner-Pro/pull/404) **ABIERTO en CI**: protege contra datos atrasados A→B / A→B→A y cambios de propietario al sincronizar Reviewed, Following/Followers/Pending y Double Check. No se mezclan datos entre cuentas por una respuesta tardía. #400/#401/#402/#403 están fusionados. **No se ha completado la aceptación física** #371/#360/#377/#164/#172. Estable publicada **v120.80**; v120.81 continúa retenida. Los cortes siguientes son históricos.

**ESTADO VIGENTE — 23-nov-2026 · Granada P0: 6/12 hitos de aceptación (50%).** Los cambios fuente [PR #401](https://github.com/michels-lab/IG-Cleaner-Pro/pull/401) (**MERGED** `0343bea327585c98038e861e338cdd749b6aed91`, **7/7 checks SUCCESS**, Windows integrado superó rerun específico) y [PR #402](https://github.com/michels-lab/IG-Cleaner-Pro/pull/402) (**MERGED** `5db379e9edc5913e6b34bc2a831027abd292aff1`, **10/10 SUCCESS**) ya están en `main`: robots con WAL/sin éxito falso y Focus con fallback v4 sin pérdida de datos. **PR #403** ([lote corrupto no se sobreescribe](https://github.com/michels-lab/IG-Cleaner-Pro/pull/403)) permanece **ABIERTO en CI** y no está fusionado. La última versión pública estable sigue siendo **v120.80**; v120.81 está retenida. Los hitos físicos #371, #360, #377, #164 y #172 **siguen sin aceptación del propietario**: no elevar 6/12 por CI ni presentar las pruebas offline como clicks reales de Instagram. Los cortes anteriores debajo son históricos y NO sustituyen este estado.

**GRANADA 23-nov-2026, continuación #401 — progreso 6/12 = 50% sin incremento.** La rama [PR #401](https://github.com/michels-lab/IG-Cleaner-Pro/pull/401) se amplió para rechazar un `OK` de Unfollow/Cancel si su pestaña Chrome cerró ANTES del commit del resultado, aunque ya exista `click_intent` de la tanda. Queda `Review` con la WAL original, no permite continuar al siguiente objetivo ni considerar cierre manual como éxito. Regresión integrada para ambas tareas. **SHA exacto** `e8a0e5942b63a7182ca063303ddab44e9a1d0311`: al último corte **4/7 checks SUCCESS** (offline, Supabase RLS, Android build y visual HTML); aún en curso Desktop, Windows integrado y Android visual. No declarar merge/release. PR #400 ya fusionado con 7/7 checks; última estable v120.80 y v120.81 retenida hasta aceptación física #371/#360/#377/#164/#172.

**GRANADA 23-nov-2026 — Windows robot P0, 50% → 50% (6/12 hitos).** [PR #400](https://github.com/michels-lab/IG-Cleaner-Pro/pull/400) **MERGED** como `360c5745bccd658a7616f6141c6c30bf3b252aa7` tras 7/7 checks exact-head SUCCESS: no repetir un perfil cuando Chrome cierra su pestaña sin resultado confirmado, conservar Review y bloquear replay. [PR #401](https://github.com/michels-lab/IG-Cleaner-Pro/pull/401), HEAD `d3e3c41ee43d9c0396a405fc335cf2d67cb2fa8b`, **abierto**, añade guardia de `ok` exigiendo WAL exacto de la tanda y escritura final transaccional antes de publicar resultado en RAM. La primera CI del PR falló por firmas incompletas en las nuevas pruebas simuladas; se corrigieron y **5/7 checks exact-head SUCCESS** al último corte (offline, Android build, Android About, HTML visual y Supabase). Siguen **IN_PROGRESS** contrato Desktop y Windows Setup integrado: **NO afirmar merge de #401 ni release**. El 50% es 6/12 de los criterios fijos P0 y NO aceptación física real. Siguen abiertos #371, #360, #377, #164 y #172; pública estable v120.80, v120.81 retenida.

# InstaCleaner Pro — avance global verificable

**GRANADA 20-nov-2026 — nuevo cierre #399: Focus/Pending HTML (50% → 50%, 6/12 hitos).** Se encontró un defecto pendiente del HTML independiente: ante cuota de almacenamiento agotada, Focus 30 detenía las aperturas pero **no ofrecía recuperación visible**; el HTML también afirmaba que había abierto perfiles cuando solo había solicitado popups. El [PR #399](https://github.com/michels-lab/IG-Cleaner-Pro/pull/399), fusionado en `main` [`02bbb1b`](https://github.com/michels-lab/IG-Cleaner-Pro/commit/02bbb1b5f49c9fb07aa2965819b4c9db9bfd30fb) tras **5/5 verificaciones SUCCESS**, incorpora **Reintentar guardar y abrir** con tanda exacta de 30, diagnóstico anonimizado, botones Reviewed desactivados hasta guardar, aislamiento de cuenta/modo y no etiquetar pestañas solicitadas como visitas. Se corrigió además un segundo problema #360: Pending ahora persiste **dos** registros (tanda activa y `pendingOpenedSet`) antes de cualquier apertura; ante falla del segundo, restaura los contadores en RAM, mantiene la tanda recuperable y no abre pestañas; ambos botones de reapertura exigen el mismo registro. Regresión de producción con cuota simulada, datos anteriores intactos, A→B, cero aperturas bajo fallo y 30 tras recuperación. **Aún sin aceptación física real de Chrome**, del robot Unfollow/Cancel Pending ni publicación v120.81. Seguimos 50% según los 12 criterios fijos de aceptación, no según código escrito. Auditoría: [detalle](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/audits/2026-11-20-focus-standalone-quota-retry.md). Validación de `main` posterior a fusión todavía en curso al anotar esta entrada.


**GRANADA 20-nov-2026 — INTEGRACIÓN REAL: 3 PR fusionados, 50% → 50% (6/12 hitos de aceptación).** [#396](https://github.com/michels-lab/IG-Cleaner-Pro/pull/396) fusionado como [`9eee09e`](https://github.com/michels-lab/IG-Cleaner-Pro/commit/9eee09e99a1e9e164b10606c0c7966dda236a2d1) (**7/7 controles SUCCESS**): Windows A/B, cierre seguro del puente local y validación instalador real completa. [#397](https://github.com/michels-lab/IG-Cleaner-Pro/pull/397) fusionado como [`ade9e3e`](https://github.com/michels-lab/IG-Cleaner-Pro/commit/ade9e3e8e68e8b004f17cb4a84881e2c57392c28) (**10/10 controles SUCCESS**): Focus v3 sin pérdida, paridad del HTML standalone, error de cuota sin aperturas ni contadores ficticios, 789 historiales + 30 perfiles y A→B→A en pruebas. [#398](https://github.com/michels-lab/IG-Cleaner-Pro/pull/398) fusionado como [`79475dd`](https://github.com/michels-lab/IG-Cleaner-Pro/commit/79475dd7a1b05e35f7a7de77f2223a7ffc95788f) (**6/6 controles SUCCESS**): el auditor ahora regenera los reportes ante actualizaciones simultáneas de `main` y tiene regresión real con dos escritores Git. **Integración del código ≠ pruebas físicas de Instagram**; #371/#377/#360/#164/#172 abiertos, v120.81 no publicada ni aprobada. Las suites de `main` posteriores a las fusiones siguen ejecutándose al registrar esta bitácora. La versión pública continúa siendo v120.80. El **50%** se refiere a *aceptación física/release + source* de la ruta fija de 12 hitos, **no** significa que solo se haya escrito la mitad del software.


**Granada 20-nov-2026 — desbloqueo del CI Windows (50% → 50%).** Se diagnosticó el bloqueo compartido de [PR #396](https://github.com/michels-lab/IG-Cleaner-Pro/pull/396) y [PR #397](https://github.com/michels-lab/IG-Cleaner-Pro/pull/397): `timeout-minutes: 35` cancelaba el job integrado de Windows antes de completar compilación/instalación, con tres subprocessos protegidos por límites propios de 600+240+900 s y dependencias previas. Se elevó **solo el presupuesto del job a 65 minutos**, preservando **todas** las pruebas individuales, y se sincronizó el archivo de workflow en ambas ramas para evitar conflictos de merge. CI nuevo exact-head: [#396 `7a28d4fd`](https://github.com/michels-lab/IG-Cleaner-Pro/actions/runs/44840304865) y [#397 `ad52281c`](https://github.com/michels-lab/IG-Cleaner-Pro/pull/397). Validación en ejecución; *no hay merge ni aprobación de Windows instalador afirmados todavía*. Los defectos corregidos en fuente son arranque/cierre de controlador Windows y compactación/rollback de Focus; la validación física real #371/#377/#360/#164/#172 y v120.81 siguen pendientes. Progreso 6/12 = 50% y versión pública v120.80 sin cambios.


**Granada P0 20-nov-2026 — 50% → 50% (6/12).** Fuente en [PR #396](https://github.com/michels-lab/IG-Cleaner-Pro/pull/396) (arranque/cierre Windows con dos slots, sin controlador local huérfano) y [PR #397](https://github.com/michels-lab/IG-Cleaner-Pro/pull/397) (HTML standalone + Desktop: historial v3 lossless, tandas compactas, evitar aperturas y contadores ficticios cuando quota rechaza el guardado). Ambas ramas tienen cambios y regresiones, con **QA exact-head en curso** al registrar este corte: CI Desktop de Focus y prueba visual HTML SUCCESS; queda QA Windows instalado y otras plataformas. No se fusionan o publican mientras falten gates. Auditorías en ramas: [Windows](https://github.com/michels-lab/IG-Cleaner-Pro/blob/granada/windows-startup-failure-recovery-20261120/docs/audits/2026-11-20-windows-startup-recovery.md) y [Focus](https://github.com/michels-lab/IG-Cleaner-Pro/blob/granada/focus-lossless-history-v3-20261120/docs/audits/2026-11-20-focus-lossless-history-v3.md). **No prueba física:** #371/#377/#360/#164/#172 abiertos. v120.80 última release estable; v120.81 retenida.


**Continuación QA 20-nov-2026 — 50% → 50% (6/12).** [PR #395](https://github.com/michels-lab/IG-Cleaner-Pro/pull/395) **FUSIONADO en `main`** como [`badf10cd`](https://github.com/michels-lab/IG-Cleaner-Pro/commit/badf10cd98b4bfc43c8879d162e83f994667de66) tras **5/5 controles exact-head SUCCESS** (CI Desktop/Android + Supabase RLS, visual Desktop y Android). La prueba real de ambos entrypoints preserva 789 revisiones anteriores y suma 30 nuevas frente a quota, recarga y A→B→A. [Auditoría local](audits/2026-11-20-focus-789-existing-decisions.md). **No es prueba Chrome real** ni arregla la cuota física; #360/#371/#377 y Unfollow/Cancel siguen abiertos. Versión pública v120.80; v120.81 retenida.


**Granada 2026-11-19 — guard de identidad Chrome del robot:** [PR #394](https://github.com/michels-lab/IG-Cleaner-Pro/pull/394) **fusionado en `main`** como `3c6ad280f64fe7b870dee61b587575655ce47beb` tras **5/5 workflows exact-head SUCCESS**, incluyendo Windows Setup integrado y Chromium offline. Corrige el retorno prematuro de un dueño visible, ahora bloqueando clics si otra pestaña Instagram evidencia una cuenta distinta/login/challenge incluso sin cookie, o si el ID de sesión ligado cambió. No hace clics reales ni certifica dos cuentas físicas. **Progreso global: 50% → 50% (6/12 hitos)**; #230/#377 y otros P0 físicos siguen ABIERTOS. La estable pública sigue siendo v120.80; `release_hold=true` y v120.81 no se publicó.

**Corte:** 2026-11-19 · **Ruta:** cierre P0 y siguiente versión final estable v120.81.

## 50% estimado — 6/12 hitos de aceptación verificados

Fase actual: **fuente integrada en main y CI aprobada; validación física de propietario, funcionamiento real de robots y publicación de v120.81 pendientes**.

**Cómo se calculó:** los 12 hitos explícitos abajo tienen el mismo peso; solo se suma un hito cuando su tipo de evidencia se cumplió. Los primeros seis son **fuente/CI**, no aceptación humana ni acciones reales. No usar esto como % universal del código ni inferir que la app puede operar Instagram sin supervisión.

| N.º | Hito / criterio de aceptación | Resultado |
| --- | --- | --- |
| 1 | [Import ZIP y aislamiento lógico de perfiles en fuente/CI](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.80) | ✅ Fuente/CI verificada |
| 2 | [Elección de ventana primaria/secundaria y UI independiente, CI offline](https://github.com/michels-lab/IG-Cleaner-Pro/issues/377) | ✅ Fuente/CI verificada |
| 3 | [Perfiles reales de navegador del robot separados por ventana](https://github.com/michels-lab/IG-Cleaner-Pro/pull/391) | ✅ Fuente/CI verificada |
| 4 | [Registro de intención previa al clic y exclusión entre procesos](https://github.com/michels-lab/IG-Cleaner-Pro/issues/172) | ✅ Fuente/CI verificada |
| 5 | [Cancel Batch guardado recuperable tras reinicio con bloqueo de WAL](https://github.com/michels-lab/IG-Cleaner-Pro/pull/392) | ✅ Fuente/CI verificada |
| 6 | [Confirmación masiva Reviewed/Pending atómica y Double Check sin borrar decisiones anteriores](https://github.com/michels-lab/IG-Cleaner-Pro/pull/393) | ✅ Fuente/CI verificada |
| 7 | [Focus 30 bajo cuota real con historial grande, exportación y recuperación sin pérdida](https://github.com/michels-lab/IG-Cleaner-Pro/issues/371) | ⏳ Pendiente |
| 8 | [Dos ventanas Windows simultáneas con sesión IG A/B real y UX Automations aceptada](https://github.com/michels-lab/IG-Cleaner-Pro/issues/377) | ⏳ Pendiente |
| 9 | [30 revisiones reales, Recheck/Double, refresh/reinicio A→B→A sin rebote](https://github.com/michels-lab/IG-Cleaner-Pro/issues/360) | ⏳ Pendiente |
| 10 | [Unfollow real confirmado por objetivo y journal sin falsos OK/repeticiones](https://github.com/michels-lab/IG-Cleaner-Pro/issues/164) | ⏳ Pendiente |
| 11 | [Cancel Pending real, estado ya no solicitado y no reabrir perfiles resueltos](https://github.com/michels-lab/IG-Cleaner-Pro/issues/172) | ⏳ Pendiente |
| 12 | [v120.81 oficial: QA de distribución/aprobación de gates, activos y verificación posterior](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.80) | ⏳ Pendiente |

## Evidencia y punto de reentrada

- Fuente: #391 (sesiones independientes), #392 (Cancel Batch con WAL), **#393 integrado** en `fd52d8760ae0bc7e6863db123e17cd722b4afd8a` (Focus atómico).
- #393: **6/6** workflows en SUCCESS en el SHA de PR, incluyendo Windows integrado. Una prueba offline/CI jamás equivale a dos cuentas de Instagram reales.
- Última publicación confirmada: **[v120.80](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.80)**. v120.81 **no publicada**; `release_hold=true`, `owner_final_acceptance=false`.
- En la próxima Granada: verificar primero la CI/head/PRs en vivo; luego resolver #371 (cuota en navegador real), #360 (30 revisiones sin rebote), #377 (dos ventanas reales), #164/#172 (Unfollow/Cancel Pending con evidencia). No borrar historiales ni dar por hecho trabajo físico no realizado.
- Registro machine-readable en [`.michelslab/project-progress.json`](../.michelslab/project-progress.json). Tablero global: [Michel-Software-Standards](https://github.com/michels-lab/Michel-Software-Standards/blob/main/reports/PROJECT_PROGRESS.md). La bitácora local sigue siendo la fuente de detalle.
