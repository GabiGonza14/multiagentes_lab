## Objetivo
Añadir prioridad (alta, media, baja) al gestor de tareas y una función para filtrar por prioridad. El trabajo siguió un flujo de tres agentes (Planificador → Implementador → Revisor) y los cambios se aplicaron a mano después de revisarlos.

## Requisito extraído por MCP
Lo devolvió la herramienta de solo lectura `requisito_prioridad` (servidor `RequisitosLab`):

> Agregar prioridad alta, media o baja; por defecto media. Rechazar otra prioridad con ValueError. Crear filtrar_por_prioridad(tareas, prioridad). Conservar agregar(tareas, titulo) y pendientes(tareas). Agregar pruebas válidas, inválidas y de regresión.

## Cambios
- `tareas.py`: `agregar(tareas, titulo, prioridad="media")` valida la prioridad. Se añaden `filtrar_por_prioridad(tareas, prioridad)` y la constante `PRIORIDADES`. `pendientes` no cambia.
- `tests/test_tareas.py`: se mantienen las 2 pruebas base y se añaden 7 (válidas, inválidas y de regresión; una de ellas por la revisión cruzada).
- `mcp_requisitos.py`: servidor MCP con una herramienta de solo lectura.
- `multiagentes.py`: orquestador con los roles Planificador, Implementador y Revisor (Ollama `qwen2.5-coder:3b`).
- `.github/workflows/ci.yml`: el job `test` corre en el PR y en push a main; el job `delivery` empaqueta un artefacto tras el merge.
- `.gitignore`.

## Evidencias
| Archivo | Contenido |
|---|---|
| [00_prueba_mcp.txt](https://github.com/GabiGonza14/multiagentes_lab/blob/feat/prioridad/evidencias/00_prueba_mcp.txt) | Llamada a `requisito_prioridad` por MCP |
| [00_linea_base.txt](https://github.com/GabiGonza14/multiagentes_lab/blob/feat/prioridad/evidencias/00_linea_base.txt) | Pruebas antes del cambio (2 OK) |
| [01_plan_v1.md](https://github.com/GabiGonza14/multiagentes_lab/blob/feat/prioridad/evidencias/01_plan_v1.md) / [02_propuesta_v1.md](https://github.com/GabiGonza14/multiagentes_lab/blob/feat/prioridad/evidencias/02_propuesta_v1.md) | Ronda 1. El Planificador escribió código y las "pruebas" eran prints |
| [01_plan.md](https://github.com/GabiGonza14/multiagentes_lab/blob/feat/prioridad/evidencias/01_plan.md) / [02_propuesta.md](https://github.com/GabiGonza14/multiagentes_lab/blob/feat/prioridad/evidencias/02_propuesta.md) | Ronda 2, con un prompt más estricto. El Planificador omitió la prioridad y el Implementador rompió la API (descartada) |
| [03_revision.md](https://github.com/GabiGonza14/multiagentes_lab/blob/feat/prioridad/evidencias/03_revision.md) | Informe del agente Revisor |
| [03_revision_verificacion.md](https://github.com/GabiGonza14/multiagentes_lab/blob/feat/prioridad/evidencias/03_revision_verificacion.md) | Verificación humana del informe del Revisor |
| [04_pruebas_despues.txt](https://github.com/GabiGonza14/multiagentes_lab/blob/feat/prioridad/evidencias/04_pruebas_despues.txt) | Pruebas después del cambio (8 OK) |
| [05_control_seguridad.md](https://github.com/GabiGonza14/multiagentes_lab/blob/feat/prioridad/evidencias/05_control_seguridad.md) | Control mínimo de seguridad |
| [07_revision_cruzada.md](https://github.com/GabiGonza14/multiagentes_lab/blob/feat/prioridad/evidencias/07_revision_cruzada.md) | Revisión cruzada simulada, corrección y resultados |

## Pruebas ejecutadas
```
python -m unittest discover -s tests -v
Ran 9 tests ... OK
```
Pruebas nuevas: `test_filtrar_no_modifica_original` (por la revisión cruzada), `test_prioridad_por_defecto`, `test_prioridades_validas`, `test_prioridad_invalida`, `test_filtrar_por_prioridad`, `test_filtrar_prioridad_invalida`, `test_regresion_api_antigua`.

## Riesgos
- Las salidas del LLM no son fiables: dos rondas tuvieron errores. Ningún texto del modelo se aplicó sin revisarlo y probarlo.
- `id = len(tareas) + 1` puede repetir ids si se eliminan tareas. Es comportamiento heredado y queda fuera del alcance.
- El orquestador necesita Ollama en local. CI no lo usa: solo valida el código determinista.
- `delivery` genera un artefacto pero no despliega a producción.

## Checklist
- [x] El requisito se obtuvo por MCP (herramienta de solo lectura)
- [x] Hay trazas de los tres roles en `evidencias/`
- [x] El cambio se aplicó a mano y se limita a `tareas.py` y sus pruebas
- [x] Las 2 pruebas base se conservan y hay ≥3 pruebas nuevas de prioridad
- [x] Las pruebas pasan en local (9/9)
- [x] No hay claves, tokens ni datos personales
- [x] El check de CI `test` está en verde en este PR (run 46796438434 sobre a478916: 9 pruebas OK)
- [x] Observación de la revisión cruzada **simulada** atendida (ver `evidencias/07_revision_cruzada.md`)
- [ ] Hay revisión cruzada independiente de otra persona
