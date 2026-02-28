# SET = elementos únicos + sin orden + no indexado
correos = [
    "a@uea.edu.ec",
    "b@uea.edu.ec",
    "a@uea.edu.ec",   # duplicado
    "c@uea.edu.ec"
]

unicos = set(correos)
print("Original:", correos)
print("Únicos:", unicos)

# Agregar
unicos.add("d@uea.edu.ec")
print("Con add:", unicos)

# Verificar existencia (rápido)
print("¿Existe b@uea.edu.ec?", "b@uea.edu.ec" in unicos)

# Operaciones de conjuntos
grupo_a = {"Ana", "Luis", "Marta"}
grupo_b = {"Luis", "Carla"}

print("Unión:", grupo_a | grupo_b)
print("Intersección:", grupo_a & grupo_b)
print("Diferencia:", grupo_a - grupo_b)