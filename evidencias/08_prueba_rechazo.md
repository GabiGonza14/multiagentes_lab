# Prueba de rechazo (paso 31)

**Cambio temporal:** en `agregar` se comentó `_validar_prioridad(prioridad)`, es decir, se eliminó la validación de prioridad.

| Momento | Commit | Local | GitHub Actions (`test`) | Estado del PR |
|---|---|---|---|---|
| Antes | `375bd8a` | 9/9 OK | ✅ pass | CLEAN |
| Validación eliminada | `db0beaf` | ❌ `FAILED (failures=1)` ([08_rechazo_local_fallo.txt](08_rechazo_local_fallo.txt)) | ❌ fail, [run 46808064669](https://github.com/GabiGonza14/multiagentes_lab/actions/runs/46808064669) | UNSTABLE |
| Restaurado (`git revert`) | `cc65644` | ✅ 9/9 OK ([08_rechazo_local_restaurado.txt](08_rechazo_local_restaurado.txt)) | ✅ pass, [run 46808144626](https://github.com/GabiGonza14/multiagentes_lab/actions/runs/46808144626) | CLEAN |

Fallo observado, igual en local y en CI:
```
test_prioridad_invalida ... FAIL
AssertionError: ValueError not raised
Ran 9 tests ... FAILED (failures=1)
```

## Por qué CI bloqueó la aceptación
El requisito MCP dice "Rechazar otra prioridad con ValueError", y la prueba `test_prioridad_invalida` codifica ese requisito. Al quitar la validación, `agregar(tareas, "Leer", "urgente")` ya no lanza la excepción y la prueba falla. GitHub Actions ejecuta las mismas pruebas en cada push al PR. Con el job `test` en rojo, el PR quedó marcado como no apto (UNSTABLE) y el job `delivery` no se ejecutó. Si un cambio rompe un requisito, CI no lo deja pasar como "verde", aunque el código compile y parezca correcto.

Se usó `git revert` en lugar de borrar el commit para que el historial del PR conserve la prueba completa del ciclo rojo → verde.
