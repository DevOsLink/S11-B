"""
crud_listas.py
Demostración de CRUD usando LISTAS.

LISTA = colección ORDENADA y MUTABLE
- Ordenada: cada elemento tiene un índice (posición) desde 0.
- Mutable: podemos agregar, editar y eliminar elementos.
"""

class CrudListas:
    def __init__(self):
        """
        CONSTRUCTOR:
        - Se ejecuta cuando creamos un objeto de la clase.
        - Aquí inicializamos la lista con datos de demostración.
        """
        self.items = ["pan", "leche", "café"]  # lista inicial (demo)

    # -------------------------
    # CREATE (agregar)
    # -------------------------
    def agregar(self, nuevo_item: str):
        """
        Agrega un nuevo elemento al final de la lista.
        Internamente, append() incrementa el tamaño de la lista en 1.
        """
        self.items.append(nuevo_item)
        print(f"✅ Agregado: {nuevo_item}")

    # -------------------------
    # READ (listar)
    # -------------------------
    def listar(self):
        """
        Recorre la lista con un bucle for.
        - El for toma cada elemento uno por uno.
        - enumerate() nos da (indice, valor) para mostrar la posición.
        """
        if not self.items:
            print("📭 La lista está vacía.")
            return

        print("\n📋 LISTA DE ITEMS:")
        for indice, valor in enumerate(self.items):
            print(f"  [{indice}] {valor}")

    # -------------------------
    # READ (buscar)
    # -------------------------
    def buscar(self, item_buscado: str):
        """
        Busca un elemento comparando uno por uno.
        - Esto muestra claramente qué hace el bucle internamente:
          revisa cada elemento y pregunta: ¿es igual al buscado?
        """
        for indice, valor in enumerate(self.items):
            if valor == item_buscado:
                print(f"🔎 Encontrado '{item_buscado}' en índice {indice}")
                return indice  # devolvemos el índice encontrado
        print(f"❌ No se encontró '{item_buscado}'")
        return None

    # -------------------------
    # UPDATE (actualizar)
    # -------------------------
    def actualizar(self, indice: int, nuevo_valor: str):
        """
        Actualiza por índice.
        - Validamos que el índice exista dentro del rango:
          0 <= indice < len(lista)
        """
        if 0 <= indice < len(self.items):
            anterior = self.items[indice]
            self.items[indice] = nuevo_valor
            print(f"✏️ Actualizado índice {indice}: '{anterior}' -> '{nuevo_valor}'")
        else:
            print("⚠️ Índice fuera de rango. No se pudo actualizar.")

    # -------------------------
    # DELETE (eliminar)
    # -------------------------
    def eliminar(self, item_a_eliminar: str):
        """
        Elimina el primer elemento que coincida (remove).
        - remove() busca internamente el valor y elimina la primera coincidencia.
        - Si no existe, lanza ValueError, por eso usamos try/except.
        """
        try:
            self.items.remove(item_a_eliminar)
            print(f"🗑️ Eliminado: {item_a_eliminar}")
        except ValueError:
            print(f"⚠️ No se pudo eliminar: '{item_a_eliminar}' no existe en la lista.")


def menu():
    """
    Bucle principal de menú.
    - while True crea un ciclo infinito.
    - Solo se rompe con 'break' cuando el usuario elige salir.
    """
    crud = CrudListas()

    while True:
        print("\n--- CRUD con LISTAS ---")
        print("1) Listar")
        print("2) Agregar")
        print("3) Buscar")
        print("4) Actualizar (por índice)")
        print("5) Eliminar (por valor)")
        print("0) Salir")

        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            crud.listar()

        elif opcion == "2":
            nuevo = input("Nuevo item: ").strip()
            if nuevo:
                crud.agregar(nuevo)
            else:
                print("⚠️ No se agregó: texto vacío.")

        elif opcion == "3":
            buscado = input("Item a buscar: ").strip()
            crud.buscar(buscado)

        elif opcion == "4":
            # Actualizar requiere índice y nuevo valor
            crud.listar()
            try:
                indice = int(input("Índice a actualizar: ").strip())
                nuevo_valor = input("Nuevo valor: ").strip()
                crud.actualizar(indice, nuevo_valor)
            except ValueError:
                print("⚠️ Índice inválido. Debe ser un número entero.")

        elif opcion == "5":
            eliminar = input("Item a eliminar: ").strip()
            crud.eliminar(eliminar)

        elif opcion == "0":
            print("👋 Saliendo...")
            break
        else:
            print("⚠️ Opción inválida.")


if __name__ == "__main__":
    menu()
