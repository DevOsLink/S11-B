# DICCIONARIO = pares clave:valor + mutable + acceso por clave
estudiante = {
    "nombre": "Ana",
    "edad": 20,
    "correo": "ana@uea.edu.ec"
}

print("Edad:", estudiante["edad"])

# Agregar nuevo dato
estudiante["carrera"] = "TI"
print("Con carrera:", estudiante)


# Modificar dato
estudiante["edad"] = 21
print("Edad actualizada:", estudiante)

# Lectura segura con get (evita KeyError)
print("Teléfono:", estudiante.get("telefono", "No registrado"))

# Iterar por items
for clave, valor in estudiante.items():
    print(clave, "=>", valor)

# Eliminar
estudiante.pop("correo")
print("Sin correo:", estudiante)