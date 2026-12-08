# InstaCleaner — Operación Granada: ejecución y convergencia

**Source 03/07 · v2.0 · 8 de diciembre de 2026.**  
**Repositorio dueño:** [michels-lab/IG-Cleaner-Pro](https://github.com/michels-lab/IG-Cleaner-Pro).  
**Corte de referencia:** `f00c1365917d03c602fb2480501198233a6d414e`.  
**Uso:** contexto durable para ChatGPT/Work, no reemplaza instrucciones vigentes, evidencias vivas ni autorización del propietario. Los enlaces fijados sirven para trazabilidad; leer `main` y el HEAD efectivo antes de actuar.

### Operación Granada para InstaCleaner
Cuando Michel diga «op granada», ejecutar una campaña extensa en esta app, no devolver solamente un plan, bitácora o check. Normalmente 3–6 entregables sustanciales relacionados o un flujo completo de alto impacto; la prioridad es funcionalidad integrada y segura, no duración ni cantidad de PR.

1. Consultar progreso, HEAD, issues, PR, claims, CI, release y handoff; comenzar informando avance global X/Y, fase y pendientes.
2. Converger primero: reparar P0, completar PR y validar dependencias. Si supera 12 PR abiertos, 8 PR de implementación o 3 líneas funcionales activas, congelar nuevos frentes no críticos conforme al maestro.
3. Elegir bloques con ownership, ramas y archivos no solapados; mantener claims y no sobreescribir otros chats. Reproducir defectos, cambiar raíz y añadir regresión negativa.
4. Ejecutar pruebas aplicables del SHA exacto. Mientras CI esté pendiente, avanzar otro paquete seguro dentro del alcance. Después de dos intentos equivalentes sin avance, cambiar estrategia, dejar evidencia y reentrada y seguir con frente elegible.
5. Integrar solo con checks y gates exigidos. No force-push, cierres históricos sin diff/sucesor, ni cambios destructivos para obtener verde. No prometer ejecución en segundo plano.
6. Cerrar con avance antes→después, hitos, implementación, CI, merge, publicación, aceptación real, bloqueos y próximos gates, todo separado. Actualizar bitácora, README si corresponde, progreso local y maestro. Si no se puede escribir centralmente, `MASTER_SYNC_BLOCKED` con SHA/causa/reentrada.

## Inicio reproducible y selección del trabajo

1. Abrir AGENTS local y maestro, Granada, handoff, bitácora, progreso, issues, PR/drafts/bases, claims, CI y release oficial. Informar porcentaje de ruta P0 con denominador, fase y pendientes actuales. Si el progreso es de otra ruta, nombrar la ruta; no cambiar denominador.
2. Clasificar frentes: P0 de privacidad/arranque/estado; integración de PR existentes; coherencia de listas/Focus/History; paridad Android; distribución y aceptación. Son categorías de trabajo, no una orden fija independiente del backlog.
3. Si un PR ya contiene trabajo, primero revisar su SHA exacto y diff. No abrir otro que haga lo mismo. Si requiere reconciliar main, identificar cambios concurrentes y conservarlos; volver a validar cabeza nueva. No declarar que el CI antiguo acredita la combinación.
4. Delimitar paquetes con dueño, archivos, dependencias y gate. Seleccionar normalmente 3–6 entregables sustanciales relacionados o un flujo integral; en freeze puede consistir íntegramente en integración y QA. La amplitud no se mide por commits. No introducir refactor, nuevo servicio o rediseño fuera del alcance.

## Matriz de reentrada

| Hallazgo | Acción segura |
|---|---|
| CI combinado pendiente | Avanzar paquete disjunto y volver a consultar exact-head |
| Regresión de cuenta A→B→A | Reproducir con fixtures, aislar cache y persistencia por cuenta, prueba de carrera |
| Reporte de acción incierta | No reejecutar; preservar evidencia y revisar no destructivamente |
| Error de import parcial | No reemplazar una lista completa por datos parciales; conservar anteriores |
| Gate físico pendiente | Registrar pendiente, nunca imputarlo a emulador; trabajar en otro frente |
| Hold release | No publicar, conservar candidato interno y seguir con desarrollo permitido |
| Claim ajeno / archivos solapados | No editar; coordinar o cambiar de bloque |
| Dos intentos iguales sin avance | Cambiar estrategia o aparcar con causa/reentrada concreta |

## Cierre y transferencia de progreso

Registrar diferencias antes/después de issues y PR, commits exactos, tests, resultados, merge, release y aceptación por separado. Actualizar `PROJECT_LOG.md`, `docs/PROJECT_PROGRESS.md`, `.michelslab/project-progress.json`, README cuando corresponda, y el maestro `reports/project-progress.json` + `reports/PROJECT_PROGRESS.md`. Verificar commit central en main, no prometer que se sincronizará. Si falta permiso, `MASTER_SYNC_BLOCKED` con causa/SHA/reentrada.

Al cerrar, indicar qué hitos (no tareas pequeñas) cambiaron; si no se verificó un hito nuevo el porcentaje se mantiene. Un resultado de CI puede ser valioso sin subir porcentaje. No pedir al propietario que repita op granada después de cada corrección menor, ni simular un agente en segundo plano. Si se agotaron límites de sesión o trabajo elegible, decirlo y dejar reentrada verificable.

## Referencias de verificación

- [`AGENTS.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/AGENTS.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/AGENTS.md)
- [`.michelslab/GRANADA.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/.michelslab/GRANADA.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/.michelslab/GRANADA.md)
- [`docs/PROJECT_PROGRESS.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/docs/PROJECT_PROGRESS.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/PROJECT_PROGRESS.md)
- [`docs/CURRENT_HANDOFF.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/docs/CURRENT_HANDOFF.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/CURRENT_HANDOFF.md)
- [`PROJECT_LOG.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/PROJECT_LOG.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/PROJECT_LOG.md)

**Autoridad transversal:**

- [`.michelslab/GRANADA.md`](https://github.com/michels-lab/Michel-Software-Standards/blob/93c6c86f20b4e86e9b0b608083afce095641c5b0/.michelslab/GRANADA.md) · [versión vigente](https://github.com/michels-lab/Michel-Software-Standards/blob/main/.michelslab/GRANADA.md)
- [`standards/GRANADA_CONTINUOUS_BLOCK_PROTOCOL.md`](https://github.com/michels-lab/Michel-Software-Standards/blob/93c6c86f20b4e86e9b0b608083afce095641c5b0/standards/GRANADA_CONTINUOUS_BLOCK_PROTOCOL.md) · [versión vigente](https://github.com/michels-lab/Michel-Software-Standards/blob/main/standards/GRANADA_CONTINUOUS_BLOCK_PROTOCOL.md)
- [`standards/OPERACION_GRANADA_STANDARD.md`](https://github.com/michels-lab/Michel-Software-Standards/blob/93c6c86f20b4e86e9b0b608083afce095641c5b0/standards/OPERACION_GRANADA_STANDARD.md) · [versión vigente](https://github.com/michels-lab/Michel-Software-Standards/blob/main/standards/OPERACION_GRANADA_STANDARD.md)
- [`standards/PROJECT_PROGRESS_STANDARD.md`](https://github.com/michels-lab/Michel-Software-Standards/blob/93c6c86f20b4e86e9b0b608083afce095641c5b0/standards/PROJECT_PROGRESS_STANDARD.md) · [versión vigente](https://github.com/michels-lab/Michel-Software-Standards/blob/main/standards/PROJECT_PROGRESS_STANDARD.md)
