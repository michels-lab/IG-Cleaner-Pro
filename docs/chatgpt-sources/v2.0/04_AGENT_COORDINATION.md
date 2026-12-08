# InstaCleaner — Coordinación entre chats y agentes

**Source 04/07 · v2.0 · 8 de diciembre de 2026.**  
**Repositorio dueño:** [michels-lab/IG-Cleaner-Pro](https://github.com/michels-lab/IG-Cleaner-Pro).  
**Corte de referencia:** `f00c1365917d03c602fb2480501198233a6d414e`.  
**Uso:** contexto durable para ChatGPT/Work, no reemplaza instrucciones vigentes, evidencias vivas ni autorización del propietario. Los enlaces fijados sirven para trazabilidad; leer `main` y el HEAD efectivo antes de actuar.

## Roles y responsabilidad

InstaCleaner tiene gobernanza local y recibe normas del Main Repo. Los roles app-maintainer, qa-regression y release-manager se coordinan con governance-orchestrator, qa-auditor y release-governor. Consultar perfiles existentes en `.github/agents/` y perspectivas en `.michelslab/agents/`. No suponer ejecución de un agente porque su definición exista. Work/Chat/Orca son contextos de ejecución; GitHub conserva handoff y evidencia.

| Responsabilidad | Dueño | Límite |
|---|---|---|
| Implementación de producto | app-maintainer | archivos reservados, tests y regresiones |
| QA | qa-regression | pruebas exactas, no afirmar físico sin evidencia |
| Publicación | release-manager | gates actuales, autorización y assets finales |
| Coordinación transversal | Main Repo | claims, prioridades, reglas compartidas, progreso |
| Consejo de perspectivas | agentes definidos / criterio explícito | crítica de diseño y riesgo, no prueba de worker lanzado |

## Disciplina para múltiples chats

- Al iniciar: recuperar `docs/CURRENT_HANDOFF.md`, PR, ramas, claims y progreso local/central. El último mensaje de chat no es prueba actual. Si otra sesión trabaja sobre el mismo conjunto de archivos, no sobreescribir; buscar paquete disjunto.
- Un claim activo ajeno es bloqueo duro. Un claim stale requiere comprobar proceso/branch/diff antes de recuperar. Usar el protocolo central, no crear un segundo registro local de claims.
- El coordinador serializa cambios compartidos. Si un trabajo cruza HTML fuente, espejo Android, host Windows y release manifest, tratar dependencias como una familia; no lanzar cambios incompatibles por separado. Si dos tareas tocan una fuente monolítica, aunque sean funciones distintas, exigir coordinación explícita.
- Mientras se esperan checks, seleccionar tarea segura no solapada; registrar reentrada y resultados reales. No repetir pruebas idénticas para llenar tiempo. Si herramientas solo permiten GitHub remoto, no fingir ejecución local o control de Chrome físico.
- Sincronizar solo el bloque gestionado de instrucciones compartidas cuando haya drift; preservar reglas específicas. No importar código de otras apps.

### Plantilla de handoff (campos, sin resultados ficticios)

```text
repo: michels-lab/IG-Cleaner-Pro
task_id / issue / PR:
owner / claim / heartbeat:
base SHA / head SHA / branch:
archivos y alcance reservado:
funcionalidad y cambios reales:
pruebas ejecutadas, resultado, run/job y SHA:
estado: implementado | probado | integrado | publicado | pendiente
bloqueo / gate restante:
reentrada exacta y siguiente trabajo independiente:
progreso X/Y y sync maestro:
```

No introducir estos estados como valores nuevos del schema; son campos informativos que se adaptan a contratos existentes. No incluir cookies, tokens, usernames reales, exportaciones ni logs privados. Si se comparte un diagnóstico, redactarlo primero. No declarar que el agente está trabajando cuando no hay proceso observado.

## Developer Edition como herramienta de diagnóstico


### Developer Edition y alcance de pruebas
Seguir el contrato vigente de twin Developer del maestro y del repo. Debe ser una herramienta separada de auditoría no destructiva, motor/UI compartidos, estados aislados, anotaciones persistentes por sección y exportación redactada de reportes/prompt de reparación, con login y cambio de cuenta reales cuando corresponda. No sustituirla por un badge ni publicar una edición de prueba no autorizada.

La autenticación real no equivale a permiso para escribir datos de producción. En Developer, preservar la distinción entre sesión/login legítimos y operaciones bloqueadas de producción, incluidas fronteras HTTP nativas según el contrato vigente. Probar guardas negativas, almacenamiento aislado y exportación redactada. No pedir al propietario credenciales o pruebas de artefactos internos; su prueba personal es posterior a release estable conforme al contrato.

El twin debe ser separado y reutilizar motor/UI; verificar definición de paquetes y políticas de release actuales antes de construir/publicar. La historia documenta package `com.michelslab.igcleaner.developer` y un Setup separado; no asumir que los artefactos Developer están en la release vigente. La política de escritura de producción y la sesión de autenticación son distintas. Auditar con casos sintéticos y guardas de frontera, sin ejecutar acciones sobre Instagram real. No pedir al propietario que pruebe un artefacto interno como si fuera release oficial.

## Referencias de verificación

- [`AGENTS.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/AGENTS.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/AGENTS.md)
- [`docs/CURRENT_HANDOFF.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/docs/CURRENT_HANDOFF.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/CURRENT_HANDOFF.md)
- [`docs/DEVELOPER_EDITION.md`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/docs/DEVELOPER_EDITION.md) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/docs/DEVELOPER_EDITION.md)
- [`.michelslab/project.yml`](https://github.com/michels-lab/IG-Cleaner-Pro/blob/f00c1365917d03c602fb2480501198233a6d414e/.michelslab/project.yml) · [versión vigente](https://github.com/michels-lab/IG-Cleaner-Pro/blob/main/.michelslab/project.yml)

**Autoridad transversal:**

- [`docs/AGENT_OPERATING_PROTOCOL.md`](https://github.com/michels-lab/Michel-Software-Standards/blob/93c6c86f20b4e86e9b0b608083afce095641c5b0/docs/AGENT_OPERATING_PROTOCOL.md) · [versión vigente](https://github.com/michels-lab/Michel-Software-Standards/blob/main/docs/AGENT_OPERATING_PROTOCOL.md)
- [`docs/ORCA.md`](https://github.com/michels-lab/Michel-Software-Standards/blob/93c6c86f20b4e86e9b0b608083afce095641c5b0/docs/ORCA.md) · [versión vigente](https://github.com/michels-lab/Michel-Software-Standards/blob/main/docs/ORCA.md)
- [`.michelslab/task-claims.json`](https://github.com/michels-lab/Michel-Software-Standards/blob/93c6c86f20b4e86e9b0b608083afce095641c5b0/.michelslab/task-claims.json) · [versión vigente](https://github.com/michels-lab/Michel-Software-Standards/blob/main/.michelslab/task-claims.json)
- [`standards/DEVELOPER_TWIN_AUDIT_STANDARD.md`](https://github.com/michels-lab/Michel-Software-Standards/blob/93c6c86f20b4e86e9b0b608083afce095641c5b0/standards/DEVELOPER_TWIN_AUDIT_STANDARD.md) · [versión vigente](https://github.com/michels-lab/Michel-Software-Standards/blob/main/standards/DEVELOPER_TWIN_AUDIT_STANDARD.md)
