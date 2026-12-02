# Verificación humana de 03_revision.md

| Afirmación del Revisor | ¿Correcta? | Evidencia |
|---|---|---|
| Prioridad alta/media/baja, por defecto media | Sí | `agregar(..., prioridad="media")`; `test_prioridad_por_defecto`, `test_prioridades_validas` |
| Otra prioridad lanza ValueError | Sí | `_validar_prioridad`; `test_prioridad_invalida`, `test_filtrar_prioridad_invalida` |
| `agregar` y `pendientes` se conservan | Sí | `test_agregar`, `test_regresion_api_antigua` (llamada con 2 argumentos) |
| `filtrar_por_prioridad` "mantiene el comportamiento original" | **No** | La función es nueva; no existía comportamiento original |
| `_validar_prioridad` es un "método" | **Impreciso** | Es una función de módulo, no un método de clase |
| Pruebas válidas, inválidas y de regresión | Sí | 8 pruebas: 2 base + 6 nuevas |
| Todos los tests pasan | Sí | Exit code 0; `04_pruebas_despues.txt`: `Ran 8 tests ... OK` |

## Faltantes del Revisor
- La instrucción pedía evaluar **seguridad**; el informe no la menciona.
  Revisión manual: no hay claves, tokens, datos personales, E/S de red ni ejecución dinámica en `tareas.py`.
- No señaló ningún faltante ni riesgo (p. ej. que `id = len(tareas) + 1` puede repetirse si se eliminan tareas; fuera del alcance del requisito).

## Conclusión
El código cumple el requisito MCP según las pruebas ejecutadas, no por la afirmación del agente.
Los errores del informe son de redacción y no requieren cambiar el código.
