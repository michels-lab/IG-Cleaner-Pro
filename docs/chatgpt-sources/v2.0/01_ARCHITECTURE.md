# InstaCleaner — Arquitectura técnica y mapa de implementación

**Source 01/07 · v2.0 · 8 de diciembre de 2026.**  
**Repositorio dueño:** [michels-lab/IG-Cleaner-Pro](https://github.com/michels-lab/IG-Cleaner-Pro).  
**Corte de referencia:** `f00c1365917d03c602fb2480501198233a6d414e`.  
**Uso:** contexto durable para ChatGPT/Work, no reemplaza instrucciones vigentes, evidencias vivas ni autorización del propietario. Los enlaces fijados sirven para trazabilidad; leer `main` y el HEAD efectivo antes de actuar.

## Arquitectura según inventario de GitHub y documentación consultada

```text
Importación local ZIP/JSON/HTML → workspace compartido / datos normalizados
        ↓                          ↓
Desktop standalone / Windows       Android app + WebView + interfaces nativas
        ↓                          ↓
Estado local e historial           Cuenta y sesión + estado local
        └──── sync autenticado, RLS, account_key ────┘
                   Supabase (estado normalizado, NO archivos crudos)
Windows: host/controladores locales → Chrome del propietario bajo autorización específica
```

Es mapa conceptual para navegar, no una afirmación de que cada ruta está activa en todos los builds. Verificar entrypoint y build efectivo antes de tocar fuentes; no asumir que una copia HTML con nombre histórico tiene código obsoleto ni que el root index es el motor único.

| Capa | Ruta identificada en árbol | Qué inspeccionar |
|---|---|---|
| Web/Desktop | `desktop/ig_cleaner_pro_v120_27_synced_companion.html`, `index.html` | HTML/JS canónico, importación, estado, vistas, persistencia y sync; comprobar entrypoint activo |
| Empaquetado standalone | `tools/build_standalone_desktop_html.py` | Assets embebidos y contrato offline, origin y data migration |
| Android | `android/app/src/main/java/com/michelslab/igcleaner/MainActivity.java` | Ciclo de vida, puente nativo, vistas, account transitions |
| Android datos | `AccountSessionVault.java`, `SyncApi.java`, `FocusInsights.java`, `ProfileAdapter.java`, `WorkspaceProfileAdapter.java` (mismo paquete Java) | Cuenta, sync, Focus, presentación y aislamiento |
| Android WebView | `android/app/src/main/assets/ig_cleaner_workspace.html` | Paridad de workspace, navegación y sincronización con nativo |
| Host Windows | `tools/ig_cleaner_desktop.py` | Inicio, integración de workspace/controladores, estado local, salud y diagnóstico |
| Coordinación local | `tools/dual_action_coordinator.py`, `dual_action_workspaces.py`, `dual_chrome_sessions.py`, `dual_robot_lanes.py`, `chrome_lane_interlock.py`, `robot_interlock.py` | Identidad, exclusión, ciclo de vida, rutas de cada cuenta; probar sin usar sesión real |
| Relaciones y Profile Counts | `tools/profile_actions.py`, `profile_counts_robot.py`, `profile_counts_bridge.py`, `profile_counts_audit.py`, `profile_lists_live.py`, `live_relationship_snapshot.py` | Distinguir lectura, acciones y resultados; pruebas negativas con fixtures |
| Developer | `tools/developer_audit.py`, `developer_live_probe.py`, Android tests de Developer | Estado separado, reportes redactados, frontera de escritura |
| Persistencia cloud | `supabase/schema.sql`, `supabase/migrations/`, `supabase/tests/rls_isolation.sql` | RLS, `auth.uid()`, scope por cuenta, migración aditiva y concurrencia |
| Distribución | `release/distribution-manifest.json`, `release/android-signing.json`, `packaging/windows-installer/InstaCleanerPro.iss`, `tools/build_windows_installer.ps1` | Artifacts, firmado, versión, actualizador y preservación |
| Tests | `tests/`, `android/app/src/androidTest/` | Node/browser, Python, Android instrumentation, RLS y packaging |

Los nombres de módulos de la tabla son rutas existentes del árbol consultado; el rol preciso de cada función requiere leer la fuente del SHA objetivo. No crear un controlador paralelo si el actual admite reparación. No copiar Java, HTML o SQL de otras apps.

## Modelo de estado y fronteras

- El archivo crudo permanece local. El estado normalizado puede sincronizarse bajo usuario autenticado y scope de Instagram. El login IG Cleaner no identifica por sí solo una sesión de Instagram.
- En Desktop se documenta `localStorage` para metadatos/estado de revisión y `ig_cleaner_pro_history` IndexedDB para snapshots; validar schema y storage origin actuales. No borrar storage para recuperar fallos. Validar transacciones de cambios temporales, persistencia y rollback.
- `account_key` es identificador inmutable; el handle puede cambiar. El par Auth owner + `account_key` identifica el workspace. Dos cuentas con mismo username de perfil objetivo no comparten estado. `legacy` se conserva.
- En sync, comparar frescura de snapshots y revisión; no confundir un remoto parcial con una lista completa. Cero, desconocido y no disponible son estados distintos.
- Los módulos Windows tienen diarios/evidencia de intento y confirmación. Un resultado no observado no puede convertirse en éxito ni disparar reintentos irreversibles. Las pruebas deben verificar estados terminales válidos y conservar bytes históricos.

## Mapa de cambios por área

Para UI/Focus: identificar HTML fuente y espejo WebView generado, comprobar tests browser y nativos. Para sync: schema/migraciones, SyncApi y consumidores Web, pruebas RLS y carreras A→B→A. Para Windows: host/controller, pruebas de scopes, aislamiento, instalador y arranque. Para release: manifest, workflow, notas, firma y actualización; no editar artefactos generados como sustituto del productor. Cambios visuales requieren runtime real. En cada caso comprobar diff y roles de archivos con GitHub antes de modificar.

### Multi-cuenta: identidad y datos aislados
El login IG Cleaner/Supabase no es el perfil de Instagram. Un usuario autenticado puede tener varias identidades de Instagram independientes; el identificador opaco `account_key` es inmutable y no debe derivarse de un handle que puede cambiar. Aislar por usuario Auth + `account_key` todas las listas, revisiones, protegidos, snooze, Focus, Double Check, historial, snapshots, diarios y acciones. Nunca cruzar resultados de la misma cadena de username entre cuentas.

Preservar `legacy` y los datos previos a v120.39. Reasignar handle no equivale a migrar datos; un perfil vacío o duplicado no autoriza eliminar/fusionar. Cambios de identidad exigen comprobación de estado esperado para carreras. Cualquier borrado permitido requiere scope explícito, respaldo ofrecido, confirmación fuerte y operación transaccional/owner-bound; no borrar una cuenta o sus datos para corregir una inconsistencia. Las exportaciones de cloud JSON no son automáticamente restauración completa ni sustituto de backups locales.

En robots de Desktop, la preferencia es trabajar con dos sesiones/ventanas Chrome separadas para dos cuentas, cuando el contrato y la validación actuales lo permiten. Preguntar o determinar de forma explícita cuál cuenta inicia una tarea; no usar el perfil propio ni otra sesión por defecto. Validar puertos, controladores, identidad, tokens, locks, WAL y rutas de estado por separado. No afirmar que dos ventanas existen porque hay dos configuraciones.

### Privacidad, Supabase, backup y migración
Local-first: el ZIP/JSON/HTML crudo de Instagram permanece en el dispositivo; no subir exportaciones originales. Supabase sincroniza estado privado normalizado de la app y metadatos autenticados cuando se habilita. Consultar `docs/PRIVACY.md` y las migraciones actuales; la enumeración histórica de tablas incluye `list_snapshots`, `workspace_state`, `profile_state`, `focus_batches`, `focus_batch_items`, `audit_events`, `devices`, pero no se presume exhaustiva en el schema actual.

Aplicar RLS, owner isolation y account scope. Clientes solo contienen información pública/publishable necesaria, nunca service-role key, contraseñas, SMTP, OTP secreto, firma privada ni tokens guardados en Git. Las pruebas de aislamiento local no prueban el estado de Supabase de producción. Evitar cualquier modificación de producción no autorizada; usar datos sintéticos para tests y redactar logs, nombres, cookies, tokens, sesiones y contenidos privados.

No borrar registros ni resetear localStorage/IndexedDB/WAL para corregir un bug. Actualización segura con versiones, checksums y verificación de compatibilidad y preservación de datos, incluso rollback/backup cuando corresponda. La actualización Windows comprueba canal estable; descarga/ejecución del Setup bajo las confirmaciones del producto, no instalación oculta. Las migraciones destructivas requieren autorización específica y recuperación comprobada.

## Referencias de verificación

- [`docs/MULTI_INSTAGRAM_WORKSPACES.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/docs/MULTI_INSTAGRAM_WORKSPACES.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/MULTI_INSTAGRAM_WORKSPACES.md)
- [`docs/PRIVACY.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/docs/PRIVACY.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/PRIVACY.md)
- [`docs/UPDATE_AND_STATE_MIGRATION.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/docs/UPDATE_AND_STATE_MIGRATION.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/UPDATE_AND_STATE_MIGRATION.md)
- [`release/distribution-manifest.json`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/release/distribution-manifest.json) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/release/distribution-manifest.json)
- [`AGENTS.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/AGENTS.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/AGENTS.md)
- [`.michelslab/project.yml`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/.michelslab/project.yml) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/.michelslab/project.yml)
