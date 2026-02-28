# TUPLA = ordenada + inmutable
coordenada = (-0.2299, -78.5249)  # lat, lon (ejemplo)
print("Coordenada:", coordenada)

print("longitud:", coordenada[1])

# Intento de cambio (debería fallar)
# coordenada[0] = 0  # Descomenta para ver el error TypeError