# Reto de integración: agente Documentador (paso 32)

## Implementación
- Nuevo modo `documentar` en `multiagentes.py` (función `documentar()`).
- **Entradas:** `evidencias/01_plan.md` y el código aprobado (`tareas.py`).
- **Salida:** `evidencias/09_readme_sugerido.md`. **No** crea ni modifica `README.md`: la persona decide si lo usa.
- La instrucción pide describir solo lo que hace el código cuando el plan y el código discrepan, sin inventar funciones, comandos ni dependencias.

## Verificación humana de la sugerencia
| Aspecto | Resultado |
|---|---|
| Se escribió README automáticamente | No (comprobado: no existe `README.md`) |
| Menciona el parámetro `prioridad` con valor por defecto `media` | Sí |
| Firma de `agregar` | ❌ El título dice `agregar(tareas, titulo)` sin `prioridad` |
| Prioridad inválida lanza `ValueError` | ❌ No lo menciona; solo habla del título vacío |
| `filtrar_por_prioridad` | ⚠️ Solo aparece en "pasos" y no tiene sección de API. Su caso 7 (una tarea sin prioridad se devuelve al filtrar por `media`) coincide con el código, que usa `media` por defecto, pero el README no lo explica ni dice que una prioridad inválida lanza `ValueError` |
| Estructura de README (instalación, uso, pruebas) | ❌ No la tiene: copia el plan casi literalmente, incluidas las erratas ("Raisa", "Riesga") |

## Conclusión
El Documentador siguió el plan v2, que era defectuoso, en lugar del código, a pesar de la instrucción. Se confirma que la sugerencia **no debe aplicarse sin revisión**. La sugerencia no se publicó como README. Si se quisiera un README, habría que redactarlo a partir del código y de las pruebas.

Extensión opcional (entorno staging con aprobación humana): no realizada.
