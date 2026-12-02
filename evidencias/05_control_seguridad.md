# Control mínimo de seguridad (paso 20)

Búsqueda con grep en el proyecto (excluyendo `.venv/` y `.git/`):

| Revisión | Resultado |
|---|---|
| Claves, tokens, contraseñas (`api_key`, `token`, `secret`, `ghp_`, `sk-`, claves privadas) | Ninguno (solo aparece la palabra en esta documentación) |
| Datos personales (correos, rutas de usuario) | Ninguno |
| Comandos peligrosos (`os.system`, `shell=True`, `eval`, `exec`, `rm -rf`) | Ninguno |
| `subprocess` | Solo en `multiagentes.py`: comando fijo `[sys.executable, -m, unittest, discover, -s, tests, -v]` con `timeout=30`, sin `shell` ni texto generado por el modelo |
| Cambios fuera de alcance | No: el código de la app solo cambia en `tareas.py` y `tests/test_tareas.py` |

La salida de MCP se trata como dato: solo se pasa como texto al modelo y no se ejecuta.
El entorno `.venv/` se excluye con `.gitignore`.
