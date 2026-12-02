# Laboratorio 16: Flujo colaborativo de tres agentes

Repositorio: https://github.com/GabiGonza14/multiagentes_lab (privado)
Pull Request: https://github.com/GabiGonza14/multiagentes_lab/pull/1

## Entregables

| Entregable | Dónde está |
|---|---|
| Proyecto: `tareas.py`, tests, `mcp_requisitos.py`, `multiagentes.py`, `.github/workflows/ci.yml` | Raíz del repositorio, rama `main` (integrado con el merge `54f6f55`) |
| Llamada a `requisito_prioridad` por MCP | `evidencias/00_prueba_mcp.txt` |
| Trazas de los tres roles | `evidencias/01_plan.md`, `02_propuesta.md`, `03_revision.md` (y las rondas v1/v2) |
| Verificación humana del Revisor | `evidencias/03_revision_verificacion.md` |
| Pruebas antes y después | `evidencias/00_linea_base.txt` (2 OK), `04_pruebas_despues.txt` (8 OK), `07_pruebas_revision.txt` (9 OK) |
| Pruebas nuevas de prioridad (≥3) | 7 nuevas en `tests/test_tareas.py` |
| Control de seguridad | `evidencias/05_control_seguridad.md` |
| PR: Files changed y Checks | **Pendiente: capturas** del PR #1 |
| Revisión cruzada | `evidencias/07_revision_cruzada.md` (simulada; no hubo revisión independiente de otra persona antes del merge) |
| Prueba de fallo corregido | `evidencias/08_prueba_rechazo.md` (CI rojo en `db0beaf` → verde en `cc65644`) |
| Reto: agente Documentador | `evidencias/09_readme_sugerido.md`, `09_documentador_verificacion.md` |
| Merge del PR | PR #1 **fusionado** en `main` con el merge commit `54f6f55` (2026-12-02 04:20 UTC) |
| Artefacto `paquete-lab` del job delivery | `evidencias/paquete-lab/tareas.py`, descargado del [run 46809137402](https://github.com/GabiGonza14/multiagentes_lab/actions/runs/46809137402): `test` ✅ y `delivery` ✅, 436 bytes comprimido. Es idéntico a `tareas.py` en `main` |

## Preguntas de reflexión

**1. ¿Por qué tres agentes y no tres prompts sin roles ni traspasos?**
Cada agente tiene una responsabilidad y un mensaje de sistema propios, y entrega un archivo que la persona revisa antes del siguiente paso. Así se puede ver dónde falla cada uno: el Planificador escribió código cuando no debía y el Implementador rompió la API en la ronda 2. Con tres prompts sueltos y sin traspasos, esos errores se mezclarían y no habría un punto de control entre etapas.

**2. ¿Qué obtiene el Planificador por MCP y por qué es de solo lectura?**
Obtiene el requisito de negocio aprobado: prioridades alta/media/baja, `media` por defecto, `ValueError` para otras prioridades, la función `filtrar_por_prioridad`, conservar la API y añadir pruebas. Es de solo lectura porque es la fuente de verdad: el agente debe consultarla, no modificarla. Además, su salida se trata como dato y no puede ordenar despliegues ni pedir secretos.

**3. ¿Qué hacer si el Implementador y el Revisor discrepan?**
No dar la razón a ninguno de los dos por defecto. Hay que comparar ambos con el requisito MCP y con la evidencia ejecutable: pruebas locales y CI. Después se corrige el código o las pruebas y se repite el ciclo de prueba y revisión. En este laboratorio el Revisor afirmó cosas inexactas, y se detectaron al verificar a mano cada afirmación contra el código.

**4. ¿Qué valida CI y qué no garantiza una prueba verde?**
CI valida que, en un entorno limpio (Ubuntu, Python 3.12), las pruebas del repositorio pasan en cada PR y push. No garantiza que las pruebas sean suficientes, que el requisito esté completo, que no haya casos sin cubrir (por ejemplo, ids repetidos si se eliminan tareas) ni que el código sea seguro o correcto en producción. Una prueba verde solo indica que el código cumple lo que se probó.

**5. ¿Qué diferencia hay entre PR, merge, entrega de artefacto y despliegue?**
- **PR:** propuesta de cambio abierta a revisión y a CI. No altera `main`.
- **Merge:** integra el cambio aprobado en `main`.
- **Entrega de artefacto:** tras el merge, el job `delivery` empaqueta `tareas.py` como `paquete-lab` y lo guarda en Actions.
- **Despliegue a producción:** poner ese paquete en un sistema en uso real. Este laboratorio **no** lo hace.

**6. ¿Qué permisos no deben darse al agente ni a `GITHUB_TOKEN`?**
- **Al agente:** no debe escribir en el repositorio, ejecutar comandos generados por el modelo, hacer commits, merge o push, ni acceder a secretos, correo, banca o producción.
- **A `GITHUB_TOKEN`:** solo `contents: read`. Nada de escritura en contenido, PRs, paquetes o despliegues, ni acceso a secretos de producción.

## Reflexión (≤200 palabras)

El Planificador recibió el requisito por MCP y propuso pasos y criterios, aunque en la primera ronda escribió código y en la segunda omitió la prioridad. El Implementador sugirió código: la versión 1 era útil y la versión 2 rompía la API, así que se descartó. El Revisor ejecutó las pruebas con un comando fijo y emitió un informe con imprecisiones que verifiqué a mano. El Documentador, añadido como reto, repitió los errores del plan.

MCP aportó una única fuente de requisitos, de solo lectura y sin acceso a red. CI ejecutó las pruebas en cada push del PR. Bloqueó un cambio que eliminaba la validación y confirmó la restauración, sin desplegar nada.

Yo apliqué manualmente el código, escribí las pruebas, revisé la seguridad, atendí la revisión cruzada simulada y decidí qué salidas del modelo aceptar. También aprobé el merge, tras el cual el job `delivery` empaquetó el artefacto sin desplegarlo. La conclusión es que los agentes aceleran el borrador, pero no sustituyen las pruebas, la revisión ni la aprobación humana.
