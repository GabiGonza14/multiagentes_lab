# README.md

## Contrato de API

### agregar(tareas, titulo)

- **Entrada:**
  - `tareas`: Lista de tareas existentes.
  - `titulo`: Cadena de caracteres para el título de la nueva tarea.
  - `prioridad`: Prioridad de la tarea (opcional, por defecto "media").

- **Salida:**
  - Objeto de tarea si es válido.
  - Raisa `ValueError` si el título es vacío después de strip().
  - Raisa `ValueError` si el título está vacío.

### pendientes(tareas)

- **Entrada:**
  - `tareas`: Lista de tareas existentes.
- **Salida:**
  - Copia de la lista de tareas pendientes.

### Prioridades permitidas

- **Prioridades:** Alta, media, baja
- **Valor por defecto:** Media

### Manejo de valores inválidos

- **Error:** `ValueError`
- **Descripción:** 
  - Si el título es vacío después de strip().
  - Si el título está vacío.

### Pasos de implementación

1. **Validar título:**
   - Limpie el título para eliminar espacios en blanco y verifique si está vacío.
   - Raisa `ValueError` si el título es vacío después de strip().

2. **Generar ID:**
   - Genera un ID único para la tarea, incrementando el último ID existente en la lista de tareas.

3. **Crear tarea:**
   - Crea un diccionario con el ID y el título de la tarea.
   - Agrega la tarea a la lista de tareas.

4. **Filtrar por prioridad:**
   - Define una función `filtrar_por_prioridad(tareas, prioridad)` que retorna una lista de tareas que coincidan con la prioridad dada.

5. **Pruebas:**

### Criterios de aceptación

- **Caso de prueba 1:**
  - **Entrada:** `agregar([], "Tarea 1")`
  - **Salida:** `{id: 1, titulo: "Tarea 1"}`
  - **Descripción:** Añade una tarea con éxito.

- **Caso de prueba 2:**
  - **Entrada:** `agregar([], "    Tarea 2    ")`
  - **Salida:** `{id: 1, titulo: "Tarea 2"}`
  - **Descripción:** Añade una tarea con éxito, ignorando espacios.

- **Caso de prueba 3:**
  - **Entrada:** `agregar([], "")`
  - **Salida:** `ValueError("Título obligatorio")`
  - **Descripción:** Riesga `ValueError` si el título es vacío.

- **Caso de prueba 4:**
  - **Entrada:** `agregar([], "Tarea 3")`
  - **Salida:** `{id: 2, titulo: "Tarea 3"}`
  - **Descripción:** Añade una tarea con éxito, incrementando el ID.

- **Caso de prueba 5:**
  - **Entrada:** `pendientes([])`
  - **Salida:** `[]`
  - **Descripción:** Devuelve una lista vacía si no hay tareas.

- **Caso de prueba 6:**
  - **Entrada:** `filtrar_por_prioridad([], "media")`
  - **Salida:** `[]`
  - **Descripción:** Devuelve una lista vacía si no hay tareas.

- **Caso de prueba 7:**
  - **Entrada:** `filtrar_por_prioridad([{"id": 1, "titulo": "Tarea 1"}], "media")`
  - **Salida:** `[{"id": 1, "titulo": "Tarea 1"}]`
  - **Descripción:** Devuelve una lista con una tarea coincidente con la prioridad.

### Pruebas unittest a escribir

1. **Prueba válida para agregar(tareas, titulo):**
   - Verificar que se añade correctamente una tarea con un título válido.

2. **Prueba válida para pendientes(tareas):**
   - Verificar que se devuelven correctamente las tareas pendientes.

3. **Prueba inválida para agregar(tareas, titulo):**
   - Verificar que se lanza `ValueError` si el título es vacío después de strip().

4. **Prueba de regresión para agregar(tareas, titulo):**
   - Verificar que el ID se incrementa correctamente cuando se añaden múltiples tareas.