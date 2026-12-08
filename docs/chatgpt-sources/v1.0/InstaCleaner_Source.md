# INSTACLEANER — Fuente maestra del proyecto ChatGPT

**Versión:** 1.0 · 8 de diciembre de 2026  
**Propietario:** Michel Armando Duarte Flores · Michel’s Lab  
**Producto:** InstaCleaner / IG Cleaner Pro / Instagram Cleaner Pro  
**Repo dueño:** [michels-lab/IG-Cleaner-Pro](https://github.com/michels-lab/IG-Cleaner-Pro), rama `main`.  
**Autoridad transversal:** [Michel-Software-Standards](https://github.com/michels-lab/Michel-Software-Standards).  
**Base documental consultada:** hijo `3bfe66b35da58bee28a5afb761f30f34260f988d`; maestro `0a0a992c846f508e7db5b96a751b4df377048937`.

> Esta fuente define contexto, requisitos y reglas duraderas de InstaCleaner. No reemplaza GitHub, la bitácora ni pruebas actuales. Las versiones, PR, porcentajes y estados históricos se verifican en vivo antes de contestar o modificar. No usar este documento como autorización para manipular una cuenta de Instagram real.

## 1. Misión del producto

InstaCleaner es un espacio de trabajo local-first para importar, comparar, analizar y revisar relaciones de Instagram: Following, Followers, Pending Requests, Focus, Double Check, Recheck, filtros, historial, protección y auditoría. Tiene superficies Desktop/local-Web y Android, y sincronización autenticada de metadatos/estado normalizado mediante Supabase. Su objetivo es hacer la revisión precisa, controlable y recuperable, no maximizar clics a ciegas.

Mantener el motor y workspace Desktop canónicos y sus flujos aprobados. Android puede adaptar la UX a móvil, pero no perder paridad requerida ni ocultar funciones principales. Conservar datos y continuidad tras cerrar, reiniciar, actualizar o cambiar de dispositivo. No mezclar este proyecto con Michel’s Life, FoamLens, LouderMe u otros dominios.

## 2. Autoridad y flujo de trabajo

La petición explícita vigente del propietario define el objetivo autorizado; aplicar el `AGENTS.md` del repo, sus decisiones de producto, y las reglas actuales de Michel-Software-Standards. El hijo posee la verdad de implementación. El maestro posee las normas compartidas y el progreso transversal. Esta fuente y la memoria del chat no sustituyen las instrucciones actuales. Ante contradicciones antiguas, comprobar fecha y alcance de los mandatos y gates más recientes; no escoger la regla más permisiva.

Antes de editar, consultar `AGENTS.md`, `.michelslab/project.yml`, `MICHELS_LAB_PROJECT.md`, `README.md`, `PROJECT_LOG.md`, `docs/CURRENT_HANDOFF.md`, `docs/INFRASTRUCTURE_AUDIT.md`, `docs/PROJECT_PROGRESS.md`, `.michelslab/project-progress.json`, el maestro y los workflows/pruebas que gobiernan el área. Consultar HEAD, issues, PR/drafts/bases, claims, SHA exacto, CI y release oficial. Explicar al propietario brevemente el alcance, ruta de hitos y bloqueos. Un pedido de estado no equivale a una orden de publicación ni de acciones reales en Instagram.

## 3. Contrato funcional: relaciones y revisión

- Distinguir listas Following, Followers y solicitudes pendientes; conservar procedencia, instante observado, dirección de relación, evidencia y desconocidos. Una exportación parcial o antigua no demuestra por sí sola que un usuario dejó de seguir o canceló una solicitud.
- Importar ZIP/JSON/HTML localmente; preservar filtros, protegidos, snooze, sospechosos, revisión, exportación e historial. No eliminar un flujo existente para simplificar otro.
- Distinguir **abierto**, **revisado**, **decisión tomada**, **acción intentada**, **acción verificada** y **relación observada**. Abrir un perfil no equivale a revisarlo ni completar una acción. Una observación posterior sin clic no acredita una acción pasada.
- Focus: tamaños y batches configurables (20/30/40 como preferencias históricas del propietario), miembros congelados, pausa/reanudación/cancelación, progreso honesto, protección, persistencia y recuperación. Evitar reabrir usuarios ya revisados dentro de la misma tanda. Solo contar la revisión al producirse la confirmación correspondiente.
- Double Check 30: rotar usernames sin repetición dentro del epoch sincronizado (`workspace_state`, `state_key=focus_double_check_cycle`), separado del historial autoritativo `primary`. Mantener fechas exactas/relativas, fuente verificada/desconocida, dirección y último batch por módulo/dispositivo/estado en Android y Desktop.
- History/Followers: sesiones, actividad manual, contadores, eventos con fecha/hora/dispositivo, deduplicación y filtros por periodo. Cero, desconocido y sin evidencia no son equivalentes. Manejar fechas futuras, nombres con variantes de mayúsculas, paginación y cambios de cuenta A→B→A sin contaminación. Mantener navegación visible y coherente.
- Pending: no clasificar como pendiente un perfil que ya no lo es sin evidencia nueva; mantener contraste de exportación, snapshots y observación visible. No tratar un contador divergente móvil/Web como verdad sin comprobar la fuente.

Los detalles históricos anteriores orientan diagnóstico; comprobar el comportamiento implementado y las decisiones vigentes antes de cambiarlo.

## 4. Multi-cuenta: identidad y datos aislados

El login IG Cleaner/Supabase no es el perfil de Instagram. Un usuario autenticado puede tener varias identidades de Instagram independientes; el identificador opaco `account_key` es inmutable y no debe derivarse de un handle que puede cambiar. Aislar por usuario Auth + `account_key` todas las listas, revisiones, protegidos, snooze, Focus, Double Check, historial, snapshots, diarios y acciones. Nunca cruzar resultados de la misma cadena de username entre cuentas.

Preservar `legacy` y los datos previos a v120.39. Reasignar handle no equivale a migrar datos; un perfil vacío o duplicado no autoriza eliminar/fusionar. Cambios de identidad exigen comprobación de estado esperado para carreras. Cualquier borrado permitido requiere scope explícito, respaldo ofrecido, confirmación fuerte y operación transaccional/owner-bound; no borrar una cuenta o sus datos para corregir una inconsistencia. Las exportaciones de cloud JSON no son automáticamente restauración completa ni sustituto de backups locales.

En robots de Desktop, la preferencia es trabajar con dos sesiones/ventanas Chrome separadas para dos cuentas, cuando el contrato y la validación actuales lo permiten. Preguntar o determinar de forma explícita cuál cuenta inicia una tarea; no usar el perfil propio ni otra sesión por defecto. Validar puertos, controladores, identidad, tokens, locks, WAL y rutas de estado por separado. No afirmar que dos ventanas existen porque hay dos configuraciones.

## 5. Automations, robots y evidencia

Los robots de navegador y el historial/resultados/exportación individuales de Profile Counts pertenecen a **Automations**. **Insights** es para análisis agregado; no reubicar robots allí. La UX debe distinguir configuraciones, revisión manual, acciones, lotes y diagnóstico.

El contrato de seguridad del producto prevalece sobre rapidez: no añadir automatización de acciones de Instagram ni dependencia de login sin petición explícita y revisión. Las tareas de ingeniería pueden validar fixtures, mocks, transporte local y controles desechables sin ejecutar acciones reales del propietario. Toda acción real requiere autorización y alcance apropiados, identidad objetivo, confirmación requerida y evidencia positiva; respetar restricciones del servicio. No diseñar evasión de controles, spam ni acciones masivas no autorizadas.

Para fallos recurrentes: perfilar la raíz del problema y reproducirlo con fixtures seguros antes de cambiar el código. Historial de preocupaciones del propietario: aperturas del perfil propio, perfiles repetidos, tandas fantasma, Chrome que se cierra, progreso que se regenera o se atasca, cancelación/pausa, discrepancias Pending y confusión de sesiones. No afirmar que siguen activos sin verificar el repo vigente. Para cada incidencia comprobar admisión del lote, identidad de sesión y objetivo, estado de controller, diario/WAL, transiciones, persistencia y verificación de resultado según la arquitectura vigente. No reejecutar una acción incierta tras reinicio; conservar la incertidumbre y permitir revisión no destructiva. Recheck histórico sin clic puede describir estado visible actual, nunca inventar un unfollow/cancel previo.

La cantidad de pestañas, concurrencia, controles de lote y aprobación deben respetar el diseño y límites autorizados vigentes. No convertir una preferencia histórica de rapidez en permiso general para cambiar relaciones.

## 6. Privacidad, Supabase, backup y migración

Local-first: el ZIP/JSON/HTML crudo de Instagram permanece en el dispositivo; no subir exportaciones originales. Supabase sincroniza estado privado normalizado de la app y metadatos autenticados cuando se habilita. Consultar `docs/PRIVACY.md` y las migraciones actuales; la enumeración histórica de tablas incluye `list_snapshots`, `workspace_state`, `profile_state`, `focus_batches`, `focus_batch_items`, `audit_events`, `devices`, pero no se presume exhaustiva en el schema actual.

Aplicar RLS, owner isolation y account scope. Clientes solo contienen información pública/publishable necesaria, nunca service-role key, contraseñas, SMTP, OTP secreto, firma privada ni tokens guardados en Git. Las pruebas de aislamiento local no prueban el estado de Supabase de producción. Evitar cualquier modificación de producción no autorizada; usar datos sintéticos para tests y redactar logs, nombres, cookies, tokens, sesiones y contenidos privados.

No borrar registros ni resetear localStorage/IndexedDB/WAL para corregir un bug. Actualización segura con versiones, checksums y verificación de compatibilidad y preservación de datos, incluso rollback/backup cuando corresponda. La actualización Windows comprueba canal estable; descarga/ejecución del Setup bajo las confirmaciones del producto, no instalación oculta. Las migraciones destructivas requieren autorización específica y recuperación comprobada.

## 7. Identidad visual y experiencia

Respetar la familia aprobada de InstaCleaner: logo de tarjetas superpuestas + órbita cian + destello dorado; conservar geometría y proporciones, adaptando material, color, contraste y tema. No sustituir el logo aprobado por un diseño improvisado. Traducir su identidad a jerarquías, lotes, tarjetas, estados, separadores y motion sin comprometer claridad.

About aprobado: logo de InstaCleaner y logo Michel’s Lab lado a lado, comparables y visibles; `TOOLS WITH IDENTITY.` junto a la marca padre. Debajo, información legible del desarrollador; después retrato canónico grande con lista vertical de Instagram, Facebook, LinkedIn, GitHub y Email, cada uno con icono y texto; los links y acciones legales/versionado deben ser correctos. En compacto se permite envolver la lista debajo del retrato. Mantener acceso **About** etiquetado en header fijo Desktop y botón visible en barra Android, no solo Home, footer, menú adaptativo o zona fuera de pantalla. La regla específica de este producto prevalece sobre composición genérica anterior del maestro. `Advanced tools` fue rechazado por el propietario: no reintroducir un acceso genérico duplicado; mantener herramientas reales en sus módulos.

Validar render real, no solo selectores estáticos: temas, viewport compacto, DPI, visibilidad, clic, scroll, accesibilidad, estado inicial y navegación. Preservar visual aprobado y traducciones completas/coherentes; no imponer un rediseño ajeno al objetivo.

## 8. Developer Edition y alcance de pruebas

Seguir el contrato vigente de twin Developer del maestro y del repo. Debe ser una herramienta separada de auditoría no destructiva, motor/UI compartidos, estados aislados, anotaciones persistentes por sección y exportación redactada de reportes/prompt de reparación, con login y cambio de cuenta reales cuando corresponda. No sustituirla por un badge ni publicar una edición de prueba no autorizada.

La autenticación real no equivale a permiso para escribir datos de producción. En Developer, preservar la distinción entre sesión/login legítimos y operaciones bloqueadas de producción, incluidas fronteras HTTP nativas según el contrato vigente. Probar guardas negativas, almacenamiento aislado y exportación redactada. No pedir al propietario credenciales o pruebas de artefactos internos; su prueba personal es posterior a release estable conforme al contrato.

## 9. Operación Granada para InstaCleaner

Cuando Michel diga «op granada», ejecutar una campaña extensa en esta app, no devolver solamente un plan, bitácora o check. Normalmente 3–6 entregables sustanciales relacionados o un flujo completo de alto impacto; la prioridad es funcionalidad integrada y segura, no duración ni cantidad de PR.

1. Consultar progreso, HEAD, issues, PR, claims, CI, release y handoff; comenzar informando avance global X/Y, fase y pendientes.
2. Converger primero: reparar P0, completar PR y validar dependencias. Si supera 12 PR abiertos, 8 PR de implementación o 3 líneas funcionales activas, congelar nuevos frentes no críticos conforme al maestro.
3. Elegir bloques con ownership, ramas y archivos no solapados; mantener claims y no sobreescribir otros chats. Reproducir defectos, cambiar raíz y añadir regresión negativa.
4. Ejecutar pruebas aplicables del SHA exacto. Mientras CI esté pendiente, avanzar otro paquete seguro dentro del alcance. Después de dos intentos equivalentes sin avance, cambiar estrategia, dejar evidencia y reentrada y seguir con frente elegible.
5. Integrar solo con checks y gates exigidos. No force-push, cierres históricos sin diff/sucesor, ni cambios destructivos para obtener verde. No prometer ejecución en segundo plano.
6. Cerrar con avance antes→después, hitos, implementación, CI, merge, publicación, aceptación real, bloqueos y próximos gates, todo separado. Actualizar bitácora, README si corresponde, progreso local y maestro. Si no se puede escribir centralmente, `MASTER_SYNC_BLOCKED` con SHA/causa/reentrada.

## 10. QA y releases definitivos

Revisar suites reales y workflows vigentes: CI, desktop-rendered-ui, profile-counts-ci, Android companion/About/Developer, Windows instalado, release-docs-contract, file-governance y release. Los nombres de workflow no son evidencia suficiente; verificar run/job/conclusion y SHA exacto. Probar comportamiento real, casos negativos, sesión/cuenta, WAL/recuperación, UI visible, actualización/preservación, privacidad y compatibilidad. Pruebas sintéticas o emulador no equivalen a validación física Chrome/Instagram/Galaxy/Supabase del propietario.

Solo release **FINAL estable**: no RC, beta, prerelease pública, ni entregar artefacto de CI como release. El mandato maestro del 21-oct-2026 permite publicación condicional para la app objetivo cuando se invoca Granada y se superan todos los gates obligatorios vigentes. Hay textos locales históricos que exigen orden explícita o marcan versión retenida; consultar `.michelslab/release-request.json`, `AGENTS.md`, el maestro y los holds actuales para resolver autoridad antes de publicar. No convertir una versión reservada en una autorización. No publicar si hay un hold vigente o gate obligatorio faltante. Revisión visual humana del propietario posterior a publicación oficial, no una exigencia artificial previa; render/runtime automatizado obligatorio según reglas de producto.

El Desktop standalone HTML es un artefacto principal documentado, con imágenes/identidad embebidas; el ZIP puede ser paquete opcional. Verificar la matriz actual en `release/distribution-manifest.json` y workflow de release, incluyendo instalador Windows, artefactos Android firmados, integridad SHA-256, notas, actualizador y evidencia post-publicación. Mantener artefactos de prueba separados. Verificar release publicado real, no confundir candidato, versión de código ni tag con assets accesibles. Reportar lo no firmado/validado explícitamente.

## 11. Snapshot de orientación — 8-dic-2026 (no es estado vivo)

La ruta P0 documentada marcaba 7/12 (58%). La estable reportada era [v120.83](https://github.com/michels-lab/IG-Cleaner-Pro/releases/tag/v120.83); v120.84 estaba retenida. #424 se integró con contadores manuales y 9/9 jobs; #423 (History, navegación y candidato combinado) y #425 (diagnóstico de arranque Windows con controladores locales desechables) tenían validaciones combinadas/instaladas pendientes de confirmación final en el último corte leído. Cinco hitos de aceptación física seguían pendientes, incluida la verificación de arranque #416. No asumir que esos PR siguen abiertos o que la versión no cambió: comprobar GitHub antes de iniciar.

Al definir el siguiente bloque, priorizar fallos P0 vigentes, exact-head CI, estabilidad Windows, preservación de datos, coherencia History/Focus/Pending y aislamiento multi-cuenta de acuerdo con el backlog actualizado. No iniciar ramas paralelas por una lista histórica.

## 12. Índice canónico de consulta viva

- [Repositorio](https://github.com/michels-lab/IG-Cleaner-Pro), [AGENTS](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/AGENTS.md), [README](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/README.md), [declaración](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/.michelslab/project.yml), [gobierno local](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/MICHELS_LAB_PROJECT.md).
- [Bitácora](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/PROJECT_LOG.md), [handoff](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/CURRENT_HANDOFF.md), [progreso](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/PROJECT_PROGRESS.md), [JSON](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/.michelslab/project-progress.json), [auditoría](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/INFRASTRUCTURE_AUDIT.md).
- [Automations](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/AUTOMATIONS.md), [multi-cuenta](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/MULTI_INSTAGRAM_WORKSPACES.md), [Profile Counts](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/PROFILE_COUNTS_ROBOT.md), [Developer](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/DEVELOPER_EDITION.md), [privacidad](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/PRIVACY.md), [actualización y migración](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/UPDATE_AND_STATE_MIGRATION.md).
- [Solicitud de release](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/.michelslab/release-request.json), [releases](https://github.com/michels-lab/IG-Cleaner-Pro/releases), [issues](https://github.com/michels-lab/IG-Cleaner-Pro/issues), [PR](https://github.com/michels-lab/IG-Cleaner-Pro/pulls), [Actions](https://github.com/michels-lab/IG-Cleaner-Pro/actions).
- Maestro: [AGENTS](https://github.com/michels-lab/Michel-Software-Standards/blob/main/AGENTS.md), [Granada](https://github.com/michels-lab/Michel-Software-Standards/blob/main/.michelslab/GRANADA.md), [estándares](https://github.com/michels-lab/Michel-Software-Standards/tree/main/standards), [progreso central](https://github.com/michels-lab/Michel-Software-Standards/blob/main/reports/PROJECT_PROGRESS.md), [cola](https://github.com/michels-lab/Michel-Software-Standards/blob/main/reports/ACTION_QUEUE.md).

**Mantenimiento:** conservar esta fuente como mapa durable de contexto. Actualizarla si el propietario cambia una regla, una arquitectura o el alcance; los datos volátiles se consultan en GitHub. Si falta acceso, declarar el límite sin inventar resultados. No adjuntar exportaciones privadas, tokens, cuentas reales ni volcados de base de datos a Sources.
