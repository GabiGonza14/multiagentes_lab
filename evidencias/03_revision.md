El código y los tests proporcionados cumplen con el requisito solicitado. Aquí se describen los elementos que se han validado:

1. **Requisito: Agregar prioridad alta, media o baja; por defecto media. Rechazar otra prioridad con ValueError.**

   - El método `_validar_prioridad` se encarga de validar que la prioridad sea válida. Si la prioridad no es uno de los valores permitidos (`"alta"`, `"media"`, `"baja"`), se levanta una excepción `ValueError`.

2. **Requisito: Crear filtrar_por_prioridad(tareas, prioridad). Conservar agregar(tareas, titulo) y pendientes(tareas).**

   - La función `agregar` sigue el patrón de agregar tareas con una prioridad por defecto y valida la prioridad.
   - La función `pendientes` mantiene el comportamiento original, devolviendo una lista de tareas.
   - La función `filtrar_por_prioridad` mantiene el comportamiento original, filtrando las tareas según la prioridad especificada.

3. **Requisito: Agregar pruebas válidas, inválidas y de regresión.**

   - Se han creado pruebas que verifican el funcionamiento de `agregar`, `pendientes`, y `filtrar_por_prioridad`.
   - Se han incluido pruebas para validar la prioridad por defecto, validación de prioridades, prioridades inválidas, y regresión de la API antigua.

El resultado de la ejecución de los tests muestra que todos los tests han pasado con éxito, lo que indica que el código cumple con el requisito solicitado.