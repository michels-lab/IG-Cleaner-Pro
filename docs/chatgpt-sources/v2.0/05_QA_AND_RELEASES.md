# InstaCleaner — QA, publicación y actualización sin perder datos

**Source 05/07 · v2.0 · 8 de diciembre de 2026.**  
**Repositorio dueño:** [michels-lab/IG-Cleaner-Pro](https://github.com/michels-lab/IG-Cleaner-Pro).  
**Corte de referencia:** `f00c1365917d03c602fb2480501198233a6d414e`.  
**Uso:** contexto durable para ChatGPT/Work, no reemplaza instrucciones vigentes, evidencias vivas ni autorización del propietario. Los enlaces fijados sirven para trazabilidad; leer `main` y el HEAD efectivo antes de actuar.

### QA y releases definitivos
Revisar suites reales y workflows vigentes: CI, desktop-rendered-ui, profile-counts-ci, Android companion/About/Developer, Windows instalado, release-docs-contract, file-governance y release. Los nombres de workflow no son evidencia suficiente; verificar run/job/conclusion y SHA exacto. Probar comportamiento real, casos negativos, sesión/cuenta, WAL/recuperación, UI visible, actualización/preservación, privacidad y compatibilidad. Pruebas sintéticas o emulador no equivalen a validación física Chrome/Instagram/Galaxy/Supabase del propietario.

Solo release **FINAL estable**: no RC, beta, prerelease pública, ni entregar artefacto de CI como release. El mandato maestro del 21-oct-2026 permite publicación condicional para la app objetivo cuando se invoca Granada y se superan todos los gates obligatorios vigentes. Hay textos locales históricos que exigen orden explícita o marcan versión retenida; consultar `.michelslab/release-request.json`, `AGENTS.md`, el maestro y los holds actuales para resolver autoridad antes de publicar. No convertir una versión reservada en una autorización. No publicar si hay un hold vigente o gate obligatorio faltante. Revisión visual humana del propietario posterior a publicación oficial, no una exigencia artificial previa; render/runtime automatizado obligatorio según reglas de producto.

El Desktop standalone HTML es un artefacto principal documentado, con imágenes/identidad embebidas; el ZIP puede ser paquete opcional. Verificar la matriz actual en `release/distribution-manifest.json` y workflow de release, incluyendo instalador Windows, artefactos Android firmados, integridad SHA-256, notas, actualizador y evidencia post-publicación. Mantener artefactos de prueba separados. Verificar release publicado real, no confundir candidato, versión de código ni tag con assets accesibles. Reportar lo no firmado/validado explícitamente.

## Matriz práctica de pruebas (seleccionar según diff)

| Área | Ejemplos de archivos existentes | Evidencia esperada |
|---|---|---|
| Importación y listas | `tests/zip-crc-integrity.test.cjs`, `zip-partial-relationships-preserve.test.cjs`, `pending-zip-shards-runtime.test.cjs` | import real de fixtures, CRC, parcial y preservación |
| Focus / persistencia | `tests/focus-confirmation-storage-popup-regression.test.cjs`, `focus-bulk-durable-confirmation.test.cjs`, `focus-counters-no-rebound.test.cjs`, `manual-reviewed-atomic-storage.test.cjs` | fallo de escritura, rollback, confirmación, no repetición |
| Cloud / historia | `tests/cloud-review-pagination-9896.test.cjs`, `cloud-review-monotonic.test.cjs`, `cloud-review-pull-account-aba.test.cjs`, `review-current-vs-historical.test.cjs` | cuenta correcta, paginación, no retroceso, estados distintos |
| Host Windows | `tests/test_native_desktop.py`, `test_windows_single_window_layout.py`, `test_windows_updater.py`, `test_action_click_wal.py`, `test_dual_chrome_sessions.py` | arranque, aislamiento, no replay, actualización y fail closed |
| Android | `android/app/src/androidTest/java/com/michelslab/igcleaner/FocusInsightsTest.java`, `InstagramAccountScopeTest.java`, `RememberedAccountSwitchTest.java`, `AboutRenderTest.java`, `DeveloperEditionTest.java` | instrumentación nativa/emulador con artefacto exacto |
| Privacidad | `supabase/tests/rls_isolation.sql`, `tests/rls-contract.py`, `privacy-contract.py` | RLS, owner y cuenta; no usar producción para fixtures |
| Render y artefactos | `tests/desktop-visual-smoke.cjs`, `desktop-standalone-smoke.cjs`, `test_android_release_visual_evidence.py`, `test_release_readiness_gate.py` | Home/About, UI afectada y distribución verificable |

Los archivos citados existen en el inventario de referencia. Antes de lanzar pruebas, leer suite y YAML actual para conocer comandos, dependencias y job exactos; esta tabla no afirma que todos se ejecutaron al crear Sources. No omitir un gate por tener una prueba unitaria verde.

## Workflows de navegación

En árbol consultado: `ci.yml`, `desktop-rendered-ui.yml`, `profile-counts-ci.yml`, `profile-counts-windows-preview.yml`, `android-companion.yml`, `android-about-visual.yml`, `android-developer-edition.yml`, `release-docs-contract.yml`, `release.yml`, `file-governance-audit.yml` y workflows históricos. Verificar si están habilitados y qué dispara cada uno. Un nombre preview o release antiguo no es canal de publicación autorizado. Usar artefactos internos solo como prueba, no etiquetarlos RC. Registrar run/job, head SHA, conclusión y resultado físico separado.

## Artefactos y release: control de verdad

El manifest consultado declara standalone HTML primario, ZIP secundario, APK firmado persistente y Setup Windows instalado desde Inicio. Para cada publicación verificar manifest vigente, `release/RELEASE_NOTES.md`, `.michelslab/release-request.json`, tag, versión, SHA, firma, checksum y workflow publicador. Consultar `GET /releases/latest` después de publicar y comprobar lista real de activos, no deducirla de manifest ni de README. La recepción documentada v120.83 incluía nueve assets y no incluía Developer; no extrapolar a otra versión. La reserva v120.84 del corte histórico no es autorización de publicación.

### Gates de migración y actualización

- Conservar almacenamiento y configuración previa; prueba de actualización/rollback y cuenta A/B con datos sintéticos, incluyendo historial, protegidos, Focus y snapshots. Verificar selección de versión estable y digest antes de instalar; no actualizar silenciosamente.
- Windows: Setup normal, arranque real, chooser y uninstaller; contrastar actualizador y manifest. APK: continuidad de firma, versión y paquete; lanzamiento con emulador, no confundir con equipo físico.
- HTML: standalone offline con identidad embebida; comprobar importación y preservar origin/backup antes de cambios destructivos. ZIP opcional no sustituye primary HTML cuando el contrato lo exige.
- UI: capturas reales de Home, About y superficies cambiadas en tamaños relevantes, temas e idioma. La revisión personal del dueño se realiza sobre estable oficial conforme a contrato; no pedir revisión de artefacto CI, no confundirla con render automatizado previo. Si un gate requerido de producto es realmente físico antes de release, resolver autoridad vigente; no saltarlo.

## Qué escribir al cierre

Tabla o resumen de pruebas ejecutadas y conclusión, SHA/PR/run, integrado vs no integrado, release publicada vs no publicada, gates de usuario/cuenta física pendientes, riesgos y punto de reentrada. No declarar release estable si es solo versión candidata. No introducir datos reales o secretos en logs ni modificar producción sin autorización específica.

## Referencias de verificación

- [`AGENTS.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/AGENTS.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/AGENTS.md)
- [`release/distribution-manifest.json`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/release/distribution-manifest.json) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/release/distribution-manifest.json)
- [`docs/UPDATE_AND_STATE_MIGRATION.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/docs/UPDATE_AND_STATE_MIGRATION.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/UPDATE_AND_STATE_MIGRATION.md)
- [`docs/GRANADA_V12083_FINAL_RECEIPT_2026-11-25.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/docs/GRANADA_V12083_FINAL_RECEIPT_2026-11-25.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/GRANADA_V12083_FINAL_RECEIPT_2026-11-25.md)
- [`.michelslab/release-request.json`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/.michelslab/release-request.json) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/.michelslab/release-request.json)

**Autoridad transversal:**

- [`standards/RELEASE_PROTOCOL.md`](https://github.com/michels-lab/Michel-Software-Standards/blob/93c6c86f20b4e86e9b0b608083afce095641c5b0/standards/RELEASE_PROTOCOL.md) · [versión vigente](https://github.com/michels-lab/Michel-Software-Standards/blob/main/standards/RELEASE_PROTOCOL.md)
- [`standards/RENDERED_UI_RELEASE_GATE.md`](https://github.com/michels-lab/Michel-Software-Standards/blob/93c6c86f20b4e86e9b0b608083afce095641c5b0/standards/RENDERED_UI_RELEASE_GATE.md) · [versión vigente](https://github.com/michels-lab/Michel-Software-Standards/blob/main/standards/RENDERED_UI_RELEASE_GATE.md)
- [`standards/RELEASE_INTEGRITY_STANDARD.md`](https://github.com/michels-lab/Michel-Software-Standards/blob/93c6c86f20b4e86e9b0b608083afce095641c5b0/standards/RELEASE_INTEGRITY_STANDARD.md) · [versión vigente](https://github.com/michels-lab/Michel-Software-Standards/blob/main/standards/RELEASE_INTEGRITY_STANDARD.md)
- [`standards/AGENT_RECURRENCE_PREVENTION_STANDARD.md`](https://github.com/michels-lab/Michel-Software-Standards/blob/93c6c86f20b4e86e9b0b608083afce095641c5b0/standards/AGENT_RECURRENCE_PREVENTION_STANDARD.md) · [versión vigente](https://github.com/michels-lab/Michel-Software-Standards/blob/main/standards/AGENT_RECURRENCE_PREVENTION_STANDARD.md)
