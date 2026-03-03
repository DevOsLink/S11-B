"""
crud_tuplas.py
Demostración tipo CRUD usando TUPLAS.

TUPLA = colección ORDENADA e INMUTABLE
- Ordenada: tiene índice (como lista).
- Inmutable: NO podemos:
  - agregar elementos a la tupla "existente"
  - eliminar elementos "dentro" de la tupla
  - actualizar un valor directamente

✅ Lo que sí podemos hacer:
- LISTAR (recorrer)
- BUSCAR (encontrar posición)
- "AGREGAR" / "ELIMINAR" / "ACTUALIZAR" creando una NUEVA tupla
  y reemplazando la referencia (es decir, self.datos = nueva_tupla).
"""

class CrudTuplas:
    def __init__(self):
        """
        Inicializamos una tupla con datos demo.
        """
        self.datos = ("rojo", "verde", "azul")

    # READ
    def listar(self):
        """
        Recorrido con for + enumerate.
        Aunque sea inmutable, se recorre igual que una lista.
        """
        if not self.datos:
            print("📭 Tupla vacía.")
            return

        print("\n📋 TUPLA:")
        for indice, valor in enumerate(self.datos):
            print(f"  [{indice}] {valor}")

    # READ (buscar)
    def buscar(self, valor_buscado: str):
        """
        Búsqueda lineal:
        - recorremos elemento por elemento, comparando.
        - si coincide, devolvemos índice.
        """
        for indice, valor in enumerate(self.datos):
            if valor == valor_buscado:
                print(f"🔎 Encontrado '{valor_buscado}' en índice {indice}")
                return indice
        print(f"❌ No se encontró '{valor_buscado}'")
        return None

    # "CREATE" (adaptado)
    def agregar(self, nuevo_valor: str):
        """
        No podemos hacer self.datos.append(...) porque tupla no tiene append.
        Estrategia:
        - crear una nueva tupla concatenando:
          nueva = tupla_actual + (nuevo_valor,)
        Nota: (nuevo_valor,) es una tupla de 1 elemento (coma obligatoria).
        """
        self.datos = self.datos + (nuevo_valor,)
        print(f"✅ Agregado (creando nueva tupla): {nuevo_valor}")

    # "UPDATE" (adaptado)
    def actualizar(self, indice: int, nuevo_valor: str):
        """
        No podemos asignar: self.datos[indice] = nuevo_valor (ERROR).
        Estrategia:
        1) Convertir a lista (mutable)
        2) Cambiar en la lista
        3) Volver a tupla y guardar (nueva tupla)
        """
        if 0 <= indice < len(self.datos):
            lista_temp = list(self.datos)           # paso 1
            anterior = lista_temp[indice]
            lista_temp[indice] = nuevo_valor        # paso 2
            self.datos = tuple(lista_temp)          # paso 3
            print(f"✏️ Actualizado (nueva tupla): '{anterior}' -> '{nuevo_valor}'")
        else:
            print("⚠️ Índice fuera de rango.")

    # "DELETE" (adaptado)
    def eliminar(self, valor_a_eliminar: str):
        """
        No se puede eliminar 'dentro' de la tupla.
        Estrategia:
        - construir una nueva tupla SIN el valor.
        Ejemplo con comprensión:
        nueva = tuple(x for x in self.datos if x != valor_a_eliminar)

        Importante:
        - Esto elimina TODAS las coincidencias del valor.
        - Si quieres eliminar solo la primera coincidencia, hay otra lógica.
        """
        antes = len(self.datos)
        self.datos = tuple(x for x in self.datos if x != valor_a_eliminar)
        despues = len(self.datos)

        if despues == antes:
            print(f"ℹ️ '{valor_a_eliminar}' no existía. No se eliminó nada.")
        else:
            print(f"🗑️ Eliminado '{valor_a_eliminar}' (nueva tupla creada).")


def menu():
    crud = CrudTuplas()

    while True:
        print("\n--- CRUD (ADAPTADO) con TUPLAS ---")
        print("1) Listar")
        print("2) Agregar (crea nueva tupla)")
        print("3) Buscar")
        print("4) Actualizar (crea nueva tupla)")
        print("5) Eliminar (crea nueva tupla)")
        print("0) Salir")

        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            crud.listar()

        elif opcion == "2":
            nuevo = input("Valor a agregar: ").strip()
            if nuevo:
                crud.agregar(nuevo)
            else:
                print("⚠️ Valor vacío.")

        elif opcion == "3":
            buscado = input("Valor a buscar: ").strip()
            crud.buscar(buscado)

        elif opcion == "4":
            crud.listar()
            try:
                indice = int(input("Índice a actualizar: ").strip())
                nuevo = input("Nuevo valor: ").strip()
                crud.actualizar(indice, nuevo)
            except ValueError:
                print("⚠️ Índice inválido.")

        elif opcion == "5":
            valor = input("Valor a eliminar: ").strip()
            crud.eliminar(valor)

        elif opcion == "0":
            print("👋 Saliendo...")
            break
        else:
            print("⚠️ Opción inválida.")


if __name__ == "__main__":
    menu()