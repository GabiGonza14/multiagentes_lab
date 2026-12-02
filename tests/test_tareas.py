import copy
import unittest
from tareas import agregar, pendientes, filtrar_por_prioridad

class TestTareas(unittest.TestCase):
    def test_agregar(self):
        tareas = []
        self.assertEqual(agregar(tareas, "Leer")["id"], 1)
    def test_titulo_vacio(self):
        with self.assertRaises(ValueError):
            agregar([], "   ")

    # Pruebas nuevas de prioridad
    def test_prioridad_por_defecto(self):
        tarea = agregar([], "Leer")
        self.assertEqual(tarea["prioridad"], "media")

    def test_prioridades_validas(self):
        tareas = []
        for p in ("alta", "media", "baja"):
            self.assertEqual(agregar(tareas, "T " + p, p)["prioridad"], p)

    def test_prioridad_invalida(self):
        tareas = []
        with self.assertRaises(ValueError):
            agregar(tareas, "Leer", "urgente")
        self.assertEqual(tareas, [])

    def test_filtrar_por_prioridad(self):
        tareas = []
        a = agregar(tareas, "Estudiar", "alta")
        agregar(tareas, "Leer")
        b = agregar(tareas, "Entregar", "alta")
        self.assertEqual(filtrar_por_prioridad(tareas, "alta"), [a, b])
        self.assertEqual(filtrar_por_prioridad(tareas, "baja"), [])

    def test_filtrar_no_modifica_original(self):
        tareas = []
        agregar(tareas, "Estudiar", "alta")
        agregar(tareas, "Leer")
        agregar(tareas, "Dormir", "baja")
        copia = copy.deepcopy(tareas)
        ids_objetos = [id(t) for t in tareas]

        filtradas = filtrar_por_prioridad(tareas, "alta")

        self.assertEqual(tareas, copia)                  # contenido intacto
        self.assertEqual([id(t) for t in tareas], ids_objetos)  # mismo orden y objetos
        self.assertIsNot(filtradas, tareas)              # devuelve otra lista
        filtradas.clear()
        self.assertEqual(tareas, copia)                  # vaciar el resultado no afecta

    def test_filtrar_prioridad_invalida(self):
        with self.assertRaises(ValueError):
            filtrar_por_prioridad([], "urgente")

    # Regresión: la API antigua se conserva
    def test_regresion_api_antigua(self):
        tareas = []
        agregar(tareas, "  Leer  ")
        agregar(tareas, "Escribir")
        lista = pendientes(tareas)
        self.assertEqual([t["id"] for t in lista], [1, 2])
        self.assertEqual(lista[0]["titulo"], "Leer")
        self.assertIsNot(lista, tareas)

if __name__ == "__main__":
    unittest.main()
