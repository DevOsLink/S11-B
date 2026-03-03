"""
crud_conjuntos.py
Demostración tipo CRUD usando CONJUNTOS (sets).

SET = colección de elementos ÚNICOS (sin duplicados)
- Es mutable: podemos agregar y eliminar.
- No está pensado para "actualizar por índice" porque NO hay índice.
- La búsqueda es eficiente: x in set
- Para "actualizar", normalmente se hace: eliminar viejo + agregar nuevo.
"""

class CrudConjuntos:
    def __init__(self):
        """
        Inicializamos un set con datos demo.
        """
        self.tags = {"python", "poo", "listas"}  # elementos únicos

    # CREATE
    def agregar(self, tag: str):
        """
        add() agrega un elemento.
        Si ya existe, no pasa nada (porque el set no admite duplicados).
        """
        antes = len(self.tags)
        self.tags.add(tag)
        despues = len(self.tags)

        if despues == antes:
            print(f"ℹ️ '{tag}' ya existía, el set no cambió (no duplica).")
        else:
            print(f"✅ Agregado: {tag}")

    # READ
    def listar(self):
        """
        Iterar un set:
        - for x in set recorre elemento por elemento.
        - No hay orden garantizado (no dependas de posiciones).
        """
        if not self.tags:
            print("📭 Conjunto vacío.")
            return

        print("\n📋 TAGS (SET):")
        for tag in self.tags:
            print(f"  - {tag}")

    # READ (buscar)
    def buscar(self, tag: str):
        """
        'in' en set es una búsqueda rápida.
        """
        if tag in self.tags:
            print(f"🔎 Encontrado: {tag}")
            return True
        print(f"❌ No encontrado: {tag}")
        return False

    # UPDATE (simulado)
    def actualizar(self, viejo: str, nuevo: str):
        """
        En sets no se actualiza "en sitio" por índice.
        Estrategia típica:
        1) Si existe el elemento viejo, lo eliminamos.
        2) Agregamos el nuevo.
        """
        if viejo not in self.tags:
            print(f"⚠️ No se puede actualizar: '{viejo}' no existe.")
            return

        # eliminar viejo y agregar nuevo
        self.tags.remove(viejo)  # remove falla si no existe; aquí ya validamos
        self.tags.add(nuevo)
        print(f"✏️ Actualizado: '{viejo}' -> '{nuevo}'")

    # DELETE
    def eliminar(self, tag: str):
        """
        Para eliminar:
        - remove(tag) lanza error si no existe
        - discard(tag) NO lanza error si no existe
        Para una app robusta, discard es más seguro.
        """
        if tag in self.tags:
            self.tags.discard(tag)
            print(f"🗑️ Eliminado: {tag}")
        else:
            print(f"ℹ️ '{tag}' no existe, no se eliminó nada (sin error).")


def menu():
    crud = CrudConjuntos()

    while True:
        print("\n--- CRUD con CONJUNTOS (SET) ---")
        print("1) Listar")
        print("2) Agregar")
        print("3) Buscar")
        print("4) Actualizar (viejo -> nuevo)")
        print("5) Eliminar")
        print("0) Salir")

        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            crud.listar()

        elif opcion == "2":
            tag = input("Tag a agregar: ").strip()
            if tag:
                crud.agregar(tag)
            else:
                print("⚠️ Tag vacío.")

        elif opcion == "3":
            tag = input("Tag a buscar: ").strip()
            crud.buscar(tag)

        elif opcion == "4":
            viejo = input("Tag viejo: ").strip()
            nuevo = input("Tag nuevo: ").strip()
            if viejo and nuevo:
                crud.actualizar(viejo, nuevo)
            else:
                print("⚠️ No pueden ser vacíos.")

        elif opcion == "5":
            tag = input("Tag a eliminar: ").strip()
            crud.eliminar(tag)

        elif opcion == "0":
            print("👋 Saliendo...")
            break
        else:
            print("⚠️ Opción inválida.")


if __name__ == "__main__":
    menu()