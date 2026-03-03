"""
crud_diccionarios.py
Demostración de CRUD usando DICCIONARIOS.

DICCIONARIO = colección CLAVE -> VALOR
- Las claves deben ser únicas.
- Es mutable: podemos agregar, actualizar y eliminar pares.
- Iterar un dict puede ser por claves, valores o items (clave, valor).
"""

class CrudDiccionarios:
    def __init__(self):
        """
        Inicializamos el diccionario con datos demo.
        Ejemplo: id_producto -> nombre_producto
        """
        self.productos = {
            "P001": "Teclado",
            "P002": "Mouse",
            "P003": "Monitor"
        }

    # CREATE
    def agregar(self, clave: str, valor: str):
        """
        Agrega un nuevo par clave-valor.
        - Si la clave ya existe, se sobreescribe (por eso conviene validar).
        """
        if clave in self.productos:
            print("⚠️ La clave ya existe. Usa 'actualizar' si quieres modificar.")
            return
        self.productos[clave] = valor
        print(f"✅ Agregado: {clave} -> {valor}")

    # READ (listar)
    def listar(self):
        """
        Iteración típica: for clave, valor in dict.items()
        - items() produce pares (clave, valor)
        """
        if not self.productos:
            print("📭 Diccionario vacío.")
            return

        print("\n📋 LISTA DE PRODUCTOS:")
        for clave, valor in self.productos.items():
            print(f"  {clave} -> {valor}")

    # READ (buscar)
    def buscar(self, clave: str):
        """
        Buscar por clave es directo:
        - if clave in dict  (búsqueda eficiente)
        """
        if clave in self.productos:
            print(f"🔎 Encontrado: {clave} -> {self.productos[clave]}")
            return self.productos[clave]
        print(f"❌ No existe la clave '{clave}'")
        return None

    # UPDATE
    def actualizar(self, clave: str, nuevo_valor: str):
        """
        Actualiza el valor asociado a una clave.
        - Requiere que la clave exista.
        """
        if clave in self.productos:
            anterior = self.productos[clave]
            self.productos[clave] = nuevo_valor
            print(f"✏️ Actualizado: {clave} '{anterior}' -> '{nuevo_valor}'")
        else:
            print(f"⚠️ No se puede actualizar: clave '{clave}' no existe.")

    # DELETE
    def eliminar(self, clave: str):
        """
        Eliminar por clave:
        - del dict[clave] (si no existe, error)
        - pop(clave, default) para evitar error
        """
        eliminado = self.productos.pop(clave, None)
        if eliminado is None:
            print(f"⚠️ No se eliminó: clave '{clave}' no existe.")
        else:
            print(f"🗑️ Eliminado: {clave} -> {eliminado}")


def menu():
    crud = CrudDiccionarios()

    while True:
        print("\n--- CRUD con DICCIONARIOS ---")
        print("1) Listar")
        print("2) Agregar")
        print("3) Buscar (por clave)")
        print("4) Actualizar (por clave)")
        print("5) Eliminar (por clave)")
        print("0) Salir")

        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            crud.listar()

        elif opcion == "2":
            clave = input("Clave (ej: P004): ").strip()
            valor = input("Valor (ej: Audífonos): ").strip()
            if clave and valor:
                crud.agregar(clave, valor)
            else:
                print("⚠️ Clave y valor no pueden estar vacíos.")

        elif opcion == "3":
            clave = input("Clave a buscar: ").strip()
            crud.buscar(clave)

        elif opcion == "4":
            clave = input("Clave a actualizar: ").strip()
            nuevo = input("Nuevo valor: ").strip()
            crud.actualizar(clave, nuevo)

        elif opcion == "5":
            clave = input("Clave a eliminar: ").strip()
            crud.eliminar(clave)

        elif opcion == "0":
            print("👋 Saliendo...")
            break
        else:
            print("⚠️ Opción inválida.")


if __name__ == "__main__":
    menu()