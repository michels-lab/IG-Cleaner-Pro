# InstaCleaner — Requisitos del propietario y UX aprobada

**Source 02/07 · v2.1 · 8 de diciembre de 2026.**  
**Repositorio dueño:** [michels-lab/IG-Cleaner-Pro](https://github.com/michels-lab/IG-Cleaner-Pro).  
**Corte de referencia:** `f00c1365917d03c602fb2480501198233a6d414e`.  
**Uso:** contexto durable para ChatGPT/Work, no reemplaza instrucciones vigentes, evidencias vivas ni autorización del propietario. Los enlaces fijados sirven para trazabilidad; leer `main` y el HEAD efectivo antes de actuar.

### Contrato funcional: relaciones y revisión
- Distinguir listas Following, Followers y solicitudes pendientes; conservar procedencia, instante observado, dirección de relación, evidencia y desconocidos. Una exportación parcial o antigua no demuestra por sí sola que un usuario dejó de seguir o canceló una solicitud.
- Importar ZIP/JSON/HTML localmente; preservar filtros, protegidos, snooze, sospechosos, revisión, exportación e historial. No eliminar un flujo existente para simplificar otro.
- Distinguir **abierto**, **revisado**, **decisión tomada**, **acción intentada**, **acción verificada** y **relación observada**. Abrir un perfil no equivale a revisarlo ni completar una acción. Una observación posterior sin clic no acredita una acción pasada.
- Focus: tamaños y batches configurables (20/30/40 como preferencias históricas del propietario), miembros congelados, pausa/reanudación/cancelación, progreso honesto, protección, persistencia y recuperación. Evitar reabrir usuarios ya revisados dentro de la misma tanda. Solo contar la revisión al producirse la confirmación correspondiente.
- Double Check 30: rotar usernames sin repetición dentro del epoch sincronizado (`workspace_state`, `state_key=focus_double_check_cycle`), separado del historial autoritativo `primary`. Mantener fechas exactas/relativas, fuente verificada/desconocida, dirección y último batch por módulo/dispositivo/estado en Android y Desktop.
- History/Followers: sesiones, actividad manual, contadores, eventos con fecha/hora/dispositivo, deduplicación y filtros por periodo. Cero, desconocido y sin evidencia no son equivalentes. Manejar fechas futuras, nombres con variantes de mayúsculas, paginación y cambios de cuenta A→B→A sin contaminación. Mantener navegación visible y coherente.
- Pending: no clasificar como pendiente un perfil que ya no lo es sin evidencia nueva; mantener contraste de exportación, snapshots y observación visible. No tratar un contador divergente móvil/Web como verdad sin comprobar la fuente.

Los detalles históricos anteriores orientan diagnóstico; comprobar el comportamiento implementado y las decisiones vigentes antes de cambiarlo.

### Identidad visual y experiencia
Respetar la familia aprobada de InstaCleaner: logo de tarjetas superpuestas + órbita cian + destello dorado; conservar geometría y proporciones, adaptando material, color, contraste y tema. No sustituir el logo aprobado por un diseño improvisado. Traducir su identidad a jerarquías, lotes, tarjetas, estados, separadores y motion sin comprometer claridad.

About aprobado: logo de InstaCleaner y logo Michel’s Lab lado a lado, comparables y visibles; `TOOLS WITH IDENTITY.` junto a la marca padre. Debajo, información legible del desarrollador; después retrato canónico grande con lista vertical de Instagram, Facebook, LinkedIn, GitHub y Email, cada uno con icono y texto; los links y acciones legales/versionado deben ser correctos. En compacto se permite envolver la lista debajo del retrato. Mantener acceso **About** etiquetado en header fijo Desktop y botón visible en barra Android, no solo Home, footer, menú adaptativo o zona fuera de pantalla. La regla específica de este producto prevalece sobre composición genérica anterior del maestro. `Advanced tools` fue rechazado por el propietario: no reintroducir un acceso genérico duplicado; mantener herramientas reales en sus módulos.

Validar render real, no solo selectores estáticos: temas, viewport compacto, DPI, visibilidad, clic, scroll, accesibilidad, estado inicial y navegación. Preservar visual aprobado y traducciones completas/coherentes; no imponer un rediseño ajeno al objetivo.

## Preferencias, decisiones y criterios de aceptación

Los siguientes requisitos son contexto durable, no evidencia de que una función ya esté implementada. Las preferencias históricas se confirman contra la app vigente.

| Área | Comportamiento deseado | Negativo que debe cubrir QA |
|---|---|---|
| Focus | tamaños 20/30/40 y lote editable; miembros persistidos; confirmar Reviewed | no decrementar contador por intento fallido, no reabrir revisados |
| Double Check / Recheck | revisión separada, selección y ciclo coherente entre dispositivos | no sobrescribir revisión primary ni repetir dentro del epoch |
| Pending | distinguir solicitud vigente, desconocida y evidencia parcial | no abrir como pendiente un perfil que ya no lo es sin nueva evidencia |
| History / Followers | sesiones, día/semana/hora, filtros, eventos y contadores honestos | no confundir total histórico con Following vigente; no duplicar eventos |
| Protección y filtros | listas protegidas, snooze y sospechosos preservados | no perder protección tras import/restore/cambio de cuenta |
| Automations | herramientas y resultados individuales en Automations; Insights agregado | no mezclar módulos ni ocultar acciones por navegación confusa |
| Dos cuentas | elección explícita del workspace; ventanas/sesiones separadas cuando procede | no abrir perfil propio, no mezclar cookies/estado/contadores |
| Estado de sesión | pausa/reanudación/cancelación, estado y logs legibles | no reportar completo con confirmación ausente, no repetir acción incierta |
| Inicio y actualización | Setup Windows funcional y actualización con datos preservados | no cerrar app o perder historial por actualización; no usar preview como estable |
| Paridad | funciones necesarias y traducción consistente Desktop/Android | no eliminar capacidades por trasladar UX de escritorio a móvil |

### Alcance de la automatización

La preferencia histórica por organizar sesiones y tandas no es autorización general para aumentar volumen de acciones, evadir controles o cambiar relaciones. La revisión manual, diagnóstico, observación de estado y acción real son operaciones diferentes. Implementar defensas, confirmaciones y mecanismos de parada bajo los contratos vigentes; no optimizar automatización de acciones no autorizadas. Las pruebas usan fixtures o controladores desechables. Proteger identidad y datos del propietario.

### Identidad visual: puntos de no regresión

Logo aprobado de tarjetas superpuestas + órbita cian + brillo dorado; adaptar color/material/tema sin perder geometría. El About es una composición única, no tres tarjetas: dos logos equivalentes, lema, información del desarrollador, foto grande y cinco redes visibles con icono/texto. El header de escritorio y barra Android ofrecen acceso etiquetado persistente, incluso compacto. `Advanced tools` fue rechazado: no volver a introducirlo. Evitar cascadas CSS correctivas o un rediseño global por corregir un módulo. Comprobar contraste, idioma, scroll, DPI, enlaces y captura de runtime real.

## Referencias de verificación

- [`AGENTS.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/AGENTS.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/AGENTS.md)
- [`docs/AUTOMATIONS.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/docs/AUTOMATIONS.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/AUTOMATIONS.md)
- [`docs/MULTI_INSTAGRAM_WORKSPACES.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/docs/MULTI_INSTAGRAM_WORKSPACES.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/MULTI_INSTAGRAM_WORKSPACES.md)
- [`docs/PROJECT_PROGRESS.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/docs/PROJECT_PROGRESS.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/PROJECT_PROGRESS.md)

**Autoridad transversal:**

- [`standards/BRAND_NATIVE_INTERFACE_STANDARD.md`](https://github.com/michels-lab/Michel-Software-Standards/blob/93c6c86f20b4e86e9b0b608083afce095641c5b0/standards/BRAND_NATIVE_INTERFACE_STANDARD.md) · [versión vigente](https://github.com/michels-lab/Michel-Software-Standards/blob/main/standards/BRAND_NATIVE_INTERFACE_STANDARD.md)
- [`standards/BRAND_VISUAL_VALIDATION_STANDARD.md`](https://github.com/michels-lab/Michel-Software-Standards/blob/93c6c86f20b4e86e9b0b608083afce095641c5b0/standards/BRAND_VISUAL_VALIDATION_STANDARD.md) · [versión vigente](https://github.com/michels-lab/Michel-Software-Standards/blob/main/standards/BRAND_VISUAL_VALIDATION_STANDARD.md)
